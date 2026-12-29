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

from holidays.financial.nasdaq_tallinn import NasdaqTallinn
from tests.common import CommonFinancialTests


class TestNasdaqTallinn(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(NasdaqTallinn)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_easter_monday(self):
        name = "ülestõusmispühade 2. püha"
        self.assertHolidayName(
            name,
            "2021-04-05",
            "2022-04-18",
            "2023-04-10",
            "2024-04-01",
            "2025-04-21",
            "2026-04-06",
        )
        self.assertHolidayName(name, self.full_range)

    def test_ascension_day(self):
        name = "taevaminemispüha"
        self.assertHolidayName(
            name,
            "2021-05-13",
            "2022-05-26",
            "2023-05-18",
            "2024-05-09",
            "2025-05-29",
            "2026-05-14",
        )
        self.assertHolidayName(name, self.full_range)

    def test_new_years_eve(self):
        name = "vana-aastaõhtu"
        years_absent = {2011, 2016, 2017, 2022, 2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertNoHolidayName(name, years_absent)
        self.assertHolidayName(
            name, (f"{year}-12-31" for year in self.full_range if year not in years_absent)
        )

    def test_2024(self):
        self.assertHolidaysInYear(
            2024,
            ("2024-01-01", "uusaasta"),
            ("2024-03-29", "suur reede"),
            ("2024-04-01", "ülestõusmispühade 2. püha"),
            ("2024-05-01", "kevadpüha"),
            ("2024-05-09", "taevaminemispüha"),
            ("2024-06-24", "jaanipäev"),
            ("2024-08-20", "taasiseseisvumispäev"),
            ("2024-12-24", "jõululaupäev"),
            ("2024-12-25", "esimene jõulupüha"),
            ("2024-12-26", "teine jõulupüha"),
            ("2024-12-31", "vana-aastaõhtu"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "uusaasta"),
            ("2026-02-24", "iseseisvuspäev"),
            ("2026-04-03", "suur reede"),
            ("2026-04-06", "ülestõusmispühade 2. püha"),
            ("2026-05-01", "kevadpüha"),
            ("2026-05-14", "taevaminemispüha"),
            ("2026-06-23", "võidupüha"),
            ("2026-06-24", "jaanipäev"),
            ("2026-08-20", "taasiseseisvumispäev"),
            ("2026-12-24", "jõululaupäev"),
            ("2026-12-25", "esimene jõulupüha"),
            ("2026-12-31", "vana-aastaõhtu"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "uusaasta"),
            ("2025-02-24", "iseseisvuspäev"),
            ("2025-04-18", "suur reede"),
            ("2025-04-21", "ülestõusmispühade 2. püha"),
            ("2025-05-01", "kevadpüha"),
            ("2025-05-29", "taevaminemispüha"),
            ("2025-06-23", "võidupüha"),
            ("2025-06-24", "jaanipäev"),
            ("2025-08-20", "taasiseseisvumispäev"),
            ("2025-12-24", "jõululaupäev"),
            ("2025-12-25", "esimene jõulupüha"),
            ("2025-12-26", "teine jõulupüha"),
            ("2025-12-31", "vana-aastaõhtu"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "New Year's Day"),
            ("2025-02-24", "Independence Day"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter Monday"),
            ("2025-05-01", "May Day"),
            ("2025-05-29", "Ascension Day"),
            ("2025-06-23", "Victory Day"),
            ("2025-06-24", "Midsummer Day"),
            ("2025-08-20", "Independence Restoration Day"),
            ("2025-12-24", "Christmas Eve"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Second Day of Christmas"),
            ("2025-12-31", "New Year's Eve"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2025-01-01", "Новий рік"),
            ("2025-02-24", "День незалежності"),
            ("2025-04-18", "Страсна пʼятниця"),
            ("2025-04-21", "Великодній понеділок"),
            ("2025-05-01", "День весни"),
            ("2025-05-29", "Вознесіння Господнє"),
            ("2025-06-23", "День Перемоги"),
            ("2025-06-24", "День літнього сонцестояння"),
            ("2025-08-20", "День відновлення незалежності"),
            ("2025-12-24", "Святий вечір"),
            ("2025-12-25", "Різдво Христове"),
            ("2025-12-26", "Другий день Різдва"),
            ("2025-12-31", "Переддень Нового року"),
        )
