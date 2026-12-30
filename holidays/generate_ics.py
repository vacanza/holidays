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

import sys
from argparse import ArgumentParser, ArgumentTypeError, Namespace
from collections.abc import Callable
from datetime import UTC, datetime

import holidays
from holidays.holiday_base import HolidayBase
from holidays.ical import ICalExporter
from holidays.registry import EntityLoader


class IcsGenerator:
    args: Namespace
    entity: HolidayBase
    entity_loader: Callable[..., HolidayBase]

    def __init__(self):
        parser = ArgumentParser(
            description="Generate holiday calendars in iCalendar (.ics) format."
        )
        parser.add_argument(
            "code", type=str.upper, help="Country or financial market code (e.g., US, GB, XNYS)"
        )
        parser.add_argument(
            "-y",
            "--years",
            default=str(datetime.now(UTC).year),
            type=IcsGenerator.parse_years,
            help=(
                "Year or year range (default: current year). "
                "+N includes the next N years, -N includes the previous N years"
            ),
            metavar="YYYY | YYYY-YYYY | +N | -N",
        )
        parser.add_argument(
            "-s", "--subdiv", default=None, help="Subdivision code (e.g., CA, NY, SCT)"
        )
        parser.add_argument(
            "-c",
            "--categories",
            default=None,
            type=IcsGenerator.parse_categories,
            help="Holiday categories (default: public)",
            metavar="CAT1[,CAT2,...]",
        )
        parser.add_argument(
            "-l", "--language", help="Language code for holiday names (e.g., en_US, es)"
        )
        parser.add_argument(
            "--show-language",
            action="store_true",
            help="Include LANGUAGE attribute in SUMMARY fields (requires --language)",
        )
        parser.add_argument(
            "--refresh-interval-weeks",
            type=IcsGenerator.parse_refresh_interval_weeks,
            default=None,
            metavar="WEEKS",
            help="Suggested calendar refresh interval in weeks (positive integer)",
        )
        parser.add_argument(
            "--no-observed",
            action="store_true",
            help="Exclude observed holidays",
        )

        output_group = parser.add_mutually_exclusive_group()
        output_group.add_argument("-o", "--output", help="Output file path")
        output_group.add_argument(
            "--output-template",
            help=(
                "Output filename template. Available placeholders: {code}, {subdiv}, "
                "{language}, {categories}, {start_year}, {end_year}, {all}, {today}. "
                "Use '{{' and '}}' for literal '{' and '}'"
            ),
        )

        list_group = parser.add_mutually_exclusive_group()
        list_group.add_argument(
            "--list-subdivisions", action="store_true", help="List supported subdivisions"
        )
        list_group.add_argument(
            "--list-categories", action="store_true", help="List supported holiday categories"
        )
        list_group.add_argument(
            "--list-languages", action="store_true", help="List supported languages"
        )
        self.args = parser.parse_args()

    @staticmethod
    def parse_years(years: str) -> tuple[int, int]:
        try:
            if years.startswith(("+", "-")):
                offset = int(years)
                current_year = datetime.now(UTC).year
                return (
                    (current_year, current_year + offset)
                    if offset > 0
                    else (current_year + offset, current_year)
                )

            if "-" in years:
                start, end = map(int, years.split("-", 1))
                if start > end:
                    raise ArgumentTypeError(
                        "Invalid year range: start year must not be greater than end year"
                    )
                return start, end

            year = int(years)
            return year, year

        except ValueError:
            raise ArgumentTypeError(
                f"Invalid years value: '{years}'. Expected YYYY, YYYY-YYYY, +N, or -N"
            )

    @staticmethod
    def parse_categories(value: str) -> list[str]:
        return [category.strip().lower() for category in value.split(",")]

    @staticmethod
    def parse_refresh_interval_weeks(value: str) -> int:
        try:
            weeks = int(value)
            if weeks < 1:
                raise ValueError
        except ValueError:
            raise ArgumentTypeError(
                f"Invalid refresh interval: '{value}'. Expected a positive integer"
            )
        return weeks

    def validate_code(self) -> None:
        entity_loader = getattr(holidays, self.args.code, None)
        if entity_loader is None or not isinstance(entity_loader, EntityLoader):
            raise SystemExit(f"Unsupported entity code: '{self.args.code}'")

        self.entity_loader = entity_loader
        self.entity = entity_loader()

    def validate_years(self) -> None:
        entity_start_year, entity_end_year = self.entity.start_year, self.entity.end_year
        start_year, end_year = self.args.years
        if start_year < entity_start_year or end_year > entity_end_year:
            year_part = (
                f"year {start_year} is not supported"
                if start_year == end_year
                else f"year range {start_year}-{end_year} is not fully supported"
            )
            print(
                f"Warning: {year_part} for {self.args.code} "
                f"(supported: {entity_start_year}-{entity_end_year}). "
                "Holidays may be incomplete or missing.",
                file=sys.stderr,
            )

    def validate_subdiv(self) -> None:
        if not self.args.subdiv:
            return None

        try:
            self.entity_loader(subdiv=self.args.subdiv)

        except NotImplementedError:
            raise SystemExit(
                f"Subdivision '{self.args.subdiv}' is not supported for {self.args.code}. "
                "Use --list-subdivisions to see supported values"
            )

    def validate_categories(self) -> None:
        if not self.args.categories:
            return None

        unknown_categories = set(self.args.categories).difference(self.entity.supported_categories)
        if unknown_categories:
            raise SystemExit(
                f"Unknown categories for {self.args.code}: "
                f"{', '.join(sorted(unknown_categories))}. "
                "Use --list-categories to see supported values"
            )

    def validate_language(self) -> None:
        if not self.args.language:
            if self.args.show_language:
                raise SystemExit("--show-language requires --language")
            return None

        if self.args.language not in self.entity.supported_languages:
            raise SystemExit(
                f"Language '{self.args.language}' is not supported for {self.args.code}. "
                "Use --list-languages to see supported values"
            )

    def validate_output_template(self, placeholders: set[str]) -> None:
        template = self.args.output_template
        if not template:
            return None

        field_names = []
        i = 0
        n = len(template)
        while i < n:
            if i + 1 < n and (template[i : i + 2] == "{{" or template[i : i + 2] == "}}"):
                i += 2
            elif template[i] == "{":
                end = template.find("}", i + 1)
                if end == -1:
                    raise SystemExit("Invalid output template")

                field_names.append(template[i + 1 : end])
                i = end + 1
            elif template[i] == "}":
                raise SystemExit("Invalid output template")
            else:
                i += 1

        if not field_names:
            raise SystemExit("Output template must contain at least one placeholder")

        for field_name in field_names:
            if field_name not in placeholders:
                supported = ", ".join(f"{{{p}}}" for p in sorted(placeholders))
                raise SystemExit(
                    f"Unknown placeholder '{{{field_name}}}' in output template. "
                    f"Supported placeholders: {supported}"
                )

    def handle_list_options(self) -> bool:
        if self.args.list_subdivisions:
            print(f"Supported subdivisions for {self.args.code}:")
            print(", ".join(self.entity.subdivisions))
            return True

        if self.args.list_categories:
            print(f"Supported holiday categories for {self.args.code}:")
            print(", ".join(self.entity.supported_categories))
            return True

        if self.args.list_languages:
            print(f"Supported languages for {self.args.code}:")
            print(", ".join(self.entity.supported_languages))
            return True

        return False

    def get_default_output_template(self) -> str:
        start_year, end_year = self.args.years
        parts = ["{code}"]

        if self.args.subdiv:
            parts.append("{subdiv}")

        if self.args.language:
            parts.append("{language}")

        if self.args.categories:
            parts.append("{categories}")

        parts.append("{start_year}")

        if start_year != end_year:
            parts.append("{end_year}")

        return f"{'_'.join(parts)}.ics"

    def run(self) -> None:
        self.validate_code()
        if self.handle_list_options():
            return None
        self.validate_years()
        self.validate_subdiv()
        self.validate_language()
        self.validate_categories()

        start_year, end_year = self.args.years

        if self.args.output:
            output_path = self.args.output
        else:
            values = {
                "code": self.args.code,
                "subdiv": (self.args.subdiv or "ALL").upper().replace(" ", "_"),
                "language": self.args.language.upper() if self.args.language else "DEFAULT",
                "categories": (
                    "_".join(self.args.categories).upper() if self.args.categories else "PUBLIC"
                ),
                "start_year": start_year,
                "end_year": end_year,
                "today": datetime.now(UTC).strftime("%Y%m%d"),
            }
            values["all"] = (
                self.get_default_output_template().format(**values).removesuffix(".ics")
            )
            self.validate_output_template(set(values))
            template = self.args.output_template or self.get_default_output_template()
            output_path = template.format(**values)

        try:
            holiday_obj = self.entity_loader(
                subdiv=self.args.subdiv,
                years=range(start_year, end_year + 1),
                categories=self.args.categories,
                language=self.args.language,
                observed=not self.args.no_observed,
            )
            ICalExporter(
                holiday_obj,
                show_language=self.args.show_language,
                refresh_interval_weeks=self.args.refresh_interval_weeks,
            ).save_ics(output_path)

        except Exception as e:
            raise SystemExit(f"Failed to generate calendar: {e}")


def main():  # pragma: no cover
    IcsGenerator().run()


if __name__ == "__main__":  # pragma: no cover
    main()
