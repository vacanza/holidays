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

from unittest import TestCase

from holidays.groups import SinhalaCalendarHolidays
from holidays.holiday_base import HolidayBase


class TestSinhalaCalendarHolidays(TestCase):
    def test_add_sinhala_calendar_holiday(self):
        class TestHolidays(HolidayBase, SinhalaCalendarHolidays):
            end_year = 2101

            def __init__(self, *args, **kwargs):
                SinhalaCalendarHolidays.__init__(self)
                super().__init__(*args, **kwargs)

        test_holidays = TestHolidays()

        # No Duruthu Poya in 2029 (it falls on 2028-12-31).
        test_holidays._populate(2029)
        self.assertEqual(test_holidays._add_duruthu_poya("Duruthu Poya"), set())
        self.assertEqual(0, len(test_holidays))

        # Check for out-of-range dates.
        test_holidays._populate(2101)
        test_holidays._add_vesak_poya("Vesak Poya")
        self.assertEqual(0, len(test_holidays))
