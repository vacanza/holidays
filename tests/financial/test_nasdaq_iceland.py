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

from holidays.financial.nasdaq_iceland import NasdaqIceland
from tests.common import CommonFinancialTests


class TestNasdaqIceland(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(NasdaqIceland)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_christmas_eve(self):
        name = "Aðfangadagur"
        years_absent = {2028, 2033, 2034, 2039, 2044, 2045}
        self.assertNoHolidayName(name, years_absent)
        self.assertHolidayName(
            name, (f"{year}-12-24" for year in self.full_range if year not in years_absent)
        )

    def test_new_years_eve(self):
        name = "Gamlársdagur"
        years_absent = {2028, 2033, 2034, 2039, 2044, 2045}
        self.assertNoHolidayName(name, years_absent)
        self.assertHolidayName(
            name, (f"{year}-12-31" for year in self.full_range if year not in years_absent)
        )

    def test_2024(self):
        self.assertHolidaysInYear(
            2024,
            ("2024-01-01", "Nýársdagur"),
            ("2024-03-28", "Skírdagur"),
            ("2024-03-29", "Föstudagurinn langi"),
            ("2024-04-01", "Annar í páskum"),
            ("2024-04-25", "Sumardagurinn fyrsti"),
            ("2024-05-01", "Verkalýðsdagurinn"),
            ("2024-05-09", "Uppstigningardagur"),
            ("2024-05-20", "Annar í hvítasunnu"),
            ("2024-06-17", "Þjóðhátíðardagurinn"),
            ("2024-08-05", "Frídagur verslunarmanna"),
            ("2024-12-24", "Aðfangadagur"),
            ("2024-12-25", "Jóladagur"),
            ("2024-12-26", "Annar í jólum"),
            ("2024-12-31", "Gamlársdagur"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "Nýársdagur"),
            ("2026-04-02", "Skírdagur"),
            ("2026-04-03", "Föstudagurinn langi"),
            ("2026-04-06", "Annar í páskum"),
            ("2026-04-23", "Sumardagurinn fyrsti"),
            ("2026-05-01", "Verkalýðsdagurinn"),
            ("2026-05-14", "Uppstigningardagur"),
            ("2026-05-25", "Annar í hvítasunnu"),
            ("2026-06-17", "Þjóðhátíðardagurinn"),
            ("2026-08-03", "Frídagur verslunarmanna"),
            ("2026-12-24", "Aðfangadagur"),
            ("2026-12-25", "Jóladagur"),
            ("2026-12-31", "Gamlársdagur"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "Nýársdagur"),
            ("2025-04-17", "Skírdagur"),
            ("2025-04-18", "Föstudagurinn langi"),
            ("2025-04-21", "Annar í páskum"),
            ("2025-04-24", "Sumardagurinn fyrsti"),
            ("2025-05-01", "Verkalýðsdagurinn"),
            ("2025-05-29", "Uppstigningardagur"),
            ("2025-06-09", "Annar í hvítasunnu"),
            ("2025-06-17", "Þjóðhátíðardagurinn"),
            ("2025-08-04", "Frídagur verslunarmanna"),
            ("2025-12-24", "Aðfangadagur"),
            ("2025-12-25", "Jóladagur"),
            ("2025-12-26", "Annar í jólum"),
            ("2025-12-31", "Gamlársdagur"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "New Year's Day"),
            ("2025-04-17", "Maundy Thursday"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter Monday"),
            ("2025-04-24", "First Day of Summer"),
            ("2025-05-01", "Labor Day"),
            ("2025-05-29", "Ascension Day"),
            ("2025-06-09", "Pentecost Monday"),
            ("2025-06-17", "National Day"),
            ("2025-08-04", "Commerce Day"),
            ("2025-12-24", "Christmas Eve"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Second Day of Christmas"),
            ("2025-12-31", "New Year's Eve"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2025-01-01", "Новий рік"),
            ("2025-04-17", "Великий четвер"),
            ("2025-04-18", "Страсна пʼятниця"),
            ("2025-04-21", "Великодній понеділок"),
            ("2025-04-24", "Перший день літа"),
            ("2025-05-01", "День праці"),
            ("2025-05-29", "Вознесіння Господнє"),
            ("2025-06-09", "Другий день Пʼятидесятниці"),
            ("2025-06-17", "Національне свято"),
            ("2025-08-04", "День торгівлі"),
            ("2025-12-24", "Святий вечір"),
            ("2025-12-25", "Різдво Христове"),
            ("2025-12-26", "Другий день Різдва"),
            ("2025-12-31", "Переддень Нового року"),
        )
