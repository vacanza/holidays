#!/usr/bin/env python3

#  holidays
#  --------
#  A fast, efficient Python library for generating country, province and state
#  specific sets of holidays on the fly. It aims to make determining whether a
#  specific date is a holiday as fast and flexible as possible.
#
#  Authors: Vacanza Team and individual contributors (see CONTRIBUTORS file)
#           dr-prodigy <dr.prodigy.github@gmail.com> (c) 2017-2023
#           ryanss <ryanssdev@icloud.com> (c) 2014-2017
#  Website: https://github.com/vacanza/holidays
#  License: MIT (see LICENSE file)

import argparse
import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.request
from collections.abc import Sequence
from pathlib import Path

VERSION_PATTERN = re.compile(r"^[0-9A-Za-z_.+!-]+$")
WHEEL_SUFFIX = "-py3-none-any.whl"
SDIST_SUFFIX = ".tar.gz"


class ArtifactMismatchError(ValueError):
    """Raised when TestPyPI metadata or artifacts do not match expected build outputs."""


class PendingPublicationError(RuntimeError):
    """Raised when expected distributions are not yet visible on TestPyPI."""


def sha256_file(path: Path) -> str:
    """Return lowercase SHA-256 hex digest of a file."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def extract_dist_artifacts(dist_dir: Path) -> tuple[str, dict[str, tuple[str, str]]]:
    """Return `(version, {packagetype: (filename, sha256)})` from `dist_dir`."""
    wheels = sorted(dist_dir.glob(f"holidays-*{WHEEL_SUFFIX}"))
    sdists = sorted(dist_dir.glob(f"holidays-*{SDIST_SUFFIX}"))
    if len(wheels) != 1 or len(sdists) != 1:
        raise ArtifactMismatchError(
            f"Expected one wheel and one sdist in {dist_dir}, "
            f"found {len(wheels)} wheel(s) and {len(sdists)} sdist(s)."
        )

    wheel = wheels[0]
    sdist = sdists[0]
    wheel_version = wheel.name.removeprefix("holidays-").removesuffix(WHEEL_SUFFIX)
    sdist_version = sdist.name.removeprefix("holidays-").removesuffix(SDIST_SUFFIX)
    if wheel_version != sdist_version or not VERSION_PATTERN.fullmatch(wheel_version):
        raise ArtifactMismatchError(
            f"Inconsistent or invalid artifact versions: "
            f"wheel={wheel_version!r}, sdist={sdist_version!r}."
        )

    return wheel_version, {
        "bdist_wheel": (wheel.name, sha256_file(wheel)),
        "sdist": (sdist.name, sha256_file(sdist)),
    }


def validate_version_against_base(version: str, base_version: str) -> None:
    """Ensure `version` matches `base_version` or a `.dev` pre-release of it."""
    if version != base_version and not version.startswith(f"{base_version}.dev"):
        raise ArtifactMismatchError(
            f"Artifact version {version!r} does not match base VERSION {base_version!r}."
        )


def validate_release_metadata(
    data: dict,
    expected_version: str,
    expected_readme: str,
    expected_artifacts: dict[str, tuple[str, str]],
) -> None:
    """Validate TestPyPI JSON API metadata and artifact filenames/SHA-256 digests."""
    info = data.get("info")
    if not isinstance(info, dict):
        raise ArtifactMismatchError("TestPyPI response missing 'info' object.")

    if info.get("name") != "holidays":
        raise ArtifactMismatchError(f"Unexpected package name: {info.get('name')!r}.")
    if info.get("version") != expected_version:
        raise ArtifactMismatchError(
            f"Unexpected version: {info.get('version')!r} != {expected_version!r}."
        )
    if info.get("description_content_type") != "text/markdown":
        raise ArtifactMismatchError(
            f"Unexpected description_content_type: {info.get('description_content_type')!r}."
        )
    description = info.get("description")
    if not isinstance(description, str) or description.strip() != expected_readme.strip():
        raise ArtifactMismatchError("TestPyPI description does not match README.md.")

    urls = data.get("urls")
    if not isinstance(urls, list):
        raise ArtifactMismatchError("TestPyPI response missing 'urls' list.")

    by_type: dict[str, list[dict]] = {}
    for entry in urls:
        if isinstance(entry, dict) and (packagetype := entry.get("packagetype")):
            by_type.setdefault(packagetype, []).append(entry)

    missing_types = [ptype for ptype in expected_artifacts if ptype not in by_type]
    if missing_types:
        raise PendingPublicationError(
            f"Waiting for distributions on TestPyPI: missing {', '.join(sorted(missing_types))}."
        )

    for packagetype, (expected_filename, expected_sha256) in expected_artifacts.items():
        entries = by_type[packagetype]
        if len(entries) != 1:
            raise ArtifactMismatchError(
                f"Expected one {packagetype} on TestPyPI, found {len(entries)}."
            )
        entry = entries[0]
        actual_filename = entry.get("filename")
        actual_sha256 = (entry.get("digests") or {}).get("sha256")
        if actual_filename != expected_filename or actual_sha256 != expected_sha256:
            raise ArtifactMismatchError(
                f"{packagetype} mismatch on TestPyPI: "
                f"expected ({expected_filename}, {expected_sha256}), "
                f"got ({actual_filename}, {actual_sha256})."
            )


def verify_testpypi_release(
    dist_dir: Path,
    readme_path: Path,
    version_file: Path,
    expected_version: str = "",
    write_wheel_requirements: Path | None = None,
    max_attempts: int = 30,
    sleep_seconds: float = 20.0,
) -> str:
    """Poll TestPyPI JSON API and verify metadata, README, and artifact SHA-256 hashes."""
    if max_attempts < 1:
        raise ValueError("max_attempts must be at least 1.")

    dist_version, expected_artifacts = extract_dist_artifacts(dist_dir)
    if expected_version and dist_version != expected_version:
        raise ArtifactMismatchError(
            f"Expected version {expected_version!r}, found {dist_version!r} in {dist_dir}."
        )
    if version_file.is_file():
        validate_version_against_base(
            dist_version, version_file.read_text(encoding="utf-8").strip()
        )

    expected_readme = readme_path.read_text(encoding="utf-8")
    url = f"https://test.pypi.org/pypi/holidays/{dist_version}/json"

    for attempt in range(1, max_attempts + 1):
        try:
            with urllib.request.urlopen(url, timeout=15) as response:
                data = json.load(response)
            validate_release_metadata(data, dist_version, expected_readme, expected_artifacts)
            if write_wheel_requirements is not None:
                _, wheel_sha256 = expected_artifacts["bdist_wheel"]
                write_wheel_requirements.write_text(
                    f"holidays=={dist_version} --hash=sha256:{wheel_sha256}\n",
                    encoding="utf-8",
                )
            print(
                f"Verified TestPyPI metadata and SHA-256 digests for holidays=={dist_version} "
                f"({', '.join(sorted(expected_artifacts))})."
            )
            return dist_version
        except ArtifactMismatchError:
            raise
        except (
            PendingPublicationError,
            urllib.error.URLError,
            TimeoutError,
            json.JSONDecodeError,
        ) as exc:
            print(f"Attempt {attempt}: TestPyPI metadata not ready yet ({exc})")
            if attempt == max_attempts:
                raise SystemExit(
                    f"Timed out waiting for holidays=={dist_version} on TestPyPI"
                ) from exc
            time.sleep(sleep_seconds)

    raise AssertionError("Unreachable")  # pragma: no cover


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Verify published TestPyPI release artifacts.")
    parser.add_argument("--dist-dir", type=Path, default=Path("dist"))
    parser.add_argument("--readme", type=Path, default=Path("README.md"))
    parser.add_argument("--version-file", type=Path, default=Path("VERSION"))
    parser.add_argument("--expected-version", default=os.environ.get("VERSION", ""))
    parser.add_argument("--write-wheel-requirements", type=Path, default=None)
    parser.add_argument("--max-attempts", type=int, default=30)
    parser.add_argument("--sleep-seconds", type=float, default=20.0)
    args = parser.parse_args(argv)

    verify_testpypi_release(
        dist_dir=args.dist_dir,
        readme_path=args.readme,
        version_file=args.version_file,
        expected_version=args.expected_version,
        write_wheel_requirements=args.write_wheel_requirements,
        max_attempts=args.max_attempts,
        sleep_seconds=args.sleep_seconds,
    )


if __name__ == "__main__":  # pragma: no cover
    main()
