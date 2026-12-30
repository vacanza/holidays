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

from holidays.financial.bahrain_bourse import BahrainBourse
from tests.common import CommonFinancialTests


class TestBahrainBourse(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(BahrainBourse)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_weekend_holidays_are_not_trading_days(self):
        self.assertNoHoliday(
            "2026-03-20",
            "2026-03-21",
            "2026-05-01",
            "2026-05-29",
            "2026-06-26",
        )

    def test_custom_weekend_holidays_are_kept(self):
        bhb_holidays = BahrainBourse(years=2026)
        bhb_holidays["2026-07-03"] = "Custom Holiday"
        self.assertIn("2027-12-16", bhb_holidays)
        self.assertIn("2026-07-03", bhb_holidays)

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "رأس السنة الميلادية"),
            ("2026-03-22", "عيد الفطر"),
            ("2026-03-23", "عيد الفطر"),
            ("2026-03-24", "عيد الفطر"),
            ("2026-05-03", "عيد العمال"),
            ("2026-05-26", "عيد الأضحى"),
            ("2026-05-27", "عيد الأضحى"),
            ("2026-05-28", "عيد الأضحى"),
            ("2026-05-31", "عيد الأضحى"),
            ("2026-06-16", "رأس السنة الهجرية"),
            ("2026-06-25", "عاشوراء"),
            ("2026-06-28", "عاشوراء"),
            ("2026-08-25", "المولد النبوي الشريف"),
            ("2026-12-16", "العيد الوطني"),
            ("2026-12-17", "العيد الوطني"),
        )

    def test_2027(self):
        self.assertHolidayName("رأس السنة الميلادية", "2027-01-03")
        self.assertNoHoliday("2027-01-01")
        self.assertHolidayName("يوم العهد والولاء", "2027-06-01")

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2026-01-01", "رأس السنة الميلادية"),
            ("2026-03-22", "عيد الفطر"),
            ("2026-03-23", "عيد الفطر"),
            ("2026-03-24", "عيد الفطر"),
            ("2026-05-03", "عيد العمال"),
            ("2026-05-26", "عيد الأضحى"),
            ("2026-05-27", "عيد الأضحى"),
            ("2026-05-28", "عيد الأضحى"),
            ("2026-05-31", "عيد الأضحى"),
            ("2026-06-16", "رأس السنة الهجرية"),
            ("2026-06-25", "عاشوراء"),
            ("2026-06-28", "عاشوراء"),
            ("2026-08-25", "المولد النبوي الشريف"),
            ("2026-12-16", "العيد الوطني"),
            ("2026-12-17", "العيد الوطني"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2026-01-01", "New Year's Day"),
            ("2026-03-22", "Eid al-Fitr"),
            ("2026-03-23", "Eid al-Fitr"),
            ("2026-03-24", "Eid al-Fitr"),
            ("2026-05-03", "Labor Day"),
            ("2026-05-26", "Eid al-Adha"),
            ("2026-05-27", "Eid al-Adha"),
            ("2026-05-28", "Eid al-Adha"),
            ("2026-05-31", "Eid al-Adha"),
            ("2026-06-16", "Islamic New Year"),
            ("2026-06-25", "Ashura"),
            ("2026-06-28", "Ashura"),
            ("2026-08-25", "Prophet's Birthday"),
            ("2026-12-16", "National Day"),
            ("2026-12-17", "National Day"),
        )

    def test_l10n_ml(self):
        self.assertLocalizedHolidays(
            "ml",
            ("2026-01-01", "പുതുവത്സര ദിനം"),
            ("2026-03-22", "ചെറിയ പെരുന്നാൾ"),
            ("2026-03-23", "ചെറിയ പെരുന്നാൾ"),
            ("2026-03-24", "ചെറിയ പെരുന്നാൾ"),
            ("2026-05-03", "തൊഴിലാളി ദിനം"),
            ("2026-05-26", "ബലിപെരുന്നാൾ"),
            ("2026-05-27", "ബലിപെരുന്നാൾ"),
            ("2026-05-28", "ബലിപെരുന്നാൾ"),
            ("2026-05-31", "ബലിപെരുന്നാൾ"),
            ("2026-06-16", "ഇസ്‌ലാമിക പുതുവർഷം"),
            ("2026-06-25", "ആശൂറാഅ്"),
            ("2026-06-28", "ആശൂറാഅ്"),
            ("2026-08-25", "നബിദിനം"),
            ("2026-12-16", "ദേശീയ ദിനം"),
            ("2026-12-17", "ദേശീയ ദിനം"),
        )
