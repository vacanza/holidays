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

from holidays.countries.malta import Malta
from tests.common import CommonCountryTests


class TestMalta(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Malta)

    def test_new_years_day(self):
        self.assertHolidayName("L-Ewwel tas-Sena", (f"{year}-01-01" for year in self.full_range))

    def test_feast_of_saint_pauls_shipwreck(self):
        name = "Il-Festa tan-Nawfraġju ta' San Pawl"
        self.assertHolidayName(name, (f"{year}-02-10" for year in range(1987, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1987))

    def test_feast_of_saint_joseph(self):
        name = "Il-Festa ta' San Ġużepp"
        self.assertHolidayName(name, (f"{year}-03-19" for year in range(1987, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1987))

    def test_freedom_day(self):
        name = "Jum il-Ħelsien"
        self.assertHolidayName(
            name,
            (f"{year}-03-31" for year in range(self.start_year, 1987)),
            (f"{year}-03-31" for year in range(1989, self.end_year)),
        )
        self.assertNoHolidayName(name, range(1987, 1989))

    def test_good_friday(self):
        name = "Il-Ġimgħa l-Kbira"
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

    def test_workers_day(self):
        self.assertHolidayName("Jum il-Ħaddiem", (f"{year}-05-01" for year in self.full_range))

    def test_sette_giugno(self):
        name = "Sette Giugno"
        self.assertHolidayName(name, (f"{year}-06-07" for year in range(1989, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1989))

    def test_feast_of_saints_peter_and_paul(self):
        name = "Il-Festa ta' San Pietru u San Pawl"
        self.assertHolidayName(name, (f"{year}-06-29" for year in range(1987, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1987))

    def test_feast_of_the_assumption(self):
        self.assertHolidayName(
            "Il-Festa ta' Santa Marija", (f"{year}-08-15" for year in self.full_range)
        )

    def test_feast_of_our_lady_of_victories(self):
        name = "Jum il-Vitorja"
        self.assertHolidayName(name, (f"{year}-09-08" for year in range(1987, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1987))

    def test_independence_day(self):
        name = "Jum l-Indipendenza"
        self.assertHolidayName(name, (f"{year}-09-21" for year in range(1987, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1987))

    def test_feast_of_the_immaculate_conception(self):
        name = "Il-Festa tal-Immakulata Kunċizzjoni"
        self.assertHolidayName(name, (f"{year}-12-08" for year in range(1987, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1987))

    def test_republic_day(self):
        self.assertHolidayName("Jum ir-Repubblika", (f"{year}-12-13" for year in self.full_range))

    def test_christmas_day(self):
        self.assertHolidayName("Il-Milied", (f"{year}-12-25" for year in self.full_range))

    def test_1980(self):
        self.assertHolidaysInYear(
            1980,
            ("1980-01-01", "L-Ewwel tas-Sena"),
            ("1980-03-31", "Jum il-Ħelsien"),
            ("1980-04-04", "Il-Ġimgħa l-Kbira"),
            ("1980-05-01", "Jum il-Ħaddiem"),
            ("1980-08-15", "Il-Festa ta' Santa Marija"),
            ("1980-12-13", "Jum ir-Repubblika"),
            ("1980-12-25", "Il-Milied"),
        )

    def test_1987(self):
        self.assertHolidaysInYear(
            1987,
            ("1987-01-01", "L-Ewwel tas-Sena"),
            ("1987-02-10", "Il-Festa tan-Nawfraġju ta' San Pawl"),
            ("1987-03-19", "Il-Festa ta' San Ġużepp"),
            ("1987-04-17", "Il-Ġimgħa l-Kbira"),
            ("1987-05-01", "Jum il-Ħaddiem"),
            ("1987-06-29", "Il-Festa ta' San Pietru u San Pawl"),
            ("1987-08-15", "Il-Festa ta' Santa Marija"),
            ("1987-09-08", "Jum il-Vitorja"),
            ("1987-09-21", "Jum l-Indipendenza"),
            ("1987-12-08", "Il-Festa tal-Immakulata Kunċizzjoni"),
            ("1987-12-13", "Jum ir-Repubblika"),
            ("1987-12-25", "Il-Milied"),
        )

    def test_1989(self):
        self.assertHolidaysInYear(
            1989,
            ("1989-01-01", "L-Ewwel tas-Sena"),
            ("1989-02-10", "Il-Festa tan-Nawfraġju ta' San Pawl"),
            ("1989-03-19", "Il-Festa ta' San Ġużepp"),
            ("1989-03-24", "Il-Ġimgħa l-Kbira"),
            ("1989-03-31", "Jum il-Ħelsien"),
            ("1989-05-01", "Jum il-Ħaddiem"),
            ("1989-06-07", "Sette Giugno"),
            ("1989-06-29", "Il-Festa ta' San Pietru u San Pawl"),
            ("1989-08-15", "Il-Festa ta' Santa Marija"),
            ("1989-09-08", "Jum il-Vitorja"),
            ("1989-09-21", "Jum l-Indipendenza"),
            ("1989-12-08", "Il-Festa tal-Immakulata Kunċizzjoni"),
            ("1989-12-13", "Jum ir-Repubblika"),
            ("1989-12-25", "Il-Milied"),
        )

    def test_2022(self):
        self.assertHolidaysInYear(
            2022,
            ("2022-01-01", "L-Ewwel tas-Sena"),
            ("2022-02-10", "Il-Festa tan-Nawfraġju ta' San Pawl"),
            ("2022-03-19", "Il-Festa ta' San Ġużepp"),
            ("2022-03-31", "Jum il-Ħelsien"),
            ("2022-04-15", "Il-Ġimgħa l-Kbira"),
            ("2022-05-01", "Jum il-Ħaddiem"),
            ("2022-06-07", "Sette Giugno"),
            ("2022-06-29", "Il-Festa ta' San Pietru u San Pawl"),
            ("2022-08-15", "Il-Festa ta' Santa Marija"),
            ("2022-09-08", "Jum il-Vitorja"),
            ("2022-09-21", "Jum l-Indipendenza"),
            ("2022-12-08", "Il-Festa tal-Immakulata Kunċizzjoni"),
            ("2022-12-13", "Jum ir-Repubblika"),
            ("2022-12-25", "Il-Milied"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2023-01-01", "L-Ewwel tas-Sena"),
            ("2023-02-10", "Il-Festa tan-Nawfraġju ta' San Pawl"),
            ("2023-03-19", "Il-Festa ta' San Ġużepp"),
            ("2023-03-31", "Jum il-Ħelsien"),
            ("2023-04-07", "Il-Ġimgħa l-Kbira"),
            ("2023-05-01", "Jum il-Ħaddiem"),
            ("2023-06-07", "Sette Giugno"),
            ("2023-06-29", "Il-Festa ta' San Pietru u San Pawl"),
            ("2023-08-15", "Il-Festa ta' Santa Marija"),
            ("2023-09-08", "Jum il-Vitorja"),
            ("2023-09-21", "Jum l-Indipendenza"),
            ("2023-12-08", "Il-Festa tal-Immakulata Kunċizzjoni"),
            ("2023-12-13", "Jum ir-Repubblika"),
            ("2023-12-25", "Il-Milied"),
        )

    def test_l10n_ar(self):
        self.assertLocalizedHolidays(
            "ar",
            ("2023-01-01", "رأس السنة الميلادية"),
            ("2023-02-10", "عيد تحطم سفينة القديس بولس"),
            ("2023-03-19", "عيد القديس يوسف"),
            ("2023-03-31", "يوم الحرية"),
            ("2023-04-07", "الجمعة العظيمة"),
            ("2023-05-01", "عيد العمال"),
            ("2023-06-07", "سيتي جونيو"),
            ("2023-06-29", "عيد القديسين بطرس وبولس"),
            ("2023-08-15", "عيد انتقال السيدة العذراء"),
            ("2023-09-08", "عيد النصر"),
            ("2023-09-21", "عيد الاستقلال"),
            ("2023-12-08", "عيد الحبل بلا دنس"),
            ("2023-12-13", "يوم الجمهورية"),
            ("2023-12-25", "عيد الميلاد"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2023-01-01", "New Year's Day"),
            ("2023-02-10", "Feast of Saint Paul's Shipwreck"),
            ("2023-03-19", "Feast of Saint Joseph"),
            ("2023-03-31", "Freedom Day"),
            ("2023-04-07", "Good Friday"),
            ("2023-05-01", "Worker's Day"),
            ("2023-06-07", "Sette Giugno"),
            ("2023-06-29", "Feast of Saint Peter and Saint Paul"),
            ("2023-08-15", "Feast of the Assumption"),
            ("2023-09-08", "Victory Day"),
            ("2023-09-21", "Independence Day"),
            ("2023-12-08", "Feast of the Immaculate Conception"),
            ("2023-12-13", "Republic Day"),
            ("2023-12-25", "Christmas Day"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2023-01-01", "Новий рік"),
            ("2023-02-10", "Свято корабельної аварії Святого Павла"),
            ("2023-03-19", "День Святого Йосипа"),
            ("2023-03-31", "День свободи"),
            ("2023-04-07", "Страсна пʼятниця"),
            ("2023-05-01", "День трудящих"),
            ("2023-06-07", "Сетте Джуньйо"),
            ("2023-06-29", "День Святих Петра і Павла"),
            ("2023-08-15", "Внебовзяття Пресвятої Діви Марії"),
            ("2023-09-08", "День перемоги"),
            ("2023-09-21", "День незалежності"),
            ("2023-12-08", "Непорочне зачаття Діви Марії"),
            ("2023-12-13", "День Республіки"),
            ("2023-12-25", "Різдво Христове"),
        )
