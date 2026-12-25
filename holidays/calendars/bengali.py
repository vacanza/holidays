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

from datetime import date

__all__ = ("_BengaliBanglaAcademy",)


class _BengaliBanglaAcademy:
    """Revised 2019 Bangla Academy solar calendar (Bangladesh).

    - Months 1 to 6 (Boishakh-Ashshin): 31 days each
    - Months 7 to 10 (Kartik-Magh): 30 days each
    - Month 11 (Falgun): 30 days in a Gregorian leap year, else 29 days
    - Month 12 (Chaitra): 30 days
    """

    DIGITS: dict[str, str] = {
        "0": "০",
        "1": "১",
        "2": "২",
        "3": "৩",
        "4": "৪",
        "5": "৫",
        "6": "৬",
        "7": "৭",
        "8": "৮",
        "9": "৯",
    }

    MONTHS: dict[int, str] = {
        1: "বৈশাখ",
        2: "জ্যৈষ্ঠ",
        3: "আষাঢ়",
        4: "শ্রাবণ",
        5: "ভাদ্র",
        6: "আশ্বিন",
        7: "কার্তিক",
        8: "অগ্রহায়ণ",
        9: "পৌষ",
        10: "মাঘ",
        11: "ফাল্গুন",
        12: "চৈত্র",
    }

    WEEKDAYS: dict[int, str] = {
        0: "সোমবার",
        1: "মঙ্গলবার",
        2: "বুধবার",
        3: "বৃহস্পতিবার",
        4: "শুক্রবার",
        5: "শনিবার",
        6: "রবিবার",
    }

    @staticmethod
    def is_gregorian_leap_year(year: int) -> bool:
        """Return True if ``year`` is a Gregorian leap year."""
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    @classmethod
    def month_lengths(cls, bengali_year: int) -> tuple[int, ...]:
        """Return the 12 month lengths for ``bengali_year``.

        Under the 2019 revision, the leap day in Falgun tracks the Gregorian
        leap cycle of the following Gregorian year (``gregorian_year = bengali_year + 594``).
        """
        next_gregorian_year = bengali_year + 594
        falgun_days = 30 if cls.is_gregorian_leap_year(next_gregorian_year) else 29
        return (31, 31, 31, 31, 31, 31, 30, 30, 30, 30, falgun_days, 30)

    @staticmethod
    def boishakh_first(gregorian_year: int) -> date:
        """Return 1 Boishakh (April 14) for the given Gregorian year."""
        return date(gregorian_year, 4, 14)

    @classmethod
    def from_gregorian(cls, dt: date) -> tuple[int, int, int]:
        """Convert a Gregorian ``date`` to a ``(year, month, day)`` Bangabda tuple."""
        anchor = cls.boishakh_first(dt.year)
        if dt < anchor:
            bengali_year = dt.year - 594
            start = cls.boishakh_first(dt.year - 1)
        else:
            bengali_year = dt.year - 593
            start = anchor

        offset = (dt - start).days
        for month, length in enumerate(cls.month_lengths(bengali_year), start=1):
            if offset < length:
                return (bengali_year, month, offset + 1)
            offset -= length

        raise ValueError(f"Date offset exceeded Bangla year length for {dt!r}")

    @classmethod
    def to_gregorian(cls, bengali_year: int, month: int, day: int) -> date:
        """Convert a Bangabda ``(year, month, day)`` tuple to a Gregorian ``date``."""
        if not 1 <= month <= 12:
            raise ValueError(f"Invalid Bangla month: {month}")

        lengths = cls.month_lengths(bengali_year)
        max_day = lengths[month - 1]
        if not 1 <= day <= max_day:
            raise ValueError(f"Invalid day {day} for Bangla month {month} in year {bengali_year}")

        start = cls.boishakh_first(bengali_year + 593)
        offset = sum(lengths[: month - 1]) + (day - 1)
        return date.fromordinal(start.toordinal() + offset)

    @classmethod
    def weekday_name(cls, dt: date) -> str:
        """Return the Bangla weekday name for a Gregorian ``date``."""
        return cls.WEEKDAYS[dt.weekday()]

    @classmethod
    def to_digits(cls, value: int | str) -> str:
        """Convert ASCII digits 0-9 in ``value`` to Bengali digits."""
        return "".join(cls.DIGITS.get(ch, ch) for ch in str(value))
