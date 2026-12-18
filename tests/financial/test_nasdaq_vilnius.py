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

    def test_good_friday(self):
        name = "Didysis penktadienis"
        self.assertHolidayName(
            name,
            "2021-04-02",
            "2022-04-15",
            "2023-04-07",
            "2024-03-29",
            "2025-04-18",
            "2026-04-03",
        )
        self.assertHolidayName(name, self.full_range)

    def test_ascension_day(self):
        name = "Šeštinės (Viešpaties žengimo į dangų šventė)"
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
        name = "Naujųjų metų išvakarės"
        years_absent = {2022, 2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertNoHolidayName(name, years_absent)
        self.assertHolidayName(
            name, (f"{year}-12-31" for year in self.full_range if year not in years_absent)
        )

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "Naujųjų metų diena"),
            ("2025-03-11", "Lietuvos nepriklausomybės atkūrimo diena"),
            ("2025-04-18", "Didysis penktadienis"),
            ("2025-04-21", "Antroji šv. Velykų diena"),
            ("2025-05-01", "Tarptautinė darbo diena"),
            ("2025-05-29", "Šeštinės (Viešpaties žengimo į dangų šventė)"),
            ("2025-06-24", "Rasos ir Joninių diena"),
            ("2025-08-15", "Žolinė (Švč. Mergelės Marijos ėmimo į dangų diena)"),
            ("2025-12-24", "Kūčių diena"),
            ("2025-12-25", "Šv. Kalėdų pirma diena"),
            ("2025-12-26", "Šv. Kalėdų antra diena"),
            ("2025-12-31", "Naujųjų metų išvakarės"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "Naujųjų metų diena"),
            ("2026-02-16", "Lietuvos valstybės atkūrimo diena"),
            ("2026-03-11", "Lietuvos nepriklausomybės atkūrimo diena"),
            ("2026-04-03", "Didysis penktadienis"),
            ("2026-04-06", "Antroji šv. Velykų diena"),
            ("2026-05-01", "Tarptautinė darbo diena"),
            ("2026-05-14", "Šeštinės (Viešpaties žengimo į dangų šventė)"),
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

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "Naujųjų metų diena"),
            ("2025-03-11", "Lietuvos nepriklausomybės atkūrimo diena"),
            ("2025-04-18", "Didysis penktadienis"),
            ("2025-04-21", "Antroji šv. Velykų diena"),
            ("2025-05-01", "Tarptautinė darbo diena"),
            ("2025-05-29", "Šeštinės (Viešpaties žengimo į dangų šventė)"),
            ("2025-06-24", "Rasos ir Joninių diena"),
            ("2025-08-15", "Žolinė (Švč. Mergelės Marijos ėmimo į dangų diena)"),
            ("2025-12-24", "Kūčių diena"),
            ("2025-12-25", "Šv. Kalėdų pirma diena"),
            ("2025-12-26", "Šv. Kalėdų antra diena"),
            ("2025-12-31", "Naujųjų metų išvakarės"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "New Year's Day"),
            ("2025-03-11", "Day of Restoration of Independence of Lithuania"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter Monday"),
            ("2025-05-01", "International Workers' Day"),
            ("2025-05-29", "Ascension Day"),
            ("2025-06-24", "Day of Dew and Saint John"),
            ("2025-08-15", "Assumption Day"),
            ("2025-12-24", "Christmas Eve"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Second Day of Christmas"),
            ("2025-12-31", "New Year's Eve"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2025-01-01", "Новий рік"),
            ("2025-03-11", "День відновлення незалежності Литви"),
            ("2025-04-18", "Страсна пʼятниця"),
            ("2025-04-21", "Великодній понеділок"),
            ("2025-05-01", "Міжнародний день трудящих"),
            ("2025-05-29", "Вознесіння Господнє"),
            ("2025-06-24", "День роси та День Івана Купала"),
            ("2025-08-15", "Внебовзяття Пресвятої Діви Марії"),
            ("2025-12-24", "Святий вечір"),
            ("2025-12-25", "Різдво Христове"),
            ("2025-12-26", "Другий день Різдва"),
            ("2025-12-31", "Переддень Нового року"),
        )
