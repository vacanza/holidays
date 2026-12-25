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

from __future__ import annotations

import json
import re
import uuid
from datetime import UTC, date, datetime
from functools import cached_property
from pathlib import Path
from typing import TYPE_CHECKING

from holidays.calendars.gregorian import _timedelta
from holidays.holiday_base import HolidaySum
from holidays.version import __version__

if TYPE_CHECKING:
    from collections.abc import Iterable

    from holidays.holiday_base import HolidayBase

# iCal-specific constants
CONTENT_LINE_DELIMITER = "\r\n"
CONTENT_LINE_DELIMITER_WRAP = f"{CONTENT_LINE_DELIMITER} "
CONTENT_LINE_MAX_LENGTH = 75
# C0 (except HTAB) and DEL control characters are not allowed in a `TEXT` value.
# LF is not matched here as line breaks are escaped separately.
CONTROL_CHARACTERS_PATTERN = re.compile(r"[\x00-\x08\x0b-\x1f\x7f]")
LINE_BREAK_PATTERN = re.compile(r"\r\n|[\n\r\x0b\x0c\x1c-\x1e\x85\u2028\u2029]")
UID_DOMAIN = "holidays.vacanza.dev"
UID_NAMESPACE = uuid.uuid5(uuid.NAMESPACE_DNS, UID_DOMAIN)


class ICalExporter:
    """Export holiday data in the iCalendar format.

    The generated content follows
    [RFC 5545](https://web.archive.org/web/20260815171151/https://datatracker.ietf.org/doc/html/rfc5545).
    """

    def __init__(
        self,
        instance: HolidayBase,
        show_language: bool = False,
        *,
        refresh_interval_weeks: int | None = None,
    ) -> None:
        """Initialize iCalendar exporter.

        Args:
            instance:
                [`HolidayBase`][holidays.holiday_base.HolidayBase] object
                containing holiday data.

            show_language:
                Determines whether to include the `;LANGUAGE=` attribute in the
                `SUMMARY` field. Defaults to `False`.

                If the [`HolidayBase`][holidays.holiday_base.HolidayBase] object
                has a `language` attribute, it will be used. Otherwise,
                `default_language` will be used if available.

                If neither attribute exists and `show_language=True`, an
                exception will be raised.

            refresh_interval_weeks:
                Suggested refresh interval in weeks for calendar clients
                subscribed to the published calendar. Emits the `REFRESH-INTERVAL`
                ([RFC 7986](https://web.archive.org/web/20260611035104/https://datatracker.ietf.org/doc/html/rfc7986))
                and `X-PUBLISHED-TTL` properties. Defaults to `None` (not emitted).
        """
        self.holidays = instance
        self.holidays_version = __version__
        self.ical_timestamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
        self.show_language = show_language

        language = getattr(self.holidays, "language", None) or getattr(
            self.holidays, "default_language", None
        )
        self.language = (
            self._validate_language(language)
            if isinstance(language, str)
            and language in getattr(self.holidays, "supported_languages", [])
            else None
        )

        if self.show_language and self.language is None:
            raise ValueError("LANGUAGE cannot be included because the language code is missing.")

        if refresh_interval_weeks is not None and (
            type(refresh_interval_weeks) is not int or refresh_interval_weeks < 1
        ):
            raise ValueError(
                f"Invalid refresh interval: {refresh_interval_weeks}. Expected a positive integer."
            )
        self.refresh_interval_weeks = refresh_interval_weeks

    def _validate_language(self, language: str) -> str:
        """Validate the language code to ensure it complies with
        [RFC 5646](https://web.archive.org/web/20261001095044/https://datatracker.ietf.org/doc/html/rfc5646).

        In the current implementation, all languages must comply with
        either [ISO 639-1 or ISO 639-2](https://web.archive.org/web/20261003082739/https://www.loc.gov/standards/iso639-2/php/code_list.php)
        if specified (part of [RFC 5646](https://web.archive.org/web/20261001095044/https://datatracker.ietf.org/doc/html/rfc5646)).

        Args:
            language:
                The language code to validate.

        Returns:
            Validated language code.
        """
        # Remove whitespace (if any), transforms HolidaysBase default to RFC 5646 compliant
        # i.e. `en_US` to `en-US`.
        language = language.strip().replace("_", "-")

        # ISO 639-1 and ISO 639-2 patterns, in compliance with RFC 5646.
        iso639_pattern = re.compile(r"^[a-z]{2,3}(?:-[A-Z]{2})?$")

        if not iso639_pattern.fullmatch(language):
            raise ValueError(
                f"Invalid language tag: '{language}'. Expected format follows "
                "ISO 639-1 or ISO 639-2, e.g., 'en', 'en-US'. For more details, "
                "refer to: https://www.loc.gov/standards/iso639-2/php/code_list.php."
            )
        return language

    @cached_property
    def entity_name(self) -> str:
        """Human-readable name of the exported entity.

        Taken from the docstring of a class that defines `country` or `market`
        (e.g. `Belgium holidays.`), ignoring holiday group mixins. Falls back to
        the entity code(s) for combined or custom holiday objects.
        """
        for cls in type(self.holidays).__mro__:
            if not (getattr(cls, "country", None) or getattr(cls, "market", None)):
                continue
            if match := re.fullmatch(
                r"(.+) holidays\.", (cls.__doc__ or "").strip().split("\n")[0]
            ):
                # Drop ISO 3166-style articles, e.g. "United States of America (the)".
                return match.group(1).removesuffix(" (the)")

        if (
            isinstance(self.holidays, HolidaySum)
            and (country := self.holidays.country)
            and (market := self.holidays.market)
        ):
            return ", ".join(
                (country if isinstance(country, list) else [country])
                + (market if isinstance(market, list) else [market])
            )

        codes = self.holidays._entity_code
        return ", ".join(codes) if isinstance(codes, list) else codes or ""

    @cached_property
    def calendar_name(self) -> str:
        """Calendar display name used for the `X-WR-CALNAME` property.

        Examples: `Thailand Public Holidays [th]`, `Israel School Holidays [he]`,
        `Belgium Public Holidays [en-US]`.
        """
        parts = [self.entity_name] if self.entity_name else []

        # Skip subdiv when it duplicates the entity code (e.g. MP, VI territories).
        if (subdiv := self.holidays.subdiv) and subdiv != self.holidays._entity_code:
            parts.append(f"({', '.join(subdiv) if isinstance(subdiv, list) else subdiv})")

        parts.append(
            ", ".join(
                category.replace("_", " ").title() for category in self.holidays._sorted_categories
            )
        )
        parts.append("Holidays")

        if self.language:
            parts.append(f"[{self.language}]")

        return " ".join(parts)

    @cached_property
    def _uid_prefix(self) -> str:
        """Entity-specific part of the event UID key."""
        codes = self.holidays._entity_code
        subdiv = self.holidays.subdiv
        if (
            isinstance(self.holidays, HolidaySum)
            and self.holidays.country
            and self.holidays.market
        ):
            # HolidaySum combines codes and subdivisions separately; use its original
            # operands to keep each subdivision associated with its country or market.
            entities = sorted(
                {
                    (
                        getattr(operand, "country", None) or "",
                        getattr(operand, "market", None) or "",
                        operand.subdiv or "",
                    )
                    for operand in self.holidays.holidays
                }
            )
            codes = json.dumps(entities, separators=(",", ":"))
            subdiv = None
        return "|".join(
            (
                ",".join(codes) if isinstance(codes, list) else codes or "",
                ",".join(subdiv) if isinstance(subdiv, list) else subdiv or "",
                self.language or "",
                ",".join(sorted(self.holidays.categories)),
            )
        )

    def _generate_uid(self, dt: date, holiday_name: str, holiday_length: int) -> str:
        """Generate a deterministic event UID.

        The UID is a UUID5 of the entity, subdivision, language, categories, holiday
        name, start date and length, so it stays the same across runs and library
        versions. Calendar clients rely on this to update subscribed events in place.

        Args:
            dt:
                Holiday start date.

            holiday_name:
                Holiday name.

            holiday_length:
                Holiday length in days.

        Returns:
            The event UID.
        """
        key = f"{self._uid_prefix}|{holiday_name}|{dt.isoformat()}|{holiday_length}"
        return f"{uuid.uuid5(UID_NAMESPACE, key)}@{UID_DOMAIN}"

    def _escape_text(self, text: str) -> str:
        """Escape special characters in a `TEXT` value per RFC 5545.

        Backslashes, semicolons and commas are backslash-escaped, line breaks
        (anything `str.splitlines` treats as a line boundary, e.g. `CRLF`, `CR`,
        `LF`, `U+0085`, `U+2028`, `U+2029`) are encoded as a literal `\\n`
        (trailing ones included), and the remaining control characters (except
        `HTAB`) are removed, as they are not allowed in a `TEXT` value.

        Args:
            text:
                The text to escape.

        Returns:
            The escaped text.
        """
        return (
            CONTROL_CHARACTERS_PATTERN.sub("", LINE_BREAK_PATTERN.sub("\n", text))
            .replace("\\", "\\\\")
            .replace(";", "\\;")
            .replace(",", "\\,")
            .replace("\n", "\\n")
        )

    def _fold_line(self, line: str) -> str:
        """Fold long lines according to RFC 5545.

        Content lines SHOULD NOT exceed 75 octets. If a line is too long,
        it must be split into multiple lines, with each continuation line
        starting with a space.

        Args:
            line:
                The content line to be folded.

        Returns:
            The folded content line.
        """
        if line.isascii():
            # Simple split for ASCII: every (CONTENT_LINE_MAX_LENGTH - 1) chars,
            # as first char of the next line is space
            if len(line) > CONTENT_LINE_MAX_LENGTH:
                return CONTENT_LINE_DELIMITER_WRAP.join(
                    line[i : i + CONTENT_LINE_MAX_LENGTH - 1]
                    for i in range(0, len(line), CONTENT_LINE_MAX_LENGTH - 1)
                )

        elif len(line.encode()) > CONTENT_LINE_MAX_LENGTH:
            # Handle non-ASCII text while respecting byte length
            parts = []
            part_start = 0
            part_len = 0
            for i, char in enumerate(line):
                char_byte_len = len(char.encode())
                part_len += char_byte_len

                if part_len > CONTENT_LINE_MAX_LENGTH:
                    parts.append(line[part_start:i])
                    part_start = i
                    part_len = char_byte_len + 1  # line start with space

            parts.append(line[part_start:])
            return CONTENT_LINE_DELIMITER_WRAP.join(parts)

        # Return as-is if it doesn't exceed the limit
        return line

    def _generate_event(
        self, dt: date, holiday_name: str, holiday_length: int = 1
    ) -> Iterable[str]:
        """Generate a single holiday event.

        Args:
            dt:
                Holiday date.

            holiday_name:
                Holiday name.

            holiday_length:
                Holiday length in days, default to 1.

        Returns:
            Iterable of iCalendar format event lines.
        """
        # SEMICOLON is used as a delimiter in HolidayBase (HOLIDAY_NAME_DELIMITER = "; "),
        # so a name with a semicolon gets split into two separate `VEVENT`s.
        language_tag = f";LANGUAGE={self.language}" if self.show_language else ""

        yield "BEGIN:VEVENT"
        yield f"DTSTAMP:{self.ical_timestamp}"
        yield f"UID:{self._generate_uid(dt, holiday_name, holiday_length)}"
        yield self._fold_line(f"SUMMARY{language_tag}:{self._escape_text(holiday_name)}")
        yield f"DTSTART;VALUE=DATE:{dt:%Y%m%d}"
        yield f"DURATION:P{holiday_length}D"
        if len(self.holidays.categories) == 1:
            yield self._fold_line(
                f"CATEGORIES:{self._escape_text(next(iter(self.holidays.categories)).upper())}"
            )
        yield "END:VEVENT"

    def generate(self, return_bytes: bool = False) -> str | bytes:
        """Generate iCalendar data.

        Args:
            return_bytes:
                If `True`, return bytes instead of string.

        Returns:
            The complete iCalendar data
            (string or UTF-8 bytes depending on return_bytes).
        """
        lines = [
            "BEGIN:VCALENDAR",
            f"PRODID:-//Vacanza//Open World Holidays Framework v{self.holidays_version}//EN",
            "VERSION:2.0",
            "CALSCALE:GREGORIAN",
            self._fold_line(f"X-WR-CALNAME:{self._escape_text(self.calendar_name)}"),
        ]
        if self.refresh_interval_weeks:
            duration = f"P{self.refresh_interval_weeks}W"
            lines.append(f"REFRESH-INTERVAL;VALUE=DURATION:{duration}")
            lines.append(f"X-PUBLISHED-TTL:{duration}")

        # Merged continuous holiday with the same name and use `DURATION` instead.
        holiday_sequences: dict[str, list[date]] = {}
        for dt in sorted(self.holidays.keys()):
            for name in self.holidays.get_list(dt):
                holiday_sequences.setdefault(name, []).append(dt)

        events: list[tuple[date, str, int]] = []
        for name, dates in holiday_sequences.items():
            start_date = dates[0]
            days = 1
            for next_date in dates[1:]:
                if next_date == _timedelta(start_date, days) and next_date.year == start_date.year:
                    days += 1
                else:
                    events.append((start_date, name, days))
                    start_date = next_date
                    days = 1
            events.append((start_date, name, days))

        for event in sorted(events):
            lines.extend(self._generate_event(*event))

        lines.append("END:VCALENDAR")
        lines.append("")

        output = CONTENT_LINE_DELIMITER.join(lines)
        return output.encode() if return_bytes else output

    def save_ics(self, file_path: str | Path) -> None:
        """Export the calendar data to a `.ics` file.

        While RFC 5545 does not explicitly restrict filenames for `.ics` files, it is still
        advisable to follow general filesystem conventions and avoid problematic characters.

        Args:
            file_path:
                Path to save the `.ics` file, including the filename (with extension).
        """
        # Generate and write out content (always in bytes for .ics)
        content = self.generate(return_bytes=True)
        if not content:
            raise ValueError("Generated content is empty or invalid.")

        Path(file_path).write_bytes(content)  # type: ignore[arg-type]
