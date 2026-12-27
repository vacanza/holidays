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

from holidays.financial.ghana_stock_exchange import GhanaStockExchange
from tests.common import CommonFinancialTests


class TestGhanaStockExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(GhanaStockExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_weekend_holidays_are_not_trading_days(self):
        self.assertNoHoliday(
            "2025-03-30",
            "2025-09-21",
            "2026-03-21",
            "2026-12-26",
        )

    def test_preserves_caller_weekend_entries(self):
        cal = GhanaStockExchange(years=2025)
        cal["2025-05-03"] = "Custom closure"
        _ = "2026-01-01" in cal
        self.assertIn("2025-05-03", cal)

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "New Year's Day"),
            ("2025-01-07", "Constitution Day"),
            ("2025-03-06", "Independence Day"),
            ("2025-03-31", "Public Holiday"),
            ("2025-04-01", "Public Holiday"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter Monday"),
            ("2025-05-01", "Workers' Day"),
            ("2025-06-06", "Eid-ul-Adha"),
            ("2025-07-01", "Republic Day"),
            ("2025-07-04", "Public Holiday"),
            ("2025-09-22", "Public Holiday"),
            ("2025-12-05", "Farmers' Day"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Boxing Day"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "New Year's Day"),
            ("2026-01-07", "Constitution Day"),
            ("2026-01-09", "Public Holiday"),
            ("2026-03-06", "Independence Day"),
            ("2026-03-20", "Eid-ul-Fitr"),
            ("2026-04-03", "Good Friday"),
            ("2026-04-06", "Easter Monday"),
            ("2026-05-01", "Labour Day"),
            ("2026-05-27", "Eid-ul-Adha"),
            ("2026-07-01", "Republic Day"),
            ("2026-07-03", "Public Holiday"),
            ("2026-09-21", "Founder's Day"),
            ("2026-12-04", "Farmers' Day"),
            ("2026-12-25", "Christmas Day"),
            ("2026-12-28", "Public Holiday"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2026-01-01", "New Year's Day"),
            ("2026-01-07", "Constitution Day"),
            ("2026-01-09", "Public Holiday"),
            ("2026-03-06", "Independence Day"),
            ("2026-03-20", "Eid-ul-Fitr"),
            ("2026-04-03", "Good Friday"),
            ("2026-04-06", "Easter Monday"),
            ("2026-05-01", "Labour Day"),
            ("2026-05-27", "Eid-ul-Adha"),
            ("2026-07-01", "Republic Day"),
            ("2026-07-03", "Public Holiday"),
            ("2026-09-21", "Founder's Day"),
            ("2026-12-04", "Farmers' Day"),
            ("2026-12-25", "Christmas Day"),
            ("2026-12-28", "Public Holiday"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2026-01-01", "New Year's Day"),
            ("2026-01-07", "Constitution Day"),
            ("2026-01-09", "Public Holiday"),
            ("2026-03-06", "Independence Day"),
            ("2026-03-20", "Eid al-Fitr"),
            ("2026-04-03", "Good Friday"),
            ("2026-04-06", "Easter Monday"),
            ("2026-05-01", "Labor Day"),
            ("2026-05-27", "Eid al-Adha"),
            ("2026-07-01", "Republic Day"),
            ("2026-07-03", "Public Holiday"),
            ("2026-09-21", "Founder's Day"),
            ("2026-12-04", "Farmers' Day"),
            ("2026-12-25", "Christmas Day"),
            ("2026-12-28", "Public Holiday"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2026-01-01", "نئے سال کا دن"),
            ("2026-01-07", "یوم دستور"),
            ("2026-01-09", "سرکاری تعطیل"),
            ("2026-03-06", "یوم آزادی"),
            ("2026-03-20", "عید الفطر"),
            ("2026-04-03", "گڈ فرائیڈے"),
            ("2026-04-06", "ایسٹر پیر"),
            ("2026-05-01", "یوم مزدور"),
            ("2026-05-27", "عید الاضحی"),
            ("2026-07-01", "یوم جمہوریہ"),
            ("2026-07-03", "سرکاری تعطیل"),
            ("2026-09-21", "یوم بانی"),
            ("2026-12-04", "یوم کسان"),
            ("2026-12-25", "کرسمس کا دن"),
            ("2026-12-28", "سرکاری تعطیل"),
        )
