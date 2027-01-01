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

from holidays.countries.peru import Peru
from tests.common import CommonCountryTests


class TestPeru(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Peru)

    def test_new_years_day(self):
        self.assertHolidayName("Año Nuevo", (f"{year}-01-01" for year in self.full_range))

    def test_maundy_thursday(self):
        name = "Jueves Santo"
        self.assertHolidayName(
            name,
            "2020-04-09",
            "2021-04-01",
            "2022-04-14",
            "2023-04-06",
            "2024-03-28",
            "2025-04-17",
        )
        self.assertHolidayName(name, self.full_range)

    def test_good_friday(self):
        name = "Viernes Santo"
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

    def test_easter_sunday(self):
        name = "Domingo de Resurrección"
        self.assertHolidayName(
            name,
            "2020-04-12",
            "2021-04-04",
            "2022-04-17",
            "2023-04-09",
            "2024-03-31",
            "2025-04-20",
        )
        self.assertHolidayName(name, self.full_range)

    def test_labor_day(self):
        self.assertHolidayName("Día del Trabajo", (f"{year}-05-01" for year in self.full_range))

    def test_battle_of_arica_and_flag_day(self):
        name = "Batalla de Arica y Día de la Bandera"
        self.assertHolidayName(name, (f"{year}-06-07" for year in range(2024, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2024))

    def test_saint_peter_and_saint_pauls_day(self):
        self.assertHolidayName(
            "San Pedro y San Pablo", (f"{year}-06-29" for year in self.full_range)
        )

    def test_peruvian_air_force_day(self):
        name = "Día de la Fuerza Aérea del Perú"
        self.assertHolidayName(name, (f"{year}-07-23" for year in range(2023, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2023))

    def test_independence_day(self):
        self.assertHolidayName(
            "Día de la Independencia", (f"{year}-07-28" for year in self.full_range)
        )

    def test_great_military_parade_day(self):
        self.assertHolidayName(
            "Día de la Gran Parada Militar", (f"{year}-07-29" for year in self.full_range)
        )

    def test_battle_of_junin(self):
        name = "Batalla de Junín"
        self.assertHolidayName(name, (f"{year}-08-06" for year in range(2022, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2022))

    def test_rose_of_lima_day(self):
        self.assertHolidayName("Santa Rosa de Lima", (f"{year}-08-30" for year in self.full_range))

    def test_battle_of_angamos(self):
        self.assertHolidayName("Combate de Angamos", (f"{year}-10-08" for year in self.full_range))

    def test_all_saints_day(self):
        self.assertHolidayName("Todos Los Santos", (f"{year}-11-01" for year in self.full_range))

    def test_immaculate_conception(self):
        self.assertHolidayName(
            "Inmaculada Concepción", (f"{year}-12-08" for year in self.full_range)
        )

    def test_battle_of_ayacucho(self):
        name = "Batalla de Ayacucho"
        self.assertHolidayName(name, (f"{year}-12-09" for year in range(2022, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2022))

    def test_christmas_day(self):
        self.assertHolidayName("Navidad del Señor", (f"{year}-12-25" for year in self.full_range))

    def test_2019(self):
        self.assertHolidaysInYear(
            2019,
            ("2019-01-01", "Año Nuevo"),
            ("2019-04-18", "Jueves Santo"),
            ("2019-04-19", "Viernes Santo"),
            ("2019-04-21", "Domingo de Resurrección"),
            ("2019-05-01", "Día del Trabajo"),
            ("2019-06-29", "San Pedro y San Pablo"),
            ("2019-07-28", "Día de la Independencia"),
            ("2019-07-29", "Día de la Gran Parada Militar"),
            ("2019-08-30", "Santa Rosa de Lima"),
            ("2019-10-08", "Combate de Angamos"),
            ("2019-11-01", "Todos Los Santos"),
            ("2019-12-08", "Inmaculada Concepción"),
            ("2019-12-25", "Navidad del Señor"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2022-01-01", "Año Nuevo"),
            ("2022-04-14", "Jueves Santo"),
            ("2022-04-15", "Viernes Santo"),
            ("2022-04-17", "Domingo de Resurrección"),
            ("2022-05-01", "Día del Trabajo"),
            ("2022-06-29", "San Pedro y San Pablo"),
            ("2022-07-28", "Día de la Independencia"),
            ("2022-07-29", "Día de la Gran Parada Militar"),
            ("2022-08-06", "Batalla de Junín"),
            ("2022-08-30", "Santa Rosa de Lima"),
            ("2022-10-08", "Combate de Angamos"),
            ("2022-11-01", "Todos Los Santos"),
            ("2022-12-08", "Inmaculada Concepción"),
            ("2022-12-09", "Batalla de Ayacucho"),
            ("2022-12-25", "Navidad del Señor"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2022-01-01", "New Year's Day"),
            ("2022-04-14", "Maundy Thursday"),
            ("2022-04-15", "Good Friday"),
            ("2022-04-17", "Easter Sunday"),
            ("2022-05-01", "Labor Day"),
            ("2022-06-29", "Saint Peter and Saint Paul's Day"),
            ("2022-07-28", "Independence Day"),
            ("2022-07-29", "Great Military Parade Day"),
            ("2022-08-06", "Battle of Junín Day"),
            ("2022-08-30", "Rose of Lima Day"),
            ("2022-10-08", "Battle of Angamos Day"),
            ("2022-11-01", "All Saints' Day"),
            ("2022-12-08", "Immaculate Conception"),
            ("2022-12-09", "Battle of Ayacucho Day"),
            ("2022-12-25", "Christmas Day"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2022-01-01", "Новий рік"),
            ("2022-04-14", "Великий четвер"),
            ("2022-04-15", "Страсна пʼятниця"),
            ("2022-04-17", "Великдень"),
            ("2022-05-01", "День праці"),
            ("2022-06-29", "День Святих Петра і Павла"),
            ("2022-07-28", "День незалежності"),
            ("2022-07-29", "День Великого військового параду"),
            ("2022-08-06", "День битви під Хуніном"),
            ("2022-08-30", "День Святої Рози Лімської"),
            ("2022-10-08", "День битви під Ангамосом"),
            ("2022-11-01", "День усіх святих"),
            ("2022-12-08", "Непорочне зачаття Діви Марії"),
            ("2022-12-09", "День битви при Аякучо"),
            ("2022-12-25", "Різдво Христове"),
        )
