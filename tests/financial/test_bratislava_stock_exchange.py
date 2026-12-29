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

from holidays.financial.bratislava_stock_exchange import BratislavaStockExchange
from tests.common import CommonFinancialTests


class TestBratislavaStockExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(BratislavaStockExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_new_years_eve(self):
        name = "Silvester"
        years_absent = {2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertNoHolidayName(name, years_absent)
        self.assertHolidayName(
            name, (f"{year}-12-31" for year in self.full_range if year not in years_absent)
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "Deň vzniku Slovenskej republiky"),
            (
                "2026-01-06",
                "Zjavenie Pána (Traja králi a vianočný sviatok pravoslávnych kresťanov)",
            ),
            ("2026-04-03", "Veľký piatok"),
            ("2026-04-06", "Veľkonočný pondelok"),
            ("2026-05-01", "Sviatok práce"),
            ("2026-12-24", "Štedrý deň"),
            ("2026-12-25", "Prvý sviatok vianočný"),
            ("2026-12-31", "Silvester"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "Deň vzniku Slovenskej republiky"),
            (
                "2025-01-06",
                "Zjavenie Pána (Traja králi a vianočný sviatok pravoslávnych kresťanov)",
            ),
            ("2025-04-18", "Veľký piatok"),
            ("2025-04-21", "Veľkonočný pondelok"),
            ("2025-05-01", "Sviatok práce"),
            ("2025-05-08", "Deň víťazstva nad fašizmom"),
            ("2025-08-29", "Výročie Slovenského národného povstania"),
            ("2025-09-15", "Sedembolestná Panna Mária"),
            ("2025-12-24", "Štedrý deň"),
            ("2025-12-25", "Prvý sviatok vianočný"),
            ("2025-12-26", "Druhý sviatok vianočný"),
            ("2025-12-31", "Silvester"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "Day of the Establishment of the Slovak Republic"),
            ("2025-01-06", "Epiphany (Three Kings' Day and Orthodox Christmas)"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter Monday"),
            ("2025-05-01", "Labor Day"),
            ("2025-05-08", "Day of Victory over Fascism"),
            ("2025-08-29", "Slovak National Uprising Anniversary"),
            ("2025-09-15", "Day of Our Lady of the Seven Sorrows"),
            ("2025-12-24", "Christmas Eve"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Second Day of Christmas"),
            ("2025-12-31", "New Year's Eve"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2025-01-01", "День утворення Словацької Республіки"),
            ("2025-01-06", "Богоявлення (Три царі і православне Різдво Христове)"),
            ("2025-04-18", "Страсна пʼятниця"),
            ("2025-04-21", "Великодній понеділок"),
            ("2025-05-01", "День праці"),
            ("2025-05-08", "День перемоги над фашизмом"),
            ("2025-08-29", "Річниця Словацького національного повстання"),
            ("2025-09-15", "День Божої Матері семи скорбот"),
            ("2025-12-24", "Святий вечір"),
            ("2025-12-25", "Різдво Христове"),
            ("2025-12-26", "Другий день Різдва"),
            ("2025-12-31", "Переддень Нового року"),
        )
