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

from holidays.financial.nairobi_securities_exchange import NairobiSecuritiesExchange
from tests.common import CommonFinancialTests


class TestNairobiSecuritiesExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(NairobiSecuritiesExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_weekend_holidays_are_not_trading_days(self):
        self.assertNoHoliday(
            "2022-01-01",
            "2023-01-01",
            "2025-06-01",
            "2025-06-07",
            "2026-10-10",
            "2026-12-12",
            "2026-12-26",
        )

        cal = NairobiSecuritiesExchange(years=2024)
        cal["2024-06-01"] = "Custom closure"
        _ = "2025-01-01" in cal
        self.assertIn("2024-06-01", cal)

        cal_pre = NairobiSecuritiesExchange(expand=False)
        cal_pre["2025-06-01"] = "Custom weekend closure"
        cal_pre.expand = True
        _ = "2025-01-01" in cal_pre
        self.assertIn("2025-06-01", cal_pre)

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "New Year's Day"),
            ("2025-03-31", "Idd-ul-Fitr"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter Monday"),
            ("2025-05-01", "Labour Day"),
            ("2025-06-02", "Madaraka Day (observed)"),
            ("2025-06-06", "Idd-ul-Azha"),
            ("2025-10-10", "Mazingira Day"),
            ("2025-10-17", "State Funeral for Former Prime Minister Raila Odinga"),
            ("2025-10-20", "Mashujaa Day"),
            ("2025-12-12", "Jamhuri Day"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Boxing Day"),
        )

    def test_2026_idd_ul_azha(self):
        self.assertHolidayName("Idd-ul-Azha", "2026-05-27")

    def test_l10n_sw(self):
        self.assertLocalizedHolidays(
            "sw",
            ("2025-01-01", "Siku ya Mwaka Mpya"),
            ("2025-03-31", "Sikukuu ya Idd-ul-Fitr"),
            ("2025-04-18", "Ijumaa Kuu"),
            ("2025-04-21", "Jumatatu ya Pasaka"),
            ("2025-05-01", "Siku ya Kazi"),
            ("2025-06-02", "Siku ya Madaraka (imezingatiwa)"),
            ("2025-06-06", "Sikukuu ya Idd-ul-Azha"),
            ("2025-10-10", "Siku ya Mazingira"),
            ("2025-10-17", "Mazishi ya Kiserikali ya Aliyekuwa Waziri Mkuu Raila Odinga"),
            ("2025-10-20", "Siku ya Mashujaa"),
            ("2025-12-12", "Siku ya Jamhuri"),
            ("2025-12-25", "Siku ya Krismasi"),
            ("2025-12-26", "Siku ya Ndondi"),
        )
