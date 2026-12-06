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

"""Generate Gregorian dates of Nyepi based on the Balinese Saka lunisolar calendar.

The Balinese Saka calendar is arithmetic. A lunar month has 30 lunar days and ends
on Tilem (dark moon). Every lunar day takes one solar day, except that once every
63 days (9 weeks) two lunar days are allocated to one solar day (ngunalatri).
A year has 12 lunar months, or 13 in years with an intercalary month (nampih sasih),
which follow a 19-year cycle. Nyepi is the day after Tilem Kasanga (the end of the
9th month) and starts the new Saka year.

References:
    * <https://en.wikipedia.org/wiki/Balinese_saka_calendar>
    * [balinese-date-js-lib](https://github.com/peradnya/balinese-date-js-lib)
      (cites I.B.S. Ardhana, "Pokok-Pokok Wariga", 2005)

Run with:

    python -m scripts.calendar.balinese_saka_generator

Alternatively, run with uv:

    uv run -m scripts.calendar.balinese_saka_generator

This generates the file `holidays/calendars/balinese_saka_dates.py`,
whose data can then be used in `holidays/calendars/balinese_saka.py`.
"""

from datetime import date, timedelta

from .generator import CalendarGenerator

# Every 63 solar days hold 64 lunar days.
NGUNALATRI_CYCLE = 63
# Nyepi 2005 (MAR, 11) starts Saka year 1927, so Tilem Kasanga of Saka year 1926 is the day before.
REFERENCE_SAKA_YEAR = 1926
REFERENCE_TILEM = date(2005, 3, 10)
# A day to which two lunar days are allocated (ngunalatri).
REFERENCE_NGUNALATRI = date(2000, 1, 18)

START_YEAR = 2005
END_YEAR = 2100


def generate_data() -> None:
    reference_months = (235 * REFERENCE_SAKA_YEAR + 2) // 19
    reference_days = (REFERENCE_TILEM - REFERENCE_NGUNALATRI).days
    reference_lunar_days = reference_days + reference_days // NGUNALATRI_CYCLE

    dates: dict[int, date] = {}
    for year in range(START_YEAR, END_YEAR + 1):
        # Nyepi in Gregorian year `year` follows Tilem Kasanga of Saka year `year - 79`.
        months = (235 * (year - 79) + 2) // 19 - reference_months
        # Lunar days from the reference ngunalatri to the end of that Tilem Kasanga.
        lunar_days = reference_lunar_days + months * 30
        # Every 64 lunar days include one ngunalatri, which takes no separate solar day.
        days = lunar_days - lunar_days // (NGUNALATRI_CYCLE + 1)
        dates[year] = REFERENCE_NGUNALATRI + timedelta(days=days + 1)

    cal_gen = CalendarGenerator("balinese_saka", "_BalineseSakaLunar")
    cal_gen.generate({"NYEPI": dates})


if __name__ == "__main__":
    generate_data()
