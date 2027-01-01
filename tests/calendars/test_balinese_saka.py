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

from holidays.calendars.balinese_saka import _BalineseSakaLunar


class TestBalineseSakaLunar(TestCase):
    def setUp(self) -> None:
        super().setUp()
        self.calendar = _BalineseSakaLunar()

    def test_year_bounds(self):
        self.assertIsNone(self.calendar.nyepi_date(1982))
        self.assertIsNone(self.calendar.nyepi_date(2101))
