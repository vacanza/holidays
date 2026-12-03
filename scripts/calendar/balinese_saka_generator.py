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

The reference points and the intercalation cycle reproduce the referenced Nyepi
dates in `holidays/calendars/balinese_saka.py` for every year from 2005 to 2050.
Later dates assume that the current reckoning stays unchanged.

References:
    * <https://en.wikipedia.org/wiki/Balinese_saka_calendar>
    * [balinese-date-js-lib](https://github.com/peradnya/balinese-date-js-lib)
      (cites I.B.S. Ardhana, "Pokok-Pokok Wariga", 2005)
    * [PHDI: Tawur Kesanga on Tilem Kesanga, Nyepi the next day](https://wartabalionline.com/2026/01/12/giliran-phdi-pusat-tegaskan-pakem-nyepi-tawur-saat-tilem-kesanga-nyepi-esok-hari/)

Run with:

    python -m scripts.calendar.balinese_saka_generator

Alternatively, run with uv:

    uv run -m scripts.calendar.balinese_saka_generator

This generates the file `holidays/calendars/balinese_saka_dates.py`,
whose data for the years after the existing table can then be copied
to `holidays/calendars/balinese_saka.py`.
"""

from datetime import date, timedelta

from .generator import CalendarGenerator

LUNAR_DAYS_IN_MONTH = 30
# Every 63 solar days hold 64 lunar days.
NGUNALATRI_CYCLE = 63

# Nyepi 2005 (MAR, 11) starts Saka year 1927, so Tilem Kasanga of Saka year 1926 is the day before.
REFERENCE_SAKA_YEAR = 1926
REFERENCE_TILEM = date(2005, 3, 10)
# A day to which two lunar days are allocated (ngunalatri), the pivot of balinese-date-js-lib.
REFERENCE_NGUNALATRI = date(2000, 1, 18)

START_YEAR = 2005
END_YEAR = 2100


def months_before(saka_year: int) -> int:
    """Return the number of lunar months before the given Saka year.

    A 19-year cycle has 235 months: 12 in each year plus 7 intercalary months, in the years
    whose remainder modulo 19 is 0, 3, 6, 8, 11, 14 or 16.
    """
    return 12 * saka_year + (7 * saka_year + 14) // 19


def tilem_kasanga_date(saka_year: int) -> date:
    """Return the date of Tilem Kasanga, the last day of the 9th month of the Saka year."""
    lunar_days = (
        months_before(saka_year + 1) - months_before(REFERENCE_SAKA_YEAR + 1)
    ) * LUNAR_DAYS_IN_MONTH
    # Count from the last ngunalatri day before the reference and take the first solar day
    # that completes the required number of lunar days.
    offset = (REFERENCE_TILEM - REFERENCE_NGUNALATRI).days % NGUNALATRI_CYCLE
    solar_days = -(-(lunar_days + offset) * NGUNALATRI_CYCLE // (NGUNALATRI_CYCLE + 1)) - offset
    return REFERENCE_TILEM + timedelta(days=solar_days)


def generate_data() -> None:
    dates: dict[int, date] = {}
    for year in range(START_YEAR, END_YEAR + 1):
        # Nyepi in Gregorian year `year` follows Tilem Kasanga of Saka year `year - 79`.
        dates[year] = tilem_kasanga_date(year - 79) + timedelta(days=1)

    cal_gen = CalendarGenerator("balinese_saka", "_BalineseSakaLunar")
    cal_gen.generate({"NYEPI": dates})


if __name__ == "__main__":
    generate_data()
