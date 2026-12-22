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

"""Generate Germany school holidays runtime data from official KMK sources.

Workflow:
1. Run with:

    python -m scripts.calendar.germany_school_generator

Alternatively, run with uv:

    uv run -m scripts.calendar.germany_school_generator

2. On cold start, the script downloads official KMK school-year PDFs into a local cache
   directory outside the repository.

3. The script writes fresh data to ``holidays/calendars/germany_school_dates.py`` - a
   throwaway file that is **not committed**. It mirrors the structure of the committed
   module ``holidays/calendars/germany_school.py`` so you can diff the two directly::

       diff holidays/calendars/germany_school{_dates,}.py

4. Apply the relevant changes from ``germany_school_dates.py`` to ``germany_school.py``
   (the committed module that ships with the library).

5. Run Germany tests and docs tests, then commit the updated ``germany_school.py``.

The raw KMK PDFs and the generated ``germany_school_dates.py`` are dev-only artifacts and
are intentionally not committed. The generator keeps runtime logic in
``holidays/countries/germany.py`` small and offline.
"""

from __future__ import annotations

import argparse
import re
from collections import defaultdict
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from tempfile import gettempdir
from urllib.parse import urljoin, urlparse
from urllib.request import urlopen

ROOT_DIR = Path(__file__).resolve().parents[2]
CACHE_ROOT = Path(gettempdir()).resolve() / "holidays-germany-school-holidays"
DEFAULT_RAW_PDF_DIR = CACHE_ROOT / "pdfs"
DEFAULT_KMK_PAGE_URL = "https://www.kmk.org/service/ferienregelung.html"
ALLOWED_KMK_HOST = "www.kmk.org"
OUTPUT_PATH = ROOT_DIR / "holidays" / "calendars" / "germany_school_dates.py"
SUPPORTED_START_YEAR = 1990
URL_TIMEOUT_SECONDS = 30

# KMK PDF schema adapter:
# - state labels are mapped to library subdivision codes;
# - holiday column headers are normalized to stable internal keys;
# - internal keys are mapped to canonical holiday names stored in the runtime dataset.
STATE_LABEL_TO_CODE = {
    "Baden-Württemberg": "BW",
    "Bayern": "BY",
    "Berlin": "BE",
    "Brandenburg": "BB",
    "Bremen": "HB",
    "Hamburg": "HH",
    "Hessen": "HE",
    "Mecklenburg-Vorpommern": "MV",
    "Niedersachsen": "NI",
    "Nordrhein-Westfalen": "NW",
    "Rheinland-Pfalz": "RP",
    "Saarland": "SL",
    "Sachsen": "SN",
    "Sachsen-Anhalt": "ST",
    "Schleswig-Holstein": "SH",
    "Thüringen": "TH",
}

AUTUMN_BREAK = "AUTUMN_BREAK"
CHRISTMAS_BREAK = "CHRISTMAS_BREAK"
WINTER_BREAK = "WINTER_BREAK"
EASTER_SPRING_BREAK = "EASTER_SPRING_BREAK"
ASCENSION_WHIT_BREAK = "ASCENSION_WHIT_BREAK"
SUMMER_BREAK = "SUMMER_BREAK"

HOLIDAY_IDS = {
    "Herbst": AUTUMN_BREAK,
    "Weihnachten": CHRISTMAS_BREAK,
    "Winter": WINTER_BREAK,
    "Ostern/Frühjahr": EASTER_SPRING_BREAK,
    "Himmelfahrt/Pfingsten": ASCENSION_WHIT_BREAK,
    "Sommer": SUMMER_BREAK,
}
COLUMN_KEY_ALIASES = {
    "Himmelf./Pfingsten": "Himmelfahrt/Pfingsten",
}
EXPECTED_SUBDIVISIONS = frozenset(STATE_LABEL_TO_CODE.values())


DATE_TOKEN_RE = re.compile(r"\d{1,2}\.\d{1,2}\.?")
KMK_SCHOOL_YEAR_RE = re.compile(r"(?P<start>\d{4})/(?P<end>\d{2,4})")
PDF_FILENAME_YEAR_RE = re.compile(r"(?i)fer(?P<start>\d{2,4})[-_](?P<end>\d{2,4})\.pdf$")
NON_DATE_FOOTNOTE_RE = re.compile(r"(?<![\d.])\d+\)")
DATE_DAY_MONTH_FOOTNOTE_RE = re.compile(r"(\d{1,2}\.\d{2})\.?\d+\)")
SPACED_FOOTNOTE_RE = re.compile(r"(\d{1,2}\.\d{2}\.?)\s+\d+\)")
EMPTY_PLACEHOLDER_FOOTNOTE_RE = re.compile(r"(?<!-)(-{1,2})\d{1,3}\)")
TRAILING_PAREN_FOOTNOTE_RE = re.compile(r"(?<=\.)\d+\)$")
TRAILING_SPACED_FOOTNOTE_RE = re.compile(r"(?<=\.)\s+\d+$")
TRAILING_APPENDED_SINGLE_DAY_FOOTNOTE_RE = re.compile(r"(\d{1,2}\.\d{2}\.?)\d$")
TRAILING_APPENDED_RANGE_FOOTNOTE_RE = re.compile(
    r"(\d{1,2}\.\d{1,2}\.?\s*-\s*\d{1,2}\.\d{2}\.?)\d$"
)
BROKEN_DAY_MONTH_SEPARATOR_RE = re.compile(r"(?<!\.\d)(?<!\.\d\d)(?<=\d)-(?=\d{1,2}\.)")
DOUBLE_DOT_RANGE_RE = re.compile(r"\.\s*\.\s*-\s*")
SHARED_MONTH_RE = re.compile(r"(?<!\d\.)\b(\d{1,2})\.\s*/\s*(\d{1,2})\.(\d{1,2})\.")

HEADER_PATH = ROOT_DIR / "docs" / "file_header.txt"


class _AnchorCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[tuple[str, str]] = []
        self._href: str | None = None
        self._text_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag != "a":
            return None
        self._href = dict(attrs).get("href")
        self._text_parts = []
        return None

    def handle_data(self, data: str) -> None:
        if self._href is not None:
            self._text_parts.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag != "a" or self._href is None:
            return None
        self.links.append((self._href, "".join(self._text_parts).strip()))
        self._href = None
        self._text_parts = []
        return None


def _require_pdfplumber():
    try:
        import pdfplumber  # type: ignore[import-not-found]
    except ImportError as exc:  # pragma: no cover - dev-only dependency.
        raise SystemExit(
            "pdfplumber is required to generate Germany school holidays data. "
            "Install it with `python -m pip install pdfplumber`."
        ) from exc
    return pdfplumber


def _normalize_short_year(value: str) -> int:
    year = int(value)
    if len(value) == 4:
        return year
    return 1900 + year if year >= 50 else 2000 + year


def _extract_start_year(label: str, href: str) -> int | None:
    if match := KMK_SCHOOL_YEAR_RE.search(label):
        return int(match.group("start"))

    filename = Path(urlparse(href).path).name
    if match := PDF_FILENAME_YEAR_RE.search(filename):
        return _normalize_short_year(match.group("start"))

    return None


def _fetch_url(url: str) -> bytes:
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"} or parsed.hostname != ALLOWED_KMK_HOST:
        raise ValueError(f"Unsupported KMK URL: {url}")
    url = parsed._replace(scheme="https").geturl()
    with urlopen(url, timeout=URL_TIMEOUT_SECONDS) as response:  # noqa: S310
        return response.read()


def _get_school_year_pdf_links(index_url: str) -> list[tuple[int, str]]:
    parser = _AnchorCollector()
    parser.feed(_fetch_url(index_url).decode("utf-8"))

    links = {}
    for href, label in parser.links:
        full_url = urljoin(index_url, href)
        if not full_url.lower().endswith(".pdf") or "schuljahr" not in label.lower():
            continue
        if (start_year := _extract_start_year(label, full_url)) is None:
            continue
        links[start_year] = full_url

    if not links:
        raise SystemExit(f"No KMK school-year PDF links found on {index_url}.")

    return sorted(
        (start_year, url)
        for start_year, url in links.items()
        if start_year >= SUPPORTED_START_YEAR
    )


def ensure_pdf_sources(raw_pdf_dir: Path, index_url: str) -> list[Path]:
    raw_pdf_dir = raw_pdf_dir.resolve()

    if not raw_pdf_dir.is_relative_to(CACHE_ROOT):
        raise ValueError(f"PDF cache directory must be within {CACHE_ROOT}: {raw_pdf_dir}")

    raw_pdf_dir.mkdir(parents=True, exist_ok=True)

    indexed_pdfs = {
        Path(urlparse(pdf_url).path).name: pdf_url
        for _, pdf_url in _get_school_year_pdf_links(index_url)
    }

    existing_paths = {path.name: path for path in raw_pdf_dir.glob("*.pdf")}
    for extra_name in sorted(existing_paths.keys() - indexed_pdfs.keys()):
        existing_paths[extra_name].unlink()

    pdf_paths = []
    for filename, pdf_url in sorted(indexed_pdfs.items()):
        pdf_path = raw_pdf_dir / filename
        if not pdf_path.exists():
            pdf_path.write_bytes(_fetch_url(pdf_url))
        pdf_paths.append(pdf_path)

    return pdf_paths


def _normalize_state_label(label: str) -> str:
    label = label.replace("\n", " ").strip()
    label = re.sub(r"-\s+", "-", label)
    label = re.sub(r"^\d+\s+", "", label)
    label = re.sub(r"\s*\([^)]*\)", "", label)
    label = label.replace("²", "").replace("*", "")
    label = re.sub(r"\s+\d+$", "", label)
    return re.sub(r"\s+", " ", label).strip()


def _normalize_cell_separators(cell: str) -> str:
    """Normalize KMK cell separators before date-specific cleanup."""

    cell = cell.replace("\n", "/")
    cell = cell.replace("\u2013", "-").replace("\u2014", "-")
    cell = re.sub(r"\bund\b", "/", cell)
    return cell.replace("+", "/")


def _strip_cell_footnotes(cell: str) -> str:
    """Remove KMK footnote markers without changing the underlying dates."""

    cell = NON_DATE_FOOTNOTE_RE.sub("", cell)
    cell = DATE_DAY_MONTH_FOOTNOTE_RE.sub(r"\1", cell)
    cell = SPACED_FOOTNOTE_RE.sub(r"\1", cell)
    cell = EMPTY_PLACEHOLDER_FOOTNOTE_RE.sub(r"\1", cell)
    cell = TRAILING_PAREN_FOOTNOTE_RE.sub("", cell)
    cell = TRAILING_SPACED_FOOTNOTE_RE.sub("", cell)
    cell = TRAILING_APPENDED_SINGLE_DAY_FOOTNOTE_RE.sub(r"\1", cell)
    return TRAILING_APPENDED_RANGE_FOOTNOTE_RE.sub(r"\1", cell)


def _repair_pdf_artifacts(cell: str) -> str:
    """Repair malformed date text emitted by KMK PDFs/PDF extraction."""

    cell = BROKEN_DAY_MONTH_SEPARATOR_RE.sub(".", cell)
    cell = DOUBLE_DOT_RANGE_RE.sub(".-", cell)
    return cell


def _expand_shared_month_notation(cell: str) -> str:
    """Expand forms like `20./21.06.` into explicit month-qualified dates."""
    return SHARED_MONTH_RE.sub(r"\1.\3/\2.\3", cell)


def _collapse_cell_formatting(cell: str) -> str:
    """Collapse duplicate delimiters and normalize empty placeholders."""

    cell = "/".join(part.strip() for part in cell.split("/"))
    cell = "-".join(part.strip() for part in cell.split("-"))
    cell = cell.replace("./", "/")
    cell = re.sub(r"\.{2,}", ".", cell)
    cell = re.sub(r"/{2,}", "/", cell)
    cell = " ".join(cell.split()).strip(" ./")
    return "--" if cell and set(cell) == {"-"} else cell


def _normalize_cell(cell: str) -> str:
    cell = _normalize_cell_separators(cell)
    cell = _strip_cell_footnotes(cell)
    cell = _repair_pdf_artifacts(cell)
    cell = re.sub(r"[¹²³⁴⁵⁶⁷⁸⁹]", "", cell)
    cell = _expand_shared_month_notation(cell)
    return _collapse_cell_formatting(cell)


def _parse_header_cell(cell: str) -> tuple[str, str]:
    parts = [part.strip() for part in cell.splitlines() if part.strip()]
    if not parts:
        raise ValueError("Header cell is empty.")
    raw_label = re.sub(r"(?:\s*\d+\)|[*¹²³⁴⁵⁶⁷⁸⁹])+$", "", parts[0]).strip()
    label = COLUMN_KEY_ALIASES.get(raw_label, raw_label)
    if label == "Land":
        return label, ""
    if label not in HOLIDAY_IDS:
        raise ValueError(f"Unsupported KMK header column: {raw_label!r}.")
    year_label = parts[1] if len(parts) > 1 else ""
    return label, year_label


def _parse_school_year(value: str) -> tuple[int, int]:
    start_year_str, end_year_str = value.split("/")
    start_year = int(start_year_str)
    if len(end_year_str) == 4:
        end_year = int(end_year_str)
    else:
        end_year = (start_year // 100) * 100 + int(end_year_str)
        if end_year <= start_year:
            end_year += 100
    return start_year, end_year


def _parse_pdf_table(path: Path) -> tuple[int, dict[str, list[tuple[str, str, str]]]]:
    pdfplumber = _require_pdfplumber()
    with pdfplumber.open(path) as pdf:
        table = pdf.pages[0].extract_table()

    if not table:
        raise ValueError(f"Unable to extract table from {path.name}.")

    headers = [_parse_header_cell(cell or "") for cell in table[0]]
    column_specs = headers[1:]
    columns = [key for key, _ in column_specs]
    unknown_columns = sorted(set(columns) - HOLIDAY_IDS.keys())
    if unknown_columns:
        raise ValueError(f"Unsupported KMK holiday columns in {path.name}: {unknown_columns}.")

    rows = {}
    for raw_row in table[1:]:
        raw_label = raw_row[0] or ""
        state_label = _normalize_state_label(raw_label)
        subdiv = STATE_LABEL_TO_CODE.get(state_label)
        if subdiv is None:
            continue
        row_cells = raw_row[1:]
        if len(row_cells) != len(columns):
            raise ValueError(
                f"Unexpected KMK column count for {state_label!r} in {path.name}: "
                f"expected {len(columns)}, got {len(row_cells)}."
            )
        rows[subdiv] = [
            (column, year_label, _normalize_cell(cell or ""))
            for (column, year_label), cell in zip(column_specs, row_cells, strict=True)
        ]

    missing_subdivisions = sorted(EXPECTED_SUBDIVISIONS - rows.keys())
    extra_subdivisions = sorted(rows.keys() - EXPECTED_SUBDIVISIONS)
    if missing_subdivisions or extra_subdivisions:
        details = []
        if missing_subdivisions:
            details.append(f"missing subdivisions: {missing_subdivisions}")
        if extra_subdivisions:
            details.append(f"unexpected subdivisions: {extra_subdivisions}")
        raise ValueError(f"Unexpected KMK subdivision set in {path.name}: {', '.join(details)}.")

    school_year = next((year_label for _, year_label in column_specs if "/" in year_label), None)
    if school_year is None:
        raise ValueError(f"Missing school-year header in {path.name}.")
    start_year, _ = _parse_school_year(school_year)

    return start_year, rows


def load_pdf_sources(
    raw_pdf_dir: Path, index_url: str
) -> list[tuple[int, dict[str, list[tuple[str, str, str]]]]]:
    pdf_paths = ensure_pdf_sources(raw_pdf_dir, index_url)
    return sorted((_parse_pdf_table(pdf_path) for pdf_path in pdf_paths), key=lambda item: item[0])


def _parse_day_month(value: str) -> tuple[int, int]:
    value = value.rstrip(".")
    day, month = value.split(".")
    return int(month), int(day)


def parse_cell_ranges(cell: str) -> list[tuple[int, int, int, int]]:
    if not cell or set(cell) <= {"-", "_"}:
        return []

    matches = []
    for token in (part.strip() for part in cell.split("/")):
        if not token:
            continue

        if match := re.fullmatch(r"(\d{1,2}\.\d{1,2}\.?)\s*-\s*(\d{1,2}\.\d{1,2}\.?)", token):
            start, end = match.groups()
            sm, sd = _parse_day_month(start)
            em, ed = _parse_day_month(end)
            matches.append((sm, sd, em, ed))
            continue

        if match := re.fullmatch(r"(\d{1,2}\.?)\s*-\s*(\d{1,2}\.\d{1,2}\.?)", token):
            start, end = match.groups()
            em, ed = _parse_day_month(end)
            sd = int(start.rstrip("."))
            matches.append((em, sd, em, ed))
            continue

        if re.fullmatch(r"\d{1,2}\.\d{1,2}\.?", token):
            month, day = _parse_day_month(token)
            matches.append((month, day, month, day))
            continue

        for match in DATE_TOKEN_RE.finditer(token):
            month, day = _parse_day_month(match.group(0))
            matches.append((month, day, month, day))

    if not matches:
        raise ValueError(f"Unsupported KMK date cell format: {cell!r}.")
    return matches


def _resolve_years(
    year_label: str, month_day_range: tuple[int, int, int, int]
) -> tuple[date, date]:
    sm, sd, em, ed = month_day_range
    if "/" in year_label:
        start_year, end_year = _parse_school_year(year_label)
        if (em, ed) < (sm, sd):
            start_date = date(start_year, sm, sd)
            end_date = date(end_year, em, ed)
        else:
            range_year = start_year if sm >= 7 else end_year
            start_date = date(range_year, sm, sd)
            end_date = date(range_year, em, ed)
        return start_date, end_date

    year = int(year_label)
    return date(year, sm, sd), date(year, em, ed)


def normalize_ranges(
    sources: list[tuple[int, dict[str, list[tuple[str, str, str]]]]],
) -> dict[int, dict[str, list[tuple[int, int, int, int, int, int, str]]]]:
    data: defaultdict[int, defaultdict[str, list[tuple[int, int, int, int, int, int, str]]]]
    data = defaultdict(lambda: defaultdict(list))

    for _, rows in sources:
        for subdiv, cells in rows.items():
            for column_key, year_label, cell in cells:
                holiday_id = HOLIDAY_IDS[column_key]
                ranges = parse_cell_ranges(cell)
                # KMK lists August 1 separately, but Bavaria specifies one continuous break.
                # https://www.gesetze-bayern.de/Content/Document/BayVV_2230_1_1_0_K_13479/true
                if (
                    subdiv == "BY"
                    and year_label == "2025"
                    and holiday_id == SUMMER_BREAK
                    and ranges == [(8, 1, 8, 1), (8, 4, 9, 15)]
                ):
                    ranges = [(8, 1, 9, 15)]
                for month_day_range in ranges:
                    start_date, end_date = _resolve_years(year_label, month_day_range)
                    for year in range(start_date.year, end_date.year + 1):
                        year_start = date(year, 1, 1)
                        year_end = date(year, 12, 31)
                        active_start = max(start_date, year_start)
                        active_end = min(end_date, year_end)
                        if active_start > active_end:
                            continue
                        data[year][subdiv].append(
                            (
                                start_date.year - year,
                                start_date.month,
                                start_date.day,
                                end_date.year - year,
                                end_date.month,
                                end_date.day,
                                holiday_id,
                            )
                        )

    for year_data in data.values():
        for subdiv in year_data:
            year_data[subdiv] = sorted(set(year_data[subdiv]))

    return {year: dict(sorted(year_data.items())) for year, year_data in sorted(data.items())}


def _get_license_header() -> str:
    """Read and format the license header from docs/file_header.txt."""
    if not HEADER_PATH.exists():
        return ""

    if not (content := HEADER_PATH.read_text(encoding="utf-8").lstrip("\n")):
        return ""

    return "\n".join(
        f"# {stripped}" if (stripped := line.rstrip()) else "#" for line in content.splitlines()
    )


def render_python_module(
    data: dict[int, dict[str, list[tuple[int, int, int, int, int, int, str]]]],
) -> str:
    lines = [
        _get_license_header(),
        "",
        '"""Auto-generated Germany school holidays dataset from official KMK sources."""',
        "",
        "(",
        *(f"    {name}," for name in HOLIDAY_IDS.values()),
        f") = range({len(HOLIDAY_IDS)})",
        "",
        "GERMANY_SCHOOL_HOLIDAYS = {",
    ]

    for year, year_data in data.items():
        lines.append(f"    {year}: {{")
        for subdiv, ranges in year_data.items():
            lines.append(f'        "{subdiv}": (')
            for start_offset, sm, sd, end_offset, em, ed, holiday_id in ranges:
                lines.append(
                    "            "
                    f"({start_offset}, {sm}, {sd}, {end_offset}, {em}, {ed}, {holiday_id}),"
                )
            lines.append("        ),")
        lines.append("    },")
    lines.extend(["}", "", "__all__ = ("])
    lines.extend(
        f'    "{name}",' for name in sorted((*HOLIDAY_IDS.values(), "GERMANY_SCHOOL_HOLIDAYS"))
    )
    lines.extend([")", ""])
    return "\n".join(lines)


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", type=Path, default=DEFAULT_RAW_PDF_DIR)
    parser.add_argument("--download-url", default=DEFAULT_KMK_PAGE_URL)
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    data = normalize_ranges(load_pdf_sources(args.input_dir, args.download_url))
    OUTPUT_PATH.write_text(render_python_module(data), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
