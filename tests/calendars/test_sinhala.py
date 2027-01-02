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

from holidays.calendars.gregorian import JAN, MAY, DEC
from holidays.calendars.sinhala import _SinhalaLunar


class TestSinhalaLunar(TestCase):
    def setUp(self) -> None:
        super().setUp()
        self.calendar = _SinhalaLunar()

    def test_year_bounds(self):
        self.assertIsNone(self.calendar.vesak_poya_date(2002)[0])
        self.assertIsNone(self.calendar.vesak_poya_date(2101)[0])
        self.assertEqual(list(self.calendar.duruthu_poya_date(2102)), [])

    def test_dates_coverage(self):
        """Every Poya except Duruthu should occur in each year up to 2100."""
        poya_funcs = [
            getattr(self.calendar, name)
            for name in dir(self.calendar)
            if name.endswith("_poya_date") and name != "duruthu_poya_date"
        ]
        for poya_func in poya_funcs:
            for year in range(2003, 2101):
                self.assertIsNotNone(poya_func(year)[0], f"{poya_func.__name__} {year}")

    def test_calculated_dates(self):
        for dt in (date(2028, MAY, 8), date(2029, MAY, 27), date(2100, MAY, 23)):
            self.assertEqual(self.calendar.vesak_poya_date(dt.year), (dt, True))

        self.assertEqual(
            sorted(dt for dt, _ in self.calendar.duruthu_poya_date(2029)),
            [date(2028, JAN, 11), date(2028, DEC, 31)],
        )
