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

import hashlib
import io
import json
import tempfile
import urllib.error
from pathlib import Path
from unittest import TestCase, mock

from scripts.verify_testpypi import (
    ArtifactMismatchError,
    PendingPublicationError,
    extract_dist_artifacts,
    main,
    validate_release_metadata,
    validate_version_against_base,
    verify_testpypi_release,
)


def _make_dist_dir(root: Path, version: str) -> tuple[Path, dict[str, tuple[str, str]]]:
    dist_dir = root / "dist"
    dist_dir.mkdir(parents=True, exist_ok=True)
    wheel = dist_dir / f"holidays-{version}-py3-none-any.whl"
    sdist = dist_dir / f"holidays-{version}.tar.gz"
    wheel.write_bytes(b"wheel-bytes-" + version.encode("utf-8"))
    sdist.write_bytes(b"sdist-bytes-" + version.encode("utf-8"))
    return dist_dir, {
        "bdist_wheel": (wheel.name, hashlib.sha256(wheel.read_bytes()).hexdigest()),
        "sdist": (sdist.name, hashlib.sha256(sdist.read_bytes()).hexdigest()),
    }


def _make_api_payload(
    version: str,
    readme: str,
    artifacts: dict[str, tuple[str, str]],
    *,
    name: str = "holidays",
    content_type: str = "text/markdown",
) -> dict:
    return {
        "info": {
            "name": name,
            "version": version,
            "description_content_type": content_type,
            "description": readme,
        },
        "urls": [
            {
                "filename": filename,
                "packagetype": packagetype,
                "digests": {"sha256": sha256},
            }
            for packagetype, (filename, sha256) in artifacts.items()
        ],
    }


class TestVerifyTestPyPI(TestCase):
    def test_extract_dist_artifacts_success(self):
        with tempfile.TemporaryDirectory() as tmp:
            dist_dir, expected = _make_dist_dir(Path(tmp), "0.111.dev20261206000000")
            version, artifacts = extract_dist_artifacts(dist_dir)

        self.assertEqual(version, "0.111.dev20261206000000")
        self.assertEqual(artifacts, expected)

    def test_extract_dist_artifacts_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dist_dir = root / "dist"
            dist_dir.mkdir()
            with self.assertRaises(ArtifactMismatchError):
                extract_dist_artifacts(dist_dir)

            (dist_dir / "holidays-0.111-py3-none-any.whl").write_bytes(b"w")
            (dist_dir / "holidays-0.112.tar.gz").write_bytes(b"s")
            with self.assertRaises(ArtifactMismatchError):
                extract_dist_artifacts(dist_dir)

            (dist_dir / "holidays-0.112.tar.gz").unlink()
            (dist_dir / "holidays-0.111.tar.gz").write_bytes(b"s")
            (dist_dir / "holidays-0.112-py3-none-any.whl").write_bytes(b"w2")
            with self.assertRaises(ArtifactMismatchError):
                extract_dist_artifacts(dist_dir)

    def test_validate_version_against_base(self):
        validate_version_against_base("0.111", "0.111")
        validate_version_against_base("0.111.dev20261206000000", "0.111")
        with self.assertRaises(ArtifactMismatchError):
            validate_version_against_base("0.112", "0.111")
        with self.assertRaises(ArtifactMismatchError):
            validate_version_against_base("0.1110", "0.111")

    def test_validate_release_metadata_success(self):
        with tempfile.TemporaryDirectory() as tmp:
            _, artifacts = _make_dist_dir(Path(tmp), "0.111")
        payload = _make_api_payload("0.111", "# Holidays\n", artifacts)
        # Non-dict or packagetype-less entries are safely ignored.
        payload["urls"].extend(["ignored", {"filename": "other"}])
        validate_release_metadata(payload, "0.111", "# Holidays\n\n", artifacts)

    def test_validate_release_metadata_pending_when_missing_packagetype(self):
        with tempfile.TemporaryDirectory() as tmp:
            _, artifacts = _make_dist_dir(Path(tmp), "0.111")
        partial = {"bdist_wheel": artifacts["bdist_wheel"]}
        payload = _make_api_payload("0.111", "# Holidays\n", partial)
        with self.assertRaises(PendingPublicationError):
            validate_release_metadata(payload, "0.111", "# Holidays\n", artifacts)

    def test_validate_release_metadata_rejects_hash_and_filename_collisions(self):
        with tempfile.TemporaryDirectory() as tmp:
            _, artifacts = _make_dist_dir(Path(tmp), "0.111")

        wrong_hash = {
            **artifacts,
            "bdist_wheel": (artifacts["bdist_wheel"][0], "0" * 64),
        }
        with self.assertRaises(ArtifactMismatchError):
            validate_release_metadata(
                _make_api_payload("0.111", "# Holidays\n", wrong_hash),
                "0.111",
                "# Holidays\n",
                artifacts,
            )

        wrong_name = {
            **artifacts,
            "sdist": ("holidays-0.111-other.tar.gz", artifacts["sdist"][1]),
        }
        with self.assertRaises(ArtifactMismatchError):
            validate_release_metadata(
                _make_api_payload("0.111", "# Holidays\n", wrong_name),
                "0.111",
                "# Holidays\n",
                artifacts,
            )

        duplicate_type_payload = _make_api_payload("0.111", "# Holidays\n", artifacts)
        duplicate_type_payload["urls"].append(duplicate_type_payload["urls"][0])
        with self.assertRaises(ArtifactMismatchError):
            validate_release_metadata(
                duplicate_type_payload,
                "0.111",
                "# Holidays\n",
                artifacts,
            )

    def test_validate_release_metadata_rejects_invalid_metadata_fields(self):
        with tempfile.TemporaryDirectory() as tmp:
            _, artifacts = _make_dist_dir(Path(tmp), "0.111")

        for bad_payload in (
            {},
            {"info": [], "urls": []},
            _make_api_payload("0.111", "# Holidays\n", artifacts, name="other"),
            _make_api_payload("0.112", "# Holidays\n", artifacts),
            _make_api_payload("0.111", "# Holidays\n", artifacts, content_type="text/plain"),
            _make_api_payload("0.111", "# Outdated\n", artifacts),
            {"info": _make_api_payload("0.111", "# Holidays\n", artifacts)["info"], "urls": "bad"},
        ):
            with self.assertRaises(ArtifactMismatchError):
                validate_release_metadata(bad_payload, "0.111", "# Holidays\n", artifacts)

    def test_verify_testpypi_release_retries_then_succeeds(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dist_dir, artifacts = _make_dist_dir(root, "0.111.dev20261206000000")
            readme = root / "README.md"
            readme.write_text("# Holidays\n", encoding="utf-8")
            version_file = root / "VERSION"
            version_file.write_text("0.111\n", encoding="utf-8")

            partial = _make_api_payload(
                "0.111.dev20261206000000",
                "# Holidays\n",
                {"bdist_wheel": artifacts["bdist_wheel"]},
            )
            full = _make_api_payload("0.111.dev20261206000000", "# Holidays\n", artifacts)

            responses = [
                urllib.error.URLError("not propagated"),
                io.BytesIO(json.dumps(partial).encode("utf-8")),
                io.BytesIO(json.dumps(full).encode("utf-8")),
            ]

            def fake_urlopen(_url, timeout=15):
                item = responses.pop(0)
                if isinstance(item, Exception):
                    raise item
                return item

            with (
                mock.patch("scripts.verify_testpypi.urllib.request.urlopen", fake_urlopen),
                mock.patch("scripts.verify_testpypi.time.sleep") as sleep_mock,
            ):
                verified = verify_testpypi_release(
                    dist_dir=dist_dir,
                    readme_path=readme,
                    version_file=version_file,
                    expected_version="0.111.dev20261206000000",
                    max_attempts=3,
                    sleep_seconds=0.1,
                )

        self.assertEqual(verified, "0.111.dev20261206000000")
        self.assertEqual(sleep_mock.call_count, 2)

    def test_verify_testpypi_release_fails_fast_on_collision_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dist_dir, artifacts = _make_dist_dir(root, "0.111")
            readme = root / "README.md"
            readme.write_text("# Holidays\n", encoding="utf-8")
            version_file = root / "VERSION"
            version_file.write_text("0.111\n", encoding="utf-8")

            colliding = _make_api_payload(
                "0.111",
                "# Holidays\n",
                {**artifacts, "bdist_wheel": (artifacts["bdist_wheel"][0], "f" * 64)},
            )

            with (
                mock.patch(
                    "scripts.verify_testpypi.urllib.request.urlopen",
                    return_value=io.BytesIO(json.dumps(colliding).encode("utf-8")),
                ),
                mock.patch("scripts.verify_testpypi.time.sleep") as sleep_mock,
                self.assertRaises(ArtifactMismatchError),
            ):
                verify_testpypi_release(
                    dist_dir=dist_dir,
                    readme_path=readme,
                    version_file=version_file,
                    expected_version="0.111",
                    max_attempts=5,
                    sleep_seconds=0.1,
                )
            sleep_mock.assert_not_called()

    def test_verify_testpypi_release_timeout_and_version_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dist_dir, _ = _make_dist_dir(root, "0.111")
            readme = root / "README.md"
            readme.write_text("# Holidays\n", encoding="utf-8")
            version_file = root / "VERSION"
            version_file.write_text("0.111\n", encoding="utf-8")

            with self.assertRaises(ArtifactMismatchError):
                verify_testpypi_release(
                    dist_dir=dist_dir,
                    readme_path=readme,
                    version_file=version_file,
                    expected_version="0.112",
                )

            with (
                mock.patch(
                    "scripts.verify_testpypi.urllib.request.urlopen",
                    side_effect=urllib.error.URLError("404"),
                ),
                mock.patch("scripts.verify_testpypi.time.sleep"),
                self.assertRaises(SystemExit),
            ):
                verify_testpypi_release(
                    dist_dir=dist_dir,
                    readme_path=readme,
                    version_file=version_file,
                    max_attempts=2,
                    sleep_seconds=0.1,
                )

            with self.assertRaises(ValueError):
                verify_testpypi_release(
                    dist_dir=dist_dir,
                    readme_path=readme,
                    version_file=version_file,
                    max_attempts=0,
                )

    def test_main_cli_and_wheel_requirements_without_version_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dist_dir, artifacts = _make_dist_dir(root, "0.111")
            readme = root / "README.md"
            readme.write_text("# Holidays\n", encoding="utf-8")
            missing_version_file = root / "MISSING_VERSION"
            wheel_req = root / "wheel-requirements.txt"
            payload = _make_api_payload("0.111", "# Holidays\n", artifacts)

            with mock.patch(
                "scripts.verify_testpypi.urllib.request.urlopen",
                return_value=io.BytesIO(json.dumps(payload).encode("utf-8")),
            ):
                main(
                    [
                        "--dist-dir",
                        str(dist_dir),
                        "--readme",
                        str(readme),
                        "--version-file",
                        str(missing_version_file),
                        "--expected-version",
                        "0.111",
                        "--write-wheel-requirements",
                        str(wheel_req),
                    ]
                )

            self.assertEqual(
                wheel_req.read_text(encoding="utf-8"),
                f"holidays==0.111 --hash=sha256:{artifacts['bdist_wheel'][1]}\n",
            )
