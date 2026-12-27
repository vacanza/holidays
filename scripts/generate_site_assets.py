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

import html
import json
import shutil
import sys
import unicodedata
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from pathlib import Path
from time import perf_counter
from urllib.parse import quote

sys.path.insert(0, str(Path.cwd()))  # Make holidays visible.

from holidays import (
    HolidayBase,
    country_holidays,
    financial_holidays,
    list_supported_countries,
    list_supported_financial,
)
from holidays.ical import ICalExporter

# Configuration Defaults
DEFAULT_YEAR_START = 2015
DEFAULT_YEAR_END = 2035

OUTPUT_DIR = Path("site/downloads/ics")
WEBCAL_BASE = "webcal://vacanza.github.io/holidays/downloads/ics/"

HTML_INDEX_HEADER = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Holiday Calendar Downloads</title>
<style>
body { font-family: system-ui, sans-serif; margin: 2rem auto; padding: 0 1rem; max-width: 1400px;
        color: #222; }
table { border-collapse: collapse; width: 100%; }
th, td { border: 1px solid #ddd; padding: .65rem; text-align: left; }
th { background: #f3f3f3; }
tbody tr:nth-child(even) { background: #fafafa; }
a { margin-right: .35rem; }
input { padding: .6rem; margin: 1rem 0; max-width: 100%; width: 24rem; }
th button { font: inherit; color: inherit; border: 0; background: none; padding: 0;
            cursor: pointer; }
</style>
</head>
<body>
<h1>Holiday Calendar Downloads</h1>
<p>Browse available holiday calendars. Download ICS or JSON files,
or use Webcal to subscribe in a compatible calendar application.</p>
<div id="controls"></div>
<table id="calendars">
<thead><tr>
<th>Country / Market</th>
<th>Type</th>
<th>Subdivision</th>
<th>Language</th>
<th>Category</th>
<th>Available formats</th>
</tr></thead>
<tbody>
"""

HTML_INDEX_FOOTER = """</tbody>
</table>
<script>
const table = document.getElementById("calendars");
const body = table.tBodies[0];
const columns = [...table.tHead.rows[0].cells].slice(0, -1);
const labels = columns.map((th) => th.textContent);

const items = Array.from(body.rows, (row) => {
    const keys = Array.from(columns, (_, i) => row.cells[i].textContent);
    return { row, keys, text: keys.join(" ").toLowerCase() };
});

const search = document.createElement("input");
search.type = "search";
search.placeholder = "Search countries, languages, or categories";
search.setAttribute("aria-label", "Search holiday calendars");
document.getElementById("controls").appendChild(search);

search.addEventListener("input", () => {
    const query = search.value.toLowerCase();
    for (const { row, text } of items) {
        row.hidden = !text.includes(query);
    }
});

const collator = new Intl.Collator("en", { numeric: true, sensitivity: "base" });
let sortColumn = -1;
let ascending = true;

const buttons = columns.map((th, index) => {
    const button = document.createElement("button");
    th.replaceChildren(button);
    button.addEventListener("click", () => {
        ascending = sortColumn === index ? !ascending : true;
        sortColumn = index;
        const sign = ascending ? 1 : -1;
        items.sort((a, b) => sign * collator.compare(a.keys[index], b.keys[index]));

        const fragment = document.createDocumentFragment();
        for (const { row } of items) fragment.appendChild(row);
        body.appendChild(fragment);

        const direction = ascending ? "ascending" : "descending";
        columns.forEach((header, i) => {
            const active = i === sortColumn;
            buttons[i].textContent = labels[i] + (active ? (ascending ? " ↑" : " ↓") : " ↕");
            buttons[i].setAttribute(
                "aria-label",
                "Sort by " + labels[i] + (active ? ", currently " + direction : "")
            );
            header.setAttribute("aria-sort", active ? direction : "none");
        });
    });
    button.textContent = labels[index] + " ↕";
    button.setAttribute("aria-label", "Sort by " + labels[index]);
    th.setAttribute("aria-sort", "none");
    return button;
});
</script>
</body>
</html>
"""


LANGUAGES = {
    # --- Base Languages ---
    "am": "Amharic",
    "ar": "Arabic",
    "as": "Assamese",
    "az": "Azerbaijani",
    "be": "Belarusian",
    "bg": "Bulgarian",
    "bn": "Bengali",
    "bs": "Bosnian",
    "ca": "Catalan",
    "cnr": "Montenegrin",
    "cs": "Czech",
    "da": "Danish",
    "de": "German",
    "dv": "Dhivehi",
    "dz": "Dzongkha",
    "el": "Greek",
    "es": "Spanish",
    "et": "Estonian",
    "fi": "Finnish",
    "fil": "Filipino",
    "fo": "Faroese",
    "fr": "French",
    "fy": "Western Frisian",
    "ga": "Irish",
    "gu": "Gujarati",
    "he": "Hebrew",
    "hi": "Hindi",
    "hr": "Croatian",
    "ht": "Haitian Creole",
    "hu": "Hungarian",
    "hy": "Armenian",
    "id": "Indonesian",
    "is": "Icelandic",
    "it": "Italian",
    "ja": "Japanese",
    "ka": "Georgian",
    "kab": "Kabyle",
    "kk": "Kazakh",
    "kl": "Kalaallisut (Greenlandic)",
    "km": "Khmer",
    "kn": "Kannada",
    "ko": "Korean",
    "ky": "Kirghiz",
    "lb": "Luxembourgish",
    "lo": "Lao",
    "lt": "Lithuanian",
    "lv": "Latvian",
    "mg": "Malagasy",
    "mk": "Macedonian",
    "ml": "Malayalam",
    "mn": "Mongolian",
    "mr": "Marathi",
    "ms": "Malay",
    "mt": "Maltese",
    "my": "Burmese",
    "ne": "Nepali",
    "nl": "Dutch",
    "no": "Norwegian",
    "or": "Odia",
    "pa": "Panjabi",
    "pl": "Polish",
    "ro": "Romanian",
    "ru": "Russian",
    "rw": "Kinyarwanda",
    "sk": "Slovak",
    "sl": "Slovenian",
    "so": "Somali",
    "sq": "Albanian",
    "sr": "Serbian",
    "sv": "Swedish",
    "sw": "Swahili",
    "ta": "Tamil",
    "te": "Telugu",
    "tet": "Tetum",
    "tg": "Tajik",
    "th": "Thai",
    "ti": "Tigrinya",
    "tk": "Turkmen",
    "tkl": "Tokelauan",
    "to": "Tongan",
    "tr": "Turkish",
    "tvl": "Tuvaluan",
    "uk": "Ukrainian",
    "uz": "Uzbek",
    "vi": "Vietnamese",
    "zgh": "Tamazight",
    # --- Arabic Locales ---
    "ar_EG": "Arabic (Egypt)",
    "ar_QA": "Arabic (Qatar)",
    "ar_SD": "Arabic (Sudan)",
    # --- Cocos Islands ---
    "coa_CC": "Cocos Islands Malay",
    # --- English Locales ---
    "en_AG": "English (Antigua and Barbuda)",
    "en_AI": "English (Anguilla)",
    "en_AU": "English (Australia)",
    "en_BB": "English (Barbados)",
    "en_BF": "English (Burkina Faso)",
    "en_BD": "English (Bangladesh)",
    "en_BM": "English (Bermuda)",
    "en_BQ": "English (Bonaire, Sint Eustatius and Saba)",
    "en_BS": "English (Bahamas)",
    "en_BW": "English (Botswana)",
    "en_BZ": "English (Belize)",
    "en_CA": "English (Canada)",
    "en_CC": "English (Cocos Islands)",
    "en_CI": "English (Ivory Coast)",
    "en_CK": "English (Cook Islands)",
    "en_CM": "English (Cameroon)",
    "en_CX": "English (Christmas Island)",
    "en_CY": "English (Cyprus)",
    "en_DM": "English (Dominica)",
    "en_ET": "English (Ethiopia)",
    "en_FJ": "English (Fiji)",
    "en_FM": "English (Micronesia)",
    "en_GB": "English (United Kingdom)",
    "en_GD": "English (Grenada)",
    "en_GG": "English (Guernsey)",
    "en_GH": "English (Ghana)",
    "en_GM": "English (Gambia)",
    "en_GS": "English (South Georgia & South Sandwich Islands)",
    "en_GY": "English (Guyana)",
    "en_HK": "English (Hong Kong)",
    "en_IE": "English (Ireland)",
    "en_IN": "English (India)",
    "en_JE": "English (Jersey)",
    "en_JM": "English (Jamaica)",
    "en_KE": "English (Kenya)",
    "en_KI": "English (Kiribati)",
    "en_KN": "English (Saint Kitts and Nevis)",
    "en_LC": "English (Saint Lucia)",
    "en_LR": "English (Liberia)",
    "en_LS": "English (Lesotho)",
    "en_MH": "English (Marshall Islands)",
    "en_MO": "English (Macau)",
    "en_MS": "English (Montserrat)",
    "en_MU": "English (Mauritius)",
    "en_MW": "English (Malawi)",
    "en_NA": "English (Namibia)",
    "en_NF": "English (Norfolk Island)",
    "en_NG": "English (Nigeria)",
    "en_NR": "English (Nauru)",
    "en_NU": "English (Niue)",
    "en_NZ": "English (New Zealand)",
    "en_PG": "English (Papua New Guinea)",
    "en_PH": "English (Philippines)",
    "en_PK": "English (Pakistan)",
    "en_PN": "English (Pitcairn Islands)",
    "en_PW": "English (Palau)",
    "en_SB": "English (Solomon Islands)",
    "en_SC": "English (Seychelles)",
    "en_SG": "English (Singapore)",
    "en_SL": "English (Sierra Leone)",
    "en_SS": "English (South Sudan)",
    "en_SZ": "English (Eswatini)",
    "en_TC": "English (Turks and Caicos Islands)",
    "en_TK": "English (Tokelau)",
    "en_TL": "English (Timor-Leste)",
    "en_TT": "English (Trinidad and Tobago)",
    "en_UG": "English (Uganda)",
    "en_US": "English (United States)",
    "en_VC": "English (Saint Vincent and the Grenadines)",
    "en_VG": "English (British Virgin Islands)",
    "en_VU": "English (Vanuatu)",
    "en_WS": "English (Samoa)",
    "en_ZA": "English (South Africa)",
    "en_ZM": "English (Zambia)",
    "en_ZW": "English (Zimbabwe)",
    # --- Spanish Locales ---
    "es_US": "Spanish (United States)",
    # --- Persian / Pashto Locales ---
    "fa_AF": "Persian (Afghanistan)",
    "fa_IR": "Persian (Iran)",
    "ps_AF": "Pashto (Afghanistan)",
    # --- French Locales ---
    "fr_BI": "French (Burundi)",
    "fr_BJ": "French (Benin)",
    "fr_HT": "French (Haiti)",
    "fr_MC": "French (Monaco)",
    "fr_NE": "French (Niger)",
    "fr_SN": "French (Senegal)",
    "fr_TN": "French (Tunisia)",
    "fr_VU": "French (Vanuatu)",
    # --- Italian Locales ---
    "it_IT": "Italian (Italy)",
    # --- Korean Locales ---
    "ko_KP": "Korean (North Korea)",
    # --- Malay Locales ---
    "ms_MY": "Malay (Malaysia)",
    # --- Papiamento Locales ---
    "pap_AW": "Papiamento (Aruba)",
    "pap_BQ": "Papiamento (Bonaire, Sint Eustatius and Saba)",
    "pap_CW": "Papiamento (Curaçao)",
    # --- Portuguese Locales ---
    "pt_AO": "Portuguese (Angola)",
    "pt_BR": "Portuguese (Brazil)",
    "pt_CV": "Portuguese (Cabo Verde)",
    "pt_GQ": "Portuguese (Equatorial Guinea)",
    "pt_GW": "Portuguese (Guinea-Bissau)",
    "pt_MO": "Portuguese (Macau)",
    "pt_MZ": "Portuguese (Mozambique)",
    "pt_PT": "Portuguese (Portugal)",
    "pt_ST": "Portuguese (Sao Tome and Principe)",
    "pt_TL": "Portuguese (Timor Leste)",
    # --- Russian Locales ---
    "ru_KG": "Russian (Kyrgyzstan)",
    "ru_KZ": "Russian (Kazakhstan)",
    "ru_UZ": "Russian (Uzbekistan)",
    # --- Sinhala / Tamil Locales ---
    "si_LK": "Sinhala (Sri Lanka)",
    "ta_LK": "Tamil (Sri Lanka)",
    # --- Swedish Locales ---
    "sv_FI": "Swedish (Finland)",
    # --- Urdu Locales ---
    "ur_PK": "Urdu (Pakistan)",
    # --- Chinese Locales ---
    "zh_CN": "Chinese (Simplified)",
    "zh_HK": "Chinese (Hong Kong)",
    "zh_MO": "Chinese (Macau)",
    "zh_TW": "Chinese (Traditional)",
}


def write_assets(h_obj: HolidayBase, filename_base: str, out_dir: Path) -> None:
    """Write the ICS and JSON files to the disk."""
    if not h_obj:
        return

    try:
        ICalExporter(h_obj, refresh_interval_weeks=1).save_ics(out_dir / f"{filename_base}.ics")

        # Inline JSON generation.
        json_data = json.dumps(
            [{"date": dt.isoformat(), "name": name} for dt, name in sorted(h_obj.items())],
            ensure_ascii=False,
        )
        (out_dir / f"{filename_base}.json").write_text(json_data, encoding="utf-8", newline="\n")
    except Exception as e:
        print(f"Error writing {filename_base}: {e}")


def process_entity(args) -> tuple[str, str, dict]:
    """Worker that generates assets for a single Country/Market."""
    code, is_country = args

    holidays_func = country_holidays if is_country else financial_holidays
    instance = holidays_func(code)

    # Prepare metadata.
    docstring = instance.__class__.__base__.__doc__ or ""
    name = docstring.split("\n")[0].split("holidays")[0].strip()
    languages = instance.supported_languages or ["en_US"]
    categories = instance.supported_categories
    default_lang = getattr(instance, "default_language", None) or "en_US"

    subdivision_aliases = instance.get_subdivision_aliases()
    subdivisions_map = {
        subdiv: subdivision_aliases[subdiv][0] if subdivision_aliases[subdiv] else subdiv
        for subdiv in instance.subdivisions
    }

    languages_map = {lang: LANGUAGES.get(lang, lang) for lang in sorted(languages)}
    manifest_entry = {
        "name": name,
        "subdivisions": subdivisions_map,
        "languages": languages_map,
        "categories": sorted(categories),
        "default_language": default_lang,
    }

    print(f"Processing {code} ({name})...")

    entity_type = "countries" if is_country else "financial"

    out_dir = OUTPUT_DIR / entity_type / code
    out_dir.mkdir(parents=True, exist_ok=True)
    for subdiv in (None, *instance.subdivisions):
        for language in languages:
            for category in categories:
                filename = f"{subdiv or 'ALL'}_{language}_{category}"
                try:
                    h_obj = holidays_func(
                        code,
                        subdiv=subdiv,
                        years=range(DEFAULT_YEAR_START, DEFAULT_YEAR_END + 1),
                        language=language,
                        categories=category,
                    )
                    write_assets(h_obj, filename, out_dir)
                except Exception as e:
                    print(f"Failed {filename} for {code}: {e}")

    return entity_type, code, manifest_entry


@cache
def _sort_key(text: str) -> str:
    """Return casefolded ASCII-only text, so "Åland" sorts among "A"."""
    return unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii").casefold()


def generate_html_index(manifest: dict[str, dict], output_dir: Path = OUTPUT_DIR) -> None:
    """Generate a static HTML index for available calendar artifacts."""
    entities = sorted(
        (
            (entity_type, code, metadata)
            for entity_type, group in manifest.items()
            for code, metadata in group.items()
        ),
        key=lambda x: (_sort_key(x[2]["name"]), x[1]),
    )

    index_path = output_dir / "index.html"
    with index_path.open("w", encoding="utf-8", newline="\n") as f:
        f.write(HTML_INDEX_HEADER)

        for entity_type, code, metadata in entities:
            existing = {p.name for p in (output_dir / entity_type / code).iterdir()}
            entity_cells = (
                f"<td>{html.escape(metadata['name'])} ({html.escape(code)})</td>\n"
                f"<td>{entity_type}</td>\n"
            )
            subdivisions = {
                "ALL": "Nationwide",
                **dict(sorted(metadata["subdivisions"].items(), key=lambda x: _sort_key(x[1]))),
            }
            languages = sorted(metadata["languages"].items(), key=lambda x: _sort_key(x[1]))

            lines = []
            for subdiv_code, subdiv_name in subdivisions.items():
                subdiv_cell = f"<td>{html.escape(subdiv_name)}</td>\n"
                for language, language_name in languages:
                    language_cell = (
                        f"<td>{html.escape(language_name)} ({html.escape(language)})</td>\n"
                    )
                    for category in metadata["categories"]:
                        filename = f"{subdiv_code}_{language}_{category}"
                        has_ics = f"{filename}.ics" in existing
                        has_json = f"{filename}.json" in existing
                        if not (has_ics or has_json):
                            continue

                        base = quote(f"{entity_type}/{code}/{filename}")
                        links = []
                        if has_ics:
                            links.append(f'<a href="{base}.ics" download>ICS</a>')
                            links.append(f'<a href="{WEBCAL_BASE}{base}.ics">Webcal</a>')
                        if has_json:
                            links.append(f'<a href="{base}.json" download>JSON</a>')

                        lines.append(
                            f"<tr>\n{entity_cells}{subdiv_cell}{language_cell}"
                            f"<td>{html.escape(category)}</td>\n"
                            f"<td>{' | '.join(links)}</td>\n</tr>\n"
                        )
            f.writelines(lines)

        f.write(HTML_INDEX_FOOTER)

    print(f"Wrote HTML index to {index_path}")


def main() -> None:
    print(f"--- Generating to {OUTPUT_DIR} ---")
    po_time_start = perf_counter()

    # Inline output dir cleaning.
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    work_items = [(c, True) for c in list_supported_countries(include_aliases=False)]
    work_items += [(m, False) for m in list_supported_financial(include_aliases=False)]

    print(f"Found {len(work_items)} entities to process.")
    manifest: dict[str, dict] = {"countries": {}, "financial": {}}

    with ProcessPoolExecutor() as executor:
        for result in executor.map(process_entity, work_items):
            if result:
                etype, code, meta = result
                manifest[etype][code] = meta

    generate_html_index(manifest)

    po_time_end = perf_counter()
    print(f"[TIMER] Total generating runtime: {po_time_end - po_time_start:.2f} seconds")

    manifest_path = OUTPUT_DIR / "index.json"
    print(f"Writing manifest to {manifest_path}...")
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n"
    )
    print("Done.")


if __name__ == "__main__":
    main()
