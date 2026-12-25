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

from holidays.financial.nigerian_exchange import NigerianExchange
from tests.common import CommonFinancialTests


class TestNigerianExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(NigerianExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_weekend_holidays_are_not_trading_days(self):
        self.assertNoHoliday(
            "2022-01-01",
            "2022-05-04",
            "2022-10-01",
            "2022-12-25",
            "2023-01-01",
            "2023-10-01",
        )

        cal = NigerianExchange(years=2024)
        cal["2024-06-01"] = "Custom closure"
        _ = "2025-01-01" in cal
        self.assertIn("2024-06-01", cal)

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "New Year's Day"),
            ("2025-03-31", "Id el Fitr Holiday"),
            ("2025-04-01", "Id el Fitr (observed)"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter Monday"),
            ("2025-05-01", "Workers' Day"),
            ("2025-06-06", "Id el Kabir"),
            ("2025-06-09", "Id el Kabir Holiday (observed)"),
            ("2025-06-12", "Democracy Day"),
            ("2025-07-15", "Day of Mourning for President Muhammadu Buhari"),
            ("2025-09-05", "Id el Maulud"),
            ("2025-10-01", "National Day"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Boxing Day"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "New Year's Day"),
            ("2025-03-31", "Id el Fitr Holiday"),
            ("2025-04-01", "Id el Fitr (observed)"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter Monday"),
            ("2025-05-01", "Workers' Day"),
            ("2025-06-06", "Id el Kabir"),
            ("2025-06-09", "Id el Kabir Holiday (observed)"),
            ("2025-06-12", "Democracy Day"),
            ("2025-07-15", "Day of Mourning for President Muhammadu Buhari"),
            ("2025-09-05", "Id el Maulud"),
            ("2025-10-01", "National Day"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Boxing Day"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "New Year's Day"),
            ("2025-03-31", "Eid al-Fitr Holiday"),
            ("2025-04-01", "Eid al-Fitr (observed)"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter Monday"),
            ("2025-05-01", "Workers' Day"),
            ("2025-06-06", "Eid al-Adha"),
            ("2025-06-09", "Eid al-Adha Holiday (observed)"),
            ("2025-06-12", "Democracy Day"),
            ("2025-07-15", "Day of Mourning for President Muhammadu Buhari"),
            ("2025-09-05", "Prophet's Birthday"),
            ("2025-10-01", "National Day"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Boxing Day"),
        )
