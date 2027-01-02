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

from holidays.financial.casablanca_stock_exchange import CasablancaStockExchange
from tests.common import CommonFinancialTests


class TestCasablancaStockExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(CasablancaStockExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_weekend_holidays_are_not_trading_days(self):
        self.assertNoHoliday(
            "2022-01-01",
            "2023-01-01",
            "2026-01-11",
            "2026-03-21",
            "2026-10-31",
        )

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "رأس السنة الميلادية"),
            ("2025-01-14", "رأس السنة الأمازيغية"),
            ("2025-03-31", "عيد الفطر"),
            ("2025-04-01", "عيد الفطر"),
            ("2025-05-01", "عيد العمال"),
            ("2025-06-27", "رأس السنة الهجرية"),
            ("2025-07-30", "عيد العرش"),
            ("2025-08-14", "ذكرى استرجاع إقليم وادي الذهب"),
            ("2025-08-20", "ذكرى ثورة الملك والشعب"),
            ("2025-08-21", "عيد الشباب"),
            ("2025-09-05", "عيد المولد النبوي"),
            ("2025-11-06", "ذكرى المسيرة الخضراء"),
            ("2025-11-18", "عيد الاستقلال"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "رأس السنة الميلادية"),
            ("2026-01-14", "رأس السنة الأمازيغية"),
            ("2026-03-20", "عيد الفطر"),
            ("2026-03-23", "عيد الفطر"),
            ("2026-05-01", "عيد العمال"),
            ("2026-05-27", "عيد الأضحى"),
            ("2026-05-28", "عيد الأضحى"),
            ("2026-05-29", "عيد الأضحى"),
            ("2026-06-17", "رأس السنة الهجرية"),
            ("2026-07-30", "عيد العرش"),
            ("2026-08-14", "ذكرى استرجاع إقليم وادي الذهب"),
            ("2026-08-20", "ذكرى ثورة الملك والشعب"),
            ("2026-08-21", "عيد الشباب"),
            ("2026-08-25", "عيد المولد النبوي"),
            ("2026-08-26", "عيد المولد النبوي"),
            ("2026-11-06", "ذكرى المسيرة الخضراء"),
            ("2026-11-18", "عيد الاستقلال"),
        )
