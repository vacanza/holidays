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

from holidays.financial.nasdaq_vilnius import NasdaqVilnius
from tests.common import CommonFinancialTests


class TestNasdaqVilnius(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(NasdaqVilnius)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_market_closures(self):
        self.assertHolidayName("Didysis penktadienis", self.full_range)
        self.assertHolidayName("Šeštinės", self.full_range)
        self.assertHolidayName("Naujųjų metų išvakarės", "2021-12-31", "2026-12-31")
        self.assertNoHoliday("2022-12-31", "2023-12-31")

    def test_2021(self):
        self.assertHolidayDatesInYear(
            2021,
            "2021-01-01",
            "2021-02-16",
            "2021-03-11",
            "2021-04-02",
            "2021-04-05",
            "2021-05-13",
            "2021-06-24",
            "2021-07-06",
            "2021-11-01",
            "2021-11-02",
            "2021-12-24",
            "2021-12-31",
        )

    def test_2022(self):
        self.assertHolidayDatesInYear(
            2022,
            "2022-02-16",
            "2022-03-11",
            "2022-04-15",
            "2022-04-18",
            "2022-05-26",
            "2022-06-24",
            "2022-07-06",
            "2022-08-15",
            "2022-11-01",
            "2022-11-02",
            "2022-12-26",
        )

    def test_2023(self):
        self.assertHolidayDatesInYear(
            2023,
            "2023-02-16",
            "2023-04-07",
            "2023-04-10",
            "2023-05-01",
            "2023-05-18",
            "2023-07-06",
            "2023-08-15",
            "2023-11-01",
            "2023-11-02",
            "2023-12-25",
            "2023-12-26",
        )

    def test_2024(self):
        self.assertHolidayDatesInYear(
            2024,
            "2024-01-01",
            "2024-02-16",
            "2024-03-11",
            "2024-03-29",
            "2024-04-01",
            "2024-05-01",
            "2024-05-09",
            "2024-06-24",
            "2024-08-15",
            "2024-11-01",
            "2024-12-24",
            "2024-12-25",
            "2024-12-26",
            "2024-12-31",
        )

    def test_2025(self):
        self.assertHolidayDatesInYear(
            2025,
            "2025-01-01",
            "2025-03-11",
            "2025-04-18",
            "2025-04-21",
            "2025-05-01",
            "2025-05-29",
            "2025-06-24",
            "2025-08-15",
            "2025-12-24",
            "2025-12-25",
            "2025-12-26",
            "2025-12-31",
        )

    def test_2026(self):
        self.assertHolidayDatesInYear(
            2026,
            "2026-01-01",
            "2026-02-16",
            "2026-03-11",
            "2026-04-03",
            "2026-04-06",
            "2026-05-01",
            "2026-05-14",
            "2026-06-24",
            "2026-07-06",
            "2026-11-02",
            "2026-12-24",
            "2026-12-25",
            "2026-12-31",
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2026-01-01", "Naujųjų metų diena"),
            ("2026-02-16", "Lietuvos valstybės atkūrimo diena"),
            ("2026-03-11", "Lietuvos nepriklausomybės atkūrimo diena"),
            ("2026-04-03", "Didysis penktadienis"),
            ("2026-04-06", "Antroji šv. Velykų diena"),
            ("2026-05-01", "Tarptautinė darbo diena"),
            ("2026-05-14", "Šeštinės"),
            ("2026-06-24", "Rasos ir Joninių diena"),
            (
                "2026-07-06",
                "Valstybės (Lietuvos karaliaus Mindaugo karūnavimo) ir Tautiškos giesmės diena",
            ),
            ("2026-11-02", "Mirusiųjų atminimo (Vėlinių) diena"),
            ("2026-12-24", "Kūčių diena"),
            ("2026-12-25", "Šv. Kalėdų pirma diena"),
            ("2026-12-31", "Naujųjų metų išvakarės"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2026-01-01", "New Year's Day"),
            ("2026-02-16", "Day of Restoration of the State of Lithuania"),
            ("2026-03-11", "Day of Restoration of Independence of Lithuania"),
            ("2026-04-03", "Good Friday"),
            ("2026-04-06", "Easter Monday"),
            ("2026-05-01", "International Workers' Day"),
            ("2026-05-14", "Ascension Day"),
            ("2026-06-24", "Day of Dew and Saint John"),
            ("2026-07-06", "Statehood Day"),
            ("2026-11-02", "All Souls' Day"),
            ("2026-12-24", "Christmas Eve"),
            ("2026-12-25", "Christmas Day"),
            ("2026-12-31", "New Year's Eve"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2026-01-01", "Новий рік"),
            ("2026-02-16", "День відновлення Литовської держави"),
            ("2026-03-11", "День відновлення незалежності Литви"),
            ("2026-04-03", "Страсна пʼятниця"),
            ("2026-04-06", "Великодній понеділок"),
            ("2026-05-01", "Міжнародний день трудящих"),
            ("2026-05-14", "Вознесіння Господнє"),
            ("2026-06-24", "День роси та День Івана Купала"),
            ("2026-07-06", "День державності та День національного гімну"),
            ("2026-11-02", "День памʼяті (День всіх померлих)"),
            ("2026-12-24", "Святий вечір"),
            ("2026-12-25", "Різдво Христове"),
            ("2026-12-31", "Переддень Нового року"),
        )
