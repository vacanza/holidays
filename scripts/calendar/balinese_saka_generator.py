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
NGUNALATRI_CYCLE = 63
# Positions (Saka year modulo 19) of the years with an intercalary month.
INTERCALARY_YEARS = {0, 3, 6, 8, 11, 14, 16}

# Nyepi 2026 is MAR 19 in `holidays/calendars/balinese_saka.py` and starts Saka year 1948,
# so Tilem Kasanga of Saka year 1947 is the day before.
REFERENCE_SAKA_YEAR = 1947
REFERENCE_TILEM = date(2026, 3, 18)
# A day to which two lunar days are allocated (ngunalatri). It is 151 * 63 days
# after the 2000-01-18 pivot used by balinese-date-js-lib.
REFERENCE_NGUNALATRI = date(2026, 2, 3)

START_YEAR = 2005
END_YEAR = 2100


def lunar_days_elapsed(dt: date) -> int:
    """Return the number of lunar days completed from the reference Tilem to the end of `dt`."""
    return (
        (dt - REFERENCE_TILEM).days
        + (dt - REFERENCE_NGUNALATRI).days // NGUNALATRI_CYCLE
        - (REFERENCE_TILEM - REFERENCE_NGUNALATRI).days // NGUNALATRI_CYCLE
    )


def months_in_saka_year(saka_year: int) -> int:
    return 13 if saka_year % 19 in INTERCALARY_YEARS else 12


def tilem_kasanga_date(saka_year: int) -> date:
    """Return the date of Tilem Kasanga, the last day of the 9th month of the Saka year."""
    if saka_year >= REFERENCE_SAKA_YEAR:
        months = sum(
            months_in_saka_year(year) for year in range(REFERENCE_SAKA_YEAR + 1, saka_year + 1)
        )
    else:
        months = -sum(
            months_in_saka_year(year) for year in range(saka_year + 1, REFERENCE_SAKA_YEAR + 1)
        )

    lunar_days = months * LUNAR_DAYS_IN_MONTH
    # Start just before the earliest possible date and move to the day that completes the month.
    dt = REFERENCE_TILEM + timedelta(
        days=lunar_days * NGUNALATRI_CYCLE // (NGUNALATRI_CYCLE + 1) - 1
    )
    while lunar_days_elapsed(dt) < lunar_days:
        dt += timedelta(days=1)
    return dt


def generate_data() -> None:
    dates: dict[int, date] = {}
    for year in range(START_YEAR, END_YEAR + 1):
        # Nyepi in Gregorian year `year` follows Tilem Kasanga of Saka year `year - 79`.
        dates[year] = tilem_kasanga_date(year - 79) + timedelta(days=1)

    cal_gen = CalendarGenerator("balinese_saka", "_BalineseSakaLunar")
    cal_gen.generate({"NYEPI": dates})


if __name__ == "__main__":
    generate_data()
