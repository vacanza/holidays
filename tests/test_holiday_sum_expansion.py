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

from holidays import HolidayBase, financial_holidays


class TestHolidaySumExpansion(TestCase):
    def test_expansion_preserves_removal(self):
        mcx = financial_holidays("XIMC", years=2026, language="en_IN")
        nse = financial_holidays("XNSE", years=2026, language="en_IN")
        combined = mcx + nse
        self.assertEqual(combined.pop("2026-01-26"), "Republic Day")
        self.assertNotIn("2026-01-26", combined)

        combined.get("2027-02-03")

        self.assertIn("2027-01-26", combined)
        self.assertNotIn("2026-01-26", combined)
        self.assertIn("2026-01-26", mcx)
        self.assertIn("2026-01-26", nse)

    def test_custom_date_outside_populated_years(self):
        first = HolidayBase(years=2026, expand=False)
        second = HolidayBase(years=2026, expand=False)
        first["2027-05-04"] = "Office closed"

        combined = first + second

        self.assertEqual(combined.get("2027-05-04"), "Office closed")
        self.assertEqual(combined.years, {2026})
