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
from unittest import TestCase

from holidays.calendars.balinese_saka import _BalineseSakaLunar
from holidays.calendars.gregorian import MAR, APR


class TestBalineseSakaLunar(TestCase):
    def setUp(self) -> None:
        super().setUp()
        self.calendar = _BalineseSakaLunar()

    def test_nyepi_date(self):
        for year, dt in (
            (1982, None),
            (1983, date(1983, MAR, 15)),
            (2026, date(2026, MAR, 19)),
            (2050, date(2050, MAR, 24)),
            (2051, date(2051, MAR, 13)),
            (2052, date(2052, MAR, 31)),
            (2071, date(2071, APR, 1)),
            (2090, date(2090, APR, 1)),
            (2100, date(2100, MAR, 12)),
            (2101, None),
        ):
            self.assertEqual(dt, self.calendar.nyepi_date(year))

    def test_nyepi_dates_coverage(self):
        for year in range(1983, 2101):
            dt = self.calendar.nyepi_date(year)
            self.assertIsNotNone(dt, f"No Nyepi date in {year}")
            self.assertTrue(date(year, MAR, 1) <= dt <= date(year, APR, 15), dt)
