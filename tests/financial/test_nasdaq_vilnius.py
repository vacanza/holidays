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
        self.assertHolidayName(name, "2008-03-21", "2010-04-02", "2026-04-03")
        self.assertHolidayName(name, self.full_range)

    def test_ascension_day(self):
        name = "Šeštinės"
        self.assertHolidayName(name, "2008-05-01", "2010-05-13", "2026-05-14")
        self.assertHolidayName(name, self.full_range)

    def test_new_years_eve(self):
        name = "Naujųjų metų išvakarės"
        years_absent = {2011, 2016, 2017, 2022, 2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertNoHolidayName(name, years_absent)
        self.assertHolidayName(
            name, (f"{year}-12-31" for year in self.full_range if year not in years_absent)
        )

    def test_special_holidays(self):
        name = "Neprekybos diena"
        self.assertHolidayName(
            name,
            "2008-02-18",
            "2008-03-10",
            "2008-03-25",
            "2008-05-02",
            "2008-05-05",
            "2008-06-23",
            "2008-07-07",
            "2008-11-03",
            "2009-01-02",
            "2010-02-15",
            "2010-03-12",
            "2010-06-25",
            "2010-07-05",
            "2011-10-31",
        )
        self.assertNoHolidayName(name, range(2012, self.end_year))

    def test_weekend_workdays_closed(self):
        self.assertFalse(self.holidays.weekend_workdays)
        for dt in (
            "2008-03-15",
            "2008-05-10",
            "2008-06-28",
            "2009-02-21",
            "2010-02-20",
            "2010-03-20",
            "2010-06-19",
            "2010-07-10",
            "2011-11-05",
            "2023-12-31",
        ):
            self.assertFalse(self.holidays.is_working_day(dt), dt)

    def test_2008(self):
        self.assertHolidaysInYear(
            2008,
            ("2008-01-01", "Naujųjų metų diena"),
            ("2008-02-18", "Neprekybos diena"),
            ("2008-03-10", "Neprekybos diena"),
            ("2008-03-11", "Lietuvos nepriklausomybės atkūrimo diena"),
            ("2008-03-21", "Didysis penktadienis"),
            ("2008-03-24", "Antroji šv. Velykų diena"),
            ("2008-03-25", "Neprekybos diena"),
            ("2008-05-01", "Tarptautinė darbo diena; Šeštinės"),
            ("2008-05-02", "Neprekybos diena"),
            ("2008-05-05", "Neprekybos diena"),
            ("2008-06-23", "Neprekybos diena"),
            ("2008-06-24", "Rasos ir Joninių diena"),
            ("2008-07-07", "Neprekybos diena"),
            ("2008-08-15", "Žolinė (Švč. Mergelės Marijos ėmimo į dangų diena)"),
            ("2008-11-03", "Neprekybos diena"),
            ("2008-12-24", "Kūčių diena"),
            ("2008-12-25", "Šv. Kalėdų pirma diena"),
            ("2008-12-26", "Šv. Kalėdų antra diena"),
            ("2008-12-31", "Naujųjų metų išvakarės"),
        )

    def test_2010(self):
        self.assertHolidaysInYear(
            2010,
            ("2010-01-01", "Naujųjų metų diena"),
            ("2010-02-15", "Neprekybos diena"),
            ("2010-02-16", "Lietuvos valstybės atkūrimo diena"),
            ("2010-03-11", "Lietuvos nepriklausomybės atkūrimo diena"),
            ("2010-03-12", "Neprekybos diena"),
            ("2010-04-02", "Didysis penktadienis"),
            ("2010-04-05", "Antroji šv. Velykų diena"),
            ("2010-05-13", "Šeštinės"),
            ("2010-06-24", "Rasos ir Joninių diena"),
            ("2010-06-25", "Neprekybos diena"),
            ("2010-07-05", "Neprekybos diena"),
            (
                "2010-07-06",
                "Valstybės (Lietuvos karaliaus Mindaugo karūnavimo) ir Tautiškos giesmės diena",
            ),
            ("2010-11-01", "Visų Šventųjų diena"),
            ("2010-12-24", "Kūčių diena"),
            ("2010-12-31", "Naujųjų metų išvakarės"),
        )

    def test_2021(self):
        self.assertHolidaysInYear(
            2021,
            ("2021-01-01", "Naujųjų metų diena"),
            ("2021-02-16", "Lietuvos valstybės atkūrimo diena"),
            ("2021-03-11", "Lietuvos nepriklausomybės atkūrimo diena"),
            ("2021-04-02", "Didysis penktadienis"),
            ("2021-04-05", "Antroji šv. Velykų diena"),
            ("2021-05-13", "Šeštinės"),
            ("2021-06-24", "Rasos ir Joninių diena"),
            (
                "2021-07-06",
                "Valstybės (Lietuvos karaliaus Mindaugo karūnavimo) ir Tautiškos giesmės diena",
            ),
            ("2021-11-01", "Visų Šventųjų diena"),
            ("2021-11-02", "Mirusiųjų atminimo (Vėlinių) diena"),
            ("2021-12-24", "Kūčių diena"),
            ("2021-12-31", "Naujųjų metų išvakarės"),
        )

    def test_2022(self):
        self.assertHolidaysInYear(
            2022,
            ("2022-02-16", "Lietuvos valstybės atkūrimo diena"),
            ("2022-03-11", "Lietuvos nepriklausomybės atkūrimo diena"),
            ("2022-04-15", "Didysis penktadienis"),
            ("2022-04-18", "Antroji šv. Velykų diena"),
            ("2022-05-26", "Šeštinės"),
            ("2022-06-24", "Rasos ir Joninių diena"),
            (
                "2022-07-06",
                "Valstybės (Lietuvos karaliaus Mindaugo karūnavimo) ir Tautiškos giesmės diena",
            ),
            ("2022-08-15", "Žolinė (Švč. Mergelės Marijos ėmimo į dangų diena)"),
            ("2022-11-01", "Visų Šventųjų diena"),
            ("2022-11-02", "Mirusiųjų atminimo (Vėlinių) diena"),
            ("2022-12-26", "Šv. Kalėdų antra diena"),
        )

    def test_2023(self):
        self.assertHolidaysInYear(
            2023,
            ("2023-02-16", "Lietuvos valstybės atkūrimo diena"),
            ("2023-04-07", "Didysis penktadienis"),
            ("2023-04-10", "Antroji šv. Velykų diena"),
            ("2023-05-01", "Tarptautinė darbo diena"),
            ("2023-05-18", "Šeštinės"),
            (
                "2023-07-06",
                "Valstybės (Lietuvos karaliaus Mindaugo karūnavimo) ir Tautiškos giesmės diena",
            ),
            ("2023-08-15", "Žolinė (Švč. Mergelės Marijos ėmimo į dangų diena)"),
            ("2023-11-01", "Visų Šventųjų diena"),
            ("2023-11-02", "Mirusiųjų atminimo (Vėlinių) diena"),
            ("2023-12-25", "Šv. Kalėdų pirma diena"),
            ("2023-12-26", "Šv. Kalėdų antra diena"),
        )

    def test_2024(self):
        self.assertHolidaysInYear(
            2024,
            ("2024-01-01", "Naujųjų metų diena"),
            ("2024-02-16", "Lietuvos valstybės atkūrimo diena"),
            ("2024-03-11", "Lietuvos nepriklausomybės atkūrimo diena"),
            ("2024-03-29", "Didysis penktadienis"),
            ("2024-04-01", "Antroji šv. Velykų diena"),
            ("2024-05-01", "Tarptautinė darbo diena"),
            ("2024-05-09", "Šeštinės"),
            ("2024-06-24", "Rasos ir Joninių diena"),
            ("2024-08-15", "Žolinė (Švč. Mergelės Marijos ėmimo į dangų diena)"),
            ("2024-11-01", "Visų Šventųjų diena"),
            ("2024-12-24", "Kūčių diena"),
            ("2024-12-25", "Šv. Kalėdų pirma diena"),
            ("2024-12-26", "Šv. Kalėdų antra diena"),
            ("2024-12-31", "Naujųjų metų išvakarės"),
        )

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "Naujųjų metų diena"),
            ("2025-03-11", "Lietuvos nepriklausomybės atkūrimo diena"),
            ("2025-04-18", "Didysis penktadienis"),
            ("2025-04-21", "Antroji šv. Velykų diena"),
            ("2025-05-01", "Tarptautinė darbo diena"),
            ("2025-05-29", "Šeštinės"),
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

    def test_special_holiday_translations(self):
        for language, name in (
            ("lt", "Neprekybos diena"),
            ("en_US", "Non-trading day"),
            ("uk", "День без торгів"),
        ):
            holidays = NasdaqVilnius(years=2009, language=language)
            self.assertEqual(holidays["2009-01-02"], name)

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
