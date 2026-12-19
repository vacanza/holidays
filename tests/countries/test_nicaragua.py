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

from holidays.countries.nicaragua import Nicaragua
from tests.common import CommonCountryTests


class TestNicaragua(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Nicaragua)

    def test_new_years_day(self):
        self.assertHolidayName("Año Nuevo", (f"{year}-01-01" for year in self.full_range))

    def test_ruben_dario_birthday(self):
        name = "Natalicio de Rubén Darío"
        self.assertHolidayName(name, (f"{year}-01-18" for year in range(2027, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2027))

    def test_national_day_of_reconciliation_and_peace(self):
        name = "Día Nacional de la Reconciliación y la Paz"
        self.assertHolidayName(name, (f"{year}-02-02" for year in range(2026, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2026))

    def test_anniversary_of_the_death_of_augusto_c_sandino(self):
        name = "Tránsito a la Inmortalidad del General Augusto C. Sandino"
        self.assertHolidayName(name, (f"{year}-02-21" for year in range(2026, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2026))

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

    def test_labor_day(self):
        self.assertHolidayName("Día del Trabajo", (f"{year}-05-01" for year in self.full_range))

    def test_mothers_day(self):
        name = "Día de la Madre"
        self.assertHolidayName(name, (f"{year}-05-30" for year in range(2022, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2022))

    def test_revolution_day(self):
        name = "Día de la Revolución"
        self.assertHolidayName(name, (f"{year}-07-19" for year in range(1979, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1979))

    def test_battle_of_san_jacinto_day(self):
        self.assertHolidayName(
            "Batalla de San Jacinto", (f"{year}-09-14" for year in self.full_range)
        )

    def test_independence_day(self):
        self.assertHolidayName(
            "Día de la Independencia", (f"{year}-09-15" for year in self.full_range)
        )

    def test_anniversary_of_the_death_of_carlos_fonseca_amador(self):
        name = "Tránsito a la Inmortalidad del Comandante Carlos Fonseca Amador"
        self.assertHolidayName(name, (f"{year}-11-08" for year in range(2026, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2026))

    def test_immaculate_conception(self):
        self.assertHolidayName(
            "Concepción de María", (f"{year}-12-08" for year in self.full_range)
        )

    def test_christmas_day(self):
        self.assertHolidayName("Navidad", (f"{year}-12-25" for year in self.full_range))

    def test_descent_of_saint_dominic(self):
        name = "Bajada de Santo Domingo"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "MN":
                self.assertHolidayName(
                    name, holidays, (f"{year}-08-01" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_ascent_of_saint_dominic(self):
        name = "Subida de Santo Domingo"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "MN":
                self.assertHolidayName(
                    name, holidays, (f"{year}-08-10" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_2023(self):
        self.assertHolidaysInYear(
            2023,
            ("2023-01-01", "Año Nuevo"),
            ("2023-04-06", "Jueves Santo"),
            ("2023-04-07", "Viernes Santo"),
            ("2023-05-01", "Día del Trabajo"),
            ("2023-05-30", "Día de la Madre"),
            ("2023-07-19", "Día de la Revolución"),
            ("2023-09-14", "Batalla de San Jacinto"),
            ("2023-09-15", "Día de la Independencia"),
            ("2023-12-08", "Concepción de María"),
            ("2023-12-25", "Navidad"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "Año Nuevo"),
            ("2026-02-02", "Día Nacional de la Reconciliación y la Paz"),
            ("2026-02-21", "Tránsito a la Inmortalidad del General Augusto C. Sandino"),
            ("2026-04-02", "Jueves Santo"),
            ("2026-04-03", "Viernes Santo"),
            ("2026-05-01", "Día del Trabajo"),
            ("2026-05-30", "Día de la Madre"),
            ("2026-07-19", "Día de la Revolución"),
            ("2026-09-14", "Batalla de San Jacinto"),
            ("2026-09-15", "Día de la Independencia"),
            ("2026-11-08", "Tránsito a la Inmortalidad del Comandante Carlos Fonseca Amador"),
            ("2026-12-08", "Concepción de María"),
            ("2026-12-25", "Navidad"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2027-01-01", "Año Nuevo"),
            ("2027-01-18", "Natalicio de Rubén Darío"),
            ("2027-02-02", "Día Nacional de la Reconciliación y la Paz"),
            ("2027-02-21", "Tránsito a la Inmortalidad del General Augusto C. Sandino"),
            ("2027-03-25", "Jueves Santo"),
            ("2027-03-26", "Viernes Santo"),
            ("2027-05-01", "Día del Trabajo"),
            ("2027-05-30", "Día de la Madre"),
            ("2027-07-19", "Día de la Revolución"),
            ("2027-08-01", "Bajada de Santo Domingo"),
            ("2027-08-10", "Subida de Santo Domingo"),
            ("2027-09-14", "Batalla de San Jacinto"),
            ("2027-09-15", "Día de la Independencia"),
            ("2027-11-08", "Tránsito a la Inmortalidad del Comandante Carlos Fonseca Amador"),
            ("2027-12-08", "Concepción de María"),
            ("2027-12-25", "Navidad"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2027-01-01", "New Year's Day"),
            ("2027-01-18", "Rubén Darío's Birthday"),
            ("2027-02-02", "National Day of Reconciliation and Peace"),
            ("2027-02-21", "Anniversary of the Death of General Augusto C. Sandino"),
            ("2027-03-25", "Maundy Thursday"),
            ("2027-03-26", "Good Friday"),
            ("2027-05-01", "Labor Day"),
            ("2027-05-30", "Mother's Day"),
            ("2027-07-19", "Revolution Day"),
            ("2027-08-01", "Descent of Saint Dominic"),
            ("2027-08-10", "Ascent of Saint Dominic"),
            ("2027-09-14", "Battle of San Jacinto Day"),
            ("2027-09-15", "Independence Day"),
            ("2027-11-08", "Anniversary of the Death of Commander Carlos Fonseca Amador"),
            ("2027-12-08", "Immaculate Conception"),
            ("2027-12-25", "Christmas Day"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2027-01-01", "Новий рік"),
            ("2027-01-18", "День народження Рубена Даріо"),
            ("2027-02-02", "Національний день примирення та миру"),
            ("2027-02-21", "Річниця смерті генерала Августо Сесара Сандіно"),
            ("2027-03-25", "Великий четвер"),
            ("2027-03-26", "Страсна пʼятниця"),
            ("2027-05-01", "День праці"),
            ("2027-05-30", "День матері"),
            ("2027-07-19", "День революції"),
            ("2027-08-01", "Спуск Святого Домініка"),
            ("2027-08-10", "Підйом Святого Домініка"),
            ("2027-09-14", "Річниця битви під Сан-Хасінто"),
            ("2027-09-15", "День незалежності"),
            ("2027-11-08", "Річниця смерті команданте Карлоса Фонсеки Амадора"),
            ("2027-12-08", "Непорочне зачаття Діви Марії"),
            ("2027-12-25", "Різдво Христове"),
        )
