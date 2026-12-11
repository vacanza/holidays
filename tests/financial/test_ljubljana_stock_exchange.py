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

from holidays.financial.ljubljana_stock_exchange import LjubljanaStockExchange
from tests.common import CommonFinancialTests


class TestLjubljanaStockExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(LjubljanaStockExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_special_holidays(self):
        self.assertHoliday("2023-08-14")

    def test_good_friday(self):
        name = "veliki petek"
        self.assertHolidayName(
            name,
            "2020-04-10",
            "2021-04-02",
            "2022-04-15",
            "2023-04-07",
            "2024-03-29",
            "2025-04-18",
        )
        self.assertHolidayName(name, self.full_range)

    def test_christmas_eve(self):
        name = "predbožični večer"
        years_absent = {2022, 2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertNoHolidayName(name, years_absent)
        self.assertHolidayName(
            name, (f"{year}-12-24" for year in self.full_range if year not in years_absent)
        )

    def test_new_years_eve(self):
        name = "silvestrovo"
        years_absent = {2022, 2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertNoHolidayName(name, years_absent)
        self.assertHolidayName(
            name, (f"{year}-12-31" for year in self.full_range if year not in years_absent)
        )
    def test_2023(self):
        self.assertHolidaysInYear(
            2023,
            ("2023-01-02", "novo leto"),
            ("2023-02-08", "Prešernov dan, slovenski kulturni praznik"),
            ("2023-04-07", "veliki petek"),
            ("2023-04-10", "velikonočni ponedeljek"),
            ("2023-04-27", "dan upora proti okupatorju"),
            ("2023-05-01", "praznik dela"),
            ("2023-05-02", "praznik dela"),
            ("2023-08-14", "dan solidarnosti"),
            ("2023-08-15", "Marijino vnebovzetje"),
            ("2023-10-31", "dan reformacije"),
            ("2023-11-01", "dan spomina na mrtve"),
            ("2023-12-25", "božič"),
            ("2023-12-26", "dan samostojnosti in enotnosti"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "novo leto"),
            ("2026-01-02", "novo leto"),
            ("2026-04-03", "veliki petek"),
            ("2026-04-06", "velikonočni ponedeljek"),
            ("2026-04-27", "dan upora proti okupatorju"),
            ("2026-05-01", "praznik dela"),
            ("2026-06-25", "dan državnosti"),
            ("2026-12-24", "predbožični večer"),
            ("2026-12-25", "božič"),
            ("2026-12-31", "silvestrovo"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2024-01-01", "novo leto"),
            ("2024-01-02", "novo leto"),
            ("2024-02-08", "Prešernov dan, slovenski kulturni praznik"),
            ("2024-03-29", "veliki petek"),
            ("2024-04-01", "velikonočni ponedeljek"),
            ("2024-05-01", "praznik dela"),
            ("2024-05-02", "praznik dela"),
            ("2024-06-25", "dan državnosti"),
            ("2024-08-15", "Marijino vnebovzetje"),
            ("2024-10-31", "dan reformacije"),
            ("2024-11-01", "dan spomina na mrtve"),
            ("2024-12-24", "predbožični večer"),
            ("2024-12-25", "božič"),
            ("2024-12-26", "dan samostojnosti in enotnosti"),
            ("2024-12-31", "silvestrovo"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2024-01-01", "New Year's Day"),
            ("2024-01-02", "New Year's Day"),
            ("2024-02-08", "Prešeren's Day, the Slovenian Cultural Holiday"),
            ("2024-03-29", "Good Friday"),
            ("2024-04-01", "Easter Monday"),
            ("2024-05-01", "Labor Day"),
            ("2024-05-02", "Labor Day"),
            ("2024-06-25", "Statehood Day"),
            ("2024-08-15", "Assumption Day"),
            ("2024-10-31", "Reformation Day"),
            ("2024-11-01", "Day of Remembrance for the Dead"),
            ("2024-12-24", "Christmas Eve"),
            ("2024-12-25", "Christmas Day"),
            ("2024-12-26", "Independence and Unity Day"),
            ("2024-12-31", "New Year's Eve"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2024-01-01", "Новий рік"),
            ("2024-01-02", "Новий рік"),
            ("2024-02-08", "День Прешерена, свято словенської культури"),
            ("2024-03-29", "Страсна пʼятниця"),
            ("2024-04-01", "Великодній понеділок"),
            ("2024-05-01", "День праці"),
            ("2024-05-02", "День праці"),
            ("2024-06-25", "День державності"),
            ("2024-08-15", "Внебовзяття Пресвятої Діви Марії"),
            ("2024-10-31", "День Реформації"),
            ("2024-11-01", "День памʼяті померлих"),
            ("2024-12-24", "Святий вечір"),
            ("2024-12-25", "Різдво Христове"),
            ("2024-12-26", "День незалежності та єднання"),
            ("2024-12-31", "Переддень Нового року"),
        )
