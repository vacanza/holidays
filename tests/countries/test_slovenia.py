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

from holidays.constants import PUBLIC, SCHOOL, WORKDAY
from holidays.countries.slovenia import Slovenia
from tests.common import CommonCountryTests


class TestSlovenia(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(
            Slovenia, with_subdiv_categories=True, years_all_subdivs=range(2020, 2050)
        )

    def test_no_holidays(self):
        super().test_no_holidays()

        self.assertNoHolidays(Slovenia(categories=WORKDAY, years=range(self.start_year, 2005)))

        self.assertNoHolidays(Slovenia(categories=SCHOOL, years=self.full_range))
        for subdiv in Slovenia.subdivisions:
            self.assertNoHolidays(
                Slovenia(subdiv=subdiv, categories=SCHOOL, years=range(self.start_year, 2020))
            )

    def test_special_holidays(self):
        self.assertHoliday(
            # Solidarity Day.
            "2023-08-14",
        )

    def test_new_years_day(self):
        name = "novo leto"
        self.assertHolidayName(name, (f"{year}-01-01" for year in self.full_range))
        self.assertHolidayName(
            name,
            (
                f"{year}-01-02"
                for year in (*range(self.start_year, 2013), *range(2017, self.end_year))
            ),
        )
        self.assertNoHolidayName(name, (f"{year}-01-02" for year in range(2013, 2017)))

    def test_preserens_day_the_slovenian_cultural_holiday(self):
        self.assertHolidayName(
            "Prešernov dan, slovenski kulturni praznik",
            (f"{year}-02-08" for year in self.full_range),
        )

    def test_easter_sunday(self):
        name = "velikonočna nedelja"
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

    def test_easter_monday(self):
        name = "velikonočni ponedeljek"
        self.assertHolidayName(
            name,
            "2020-04-13",
            "2021-04-05",
            "2022-04-18",
            "2023-04-10",
            "2024-04-01",
            "2025-04-21",
        )
        self.assertHolidayName(name, self.full_range)

    def test_day_of_uprising_against_occupation(self):
        self.assertHolidayName(
            "dan upora proti okupatorju", (f"{year}-04-27" for year in self.full_range)
        )

    def test_labor_day(self):
        self.assertHolidayName(
            "praznik dela",
            (f"{year}-05-01" for year in self.full_range),
            (f"{year}-05-02" for year in self.full_range),
        )

    def test_whit_sunday(self):
        name = "binkoštna nedelja"
        self.assertHolidayName(
            name,
            "2020-05-31",
            "2021-05-23",
            "2022-06-05",
            "2023-05-28",
            "2024-05-19",
            "2025-06-08",
        )
        self.assertHolidayName(name, self.full_range)

    def test_statehood_day(self):
        self.assertHolidayName("dan državnosti", (f"{year}-06-25" for year in self.full_range))

    def test_assumption_day(self):
        self.assertHolidayName(
            "Marijino vnebovzetje", (f"{year}-08-15" for year in self.full_range)
        )

    def test_reformation_day(self):
        self.assertHolidayName("dan reformacije", (f"{year}-10-31" for year in self.full_range))

    def test_day_of_remembrance_for_the_dead(self):
        self.assertHolidayName(
            "dan spomina na mrtve", (f"{year}-11-01" for year in self.full_range)
        )

    def test_christmas_day(self):
        self.assertHolidayName("božič", (f"{year}-12-25" for year in self.full_range))

    def test_independence_and_unity_day(self):
        name_1992 = "dan samostojnosti"
        name_2005 = "dan samostojnosti in enotnosti"
        self.assertHolidayName(
            name_1992, (f"{year}-12-26" for year in range(self.start_year, 2005))
        )
        self.assertHolidayName(name_2005, (f"{year}-12-26" for year in range(2005, self.end_year)))
        self.assertNoHolidayName(name_1992, range(2005, self.end_year))
        self.assertNoHolidayName(name_2005, range(self.start_year, 2005))

    def test_primoz_trubar_day(self):
        name = "dan Primoža Trubarja"
        self.assertNoHolidayName(name)
        self.assertWorkdayHolidayName(
            name, (f"{year}-06-08" for year in range(2011, self.end_year))
        )
        self.assertNoWorkdayHolidayName(name, range(self.start_year, 2011))

    def test_triglav_day(self):
        name = "dan Triglava"
        self.assertNoHolidayName(name)
        self.assertWorkdayHolidayName(
            name, (f"{year}-08-07" for year in range(2027, self.end_year))
        )
        self.assertNoWorkdayHolidayName(name, range(self.start_year, 2027))

    def test_unification_of_prekmurje_slovenes_with_the_mother_nation(self):
        name_2006 = "združitev prekmurskih Slovencev z matičnim narodom"
        name_2026 = "priključitev Prekmurja in združitev prekmurskih Slovencev z matičnim narodom"
        self.assertNoHolidayName(name_2006)
        self.assertNoHolidayName(name_2026)
        self.assertWorkdayHolidayName(
            name_2006,
            (f"{year}-08-17" for year in (*range(2006, 2026), *range(2027, self.end_year))),
        )
        self.assertWorkdayHolidayName(name_2026, "2026-08-17")
        self.assertNoWorkdayHolidayName(name_2006, range(self.start_year, 2006), 2026)
        self.assertNoWorkdayHolidayName(
            name_2026, range(self.start_year, 2026), range(2027, self.end_year)
        )

    def test_integration_of_primorska_into_the_homeland(self):
        name_2006 = "vrnitev Primorske k matični domovini"
        name_2025 = "priključitev Primorske k matični domovini"
        self.assertNoHolidayName(name_2006)
        self.assertNoHolidayName(name_2025)
        self.assertWorkdayHolidayName(
            name_2006,
            (f"{year}-09-15" for year in (*range(2006, 2025), *range(2027, self.end_year))),
        )
        self.assertWorkdayHolidayName(name_2025, "2025-09-15", "2026-09-15")
        self.assertNoWorkdayHolidayName(name_2006, range(self.start_year, 2006), 2025, 2026)
        self.assertNoWorkdayHolidayName(
            name_2025, range(self.start_year, 2025), range(2027, self.end_year)
        )

    def test_slovenian_sports_day(self):
        name = "dan slovenskega športa"
        self.assertNoHolidayName(name)
        self.assertWorkdayHolidayName(
            name, (f"{year}-09-23" for year in range(2020, self.end_year))
        )
        self.assertNoWorkdayHolidayName(name, range(self.start_year, 2020))

    def test_sovereignty_day(self):
        name = "dan suverenosti"
        self.assertNoHolidayName(name)
        self.assertWorkdayHolidayName(
            name, (f"{year}-10-25" for year in range(2015, self.end_year))
        )
        self.assertNoWorkdayHolidayName(name, range(self.start_year, 2015))

    def test_science_day(self):
        name = "dan znanosti"
        self.assertNoHolidayName(name)
        self.assertWorkdayHolidayName(
            name, (f"{year}-11-10" for year in range(2025, self.end_year))
        )
        self.assertNoWorkdayHolidayName(name, range(self.start_year, 2025))

    def test_rudolf_maister_day(self):
        name = "dan Rudolfa Maistra"
        self.assertNoHolidayName(name)
        self.assertWorkdayHolidayName(
            name, (f"{year}-11-23" for year in range(2005, self.end_year))
        )
        self.assertNoWorkdayHolidayName(name, range(self.start_year, 2005))

    def test_school_new_year_break(self):
        name = "novoletne počitnice"
        self.assertNoHolidayName(name)
        for holidays in self.subdiv_school_holidays.values():
            self.assertHolidayName(
                name,
                holidays,
                "2020-01-01",
                "2020-01-02",
                "2020-12-25",
                "2020-12-31",
                "2021-01-01",
                "2021-01-02",
                # Dec 25, 2021 was Saturday -> break started Monday Dec 27.
                "2021-12-27",
                "2021-12-31",
                "2022-01-01",
                "2022-01-02",
                # Dec 25, 2022 was Sunday -> break started Monday Dec 26.
                "2022-12-26",
                "2022-12-31",
                "2023-01-01",
                "2023-01-02",
                "2023-12-25",
                "2023-12-31",
                "2024-01-01",
                "2024-01-02",
                "2024-12-25",
                "2024-12-31",
                "2025-01-01",
                "2025-01-02",
                "2025-12-25",
                "2025-12-31",
                "2026-01-01",
                "2026-01-02",
                "2026-12-25",
                "2026-12-31",
                "2027-01-01",
                "2027-01-02",
                (f"{year}-01-01" for year in range(2020, self.end_year)),
                (f"{year}-01-02" for year in range(2020, self.end_year)),
            )
            self.assertNoHoliday(
                holidays,
                "2020-12-24",
                "2021-01-03",
                "2021-12-26",
                "2022-01-03",
                "2022-12-25",
                "2023-01-03",
                "2023-12-24",
                "2024-01-03",
                "2024-12-24",
                "2026-01-03",
                "2026-12-24",
            )
            self.assertHolidayName(name, holidays, range(2020, self.end_year))
            for year in range(2020, self.end_year):
                match year:
                    case 2021 | 2027 | 2032 | 2038 | 2049:
                        days = 7
                    case 2022 | 2033 | 2039 | 2044:
                        days = 8
                    case _:
                        days = 9
                self.assertHolidayNameCount(name, days, holidays, year)

    def test_school_winter_break(self):
        name = "zimske počitnice"
        self.assertNoHolidayName(name)
        for subdiv, dts, no_dts in (
            (
                "Vzhodna",
                (
                    "2020-02-24",
                    "2020-02-28",
                    "2021-02-15",
                    "2021-02-19",
                    "2022-02-28",
                    "2022-03-04",
                    # Shifted in 2023 per Art. 18.a(2) (Planica World Championships).
                    "2023-01-30",
                    "2023-02-03",
                    "2024-02-26",
                    "2024-03-01",
                    "2025-02-17",
                    "2025-02-21",
                    "2026-02-23",
                    "2026-02-27",
                    "2027-02-15",
                    "2027-02-19",
                ),
                ("2020-02-21", "2023-02-06", "2025-02-24", "2026-02-20", "2026-02-28"),
            ),
            (
                "Zahodna",
                (
                    "2020-02-17",
                    "2020-02-21",
                    "2021-02-22",
                    "2021-02-26",
                    "2022-02-21",
                    "2022-02-25",
                    # Shifted in 2023 per Art. 18.a(2) (Planica World Championships).
                    "2023-02-06",
                    "2023-02-10",
                    "2024-02-19",
                    "2024-02-23",
                    "2025-02-24",
                    "2025-02-28",
                    "2026-02-16",
                    "2026-02-20",
                    "2027-02-22",
                    "2027-02-26",
                ),
                ("2020-02-24", "2023-01-30", "2025-02-21", "2026-02-15", "2026-02-23"),
            ),
        ):
            holidays = self.subdiv_school_holidays[subdiv]
            self.assertHolidayName(name, holidays, *dts)
            self.assertNoHoliday(holidays, *no_dts)
            self.assertHolidayName(name, holidays, range(2020, self.end_year))
            self.assertHolidayNameCount(name, 5, holidays, range(2020, self.end_year))

    def test_school_may_day_break(self):
        name = "prvomajske počitnice"
        self.assertNoHolidayName(name)
        for holidays in self.subdiv_school_holidays.values():
            self.assertHolidayName(
                name,
                holidays,
                "2020-04-27",
                "2020-05-01",
                "2021-04-27",
                "2021-05-02",
                "2022-04-27",
                "2022-05-02",
                "2023-04-27",
                "2023-05-02",
                "2024-04-27",
                "2024-05-02",
                "2025-04-27",
                "2025-05-02",
                "2026-04-27",
                "2026-05-01",
                "2027-04-27",
                "2027-05-02",
            )
            self.assertNoHoliday(
                holidays,
                "2020-04-26",
                "2020-05-02",
                "2025-04-26",
                "2025-05-03",
                "2026-04-26",
                "2026-05-02",
            )
            self.assertHolidayName(name, holidays, range(2020, self.end_year))
            for year in range(2020, self.end_year):
                self.assertHolidayNameCount(
                    name, 5 if year in {2020, 2026, 2037, 2043, 2048} else 6, holidays, year
                )

    def test_school_summer_break(self):
        name = "poletne počitnice"
        self.assertNoHolidayName(name)
        for holidays in self.subdiv_school_holidays.values():
            self.assertHolidayName(
                name,
                holidays,
                "2020-06-26",
                "2020-08-31",
                "2021-06-28",
                "2021-08-31",
                "2022-06-27",
                "2022-08-31",
                "2023-06-26",
                "2023-08-31",
                "2024-06-26",
                "2024-08-31",
                "2025-06-26",
                "2025-08-31",
                "2026-06-26",
                "2026-08-31",
                "2027-06-28",
                "2027-08-31",
            )
            self.assertNoHoliday(
                holidays,
                "2020-06-25",
                "2020-09-01",
                "2021-06-27",
                "2022-06-26",
                "2026-06-25",
                "2026-09-01",
                "2027-06-27",
            )
            self.assertHolidayName(name, holidays, range(2020, self.end_year))
            for year in range(2020, self.end_year):
                match year:
                    case 2021 | 2027 | 2032 | 2038 | 2049:
                        days = 65
                    case 2022 | 2033 | 2039 | 2044:
                        days = 66
                    case _:
                        days = 67
                self.assertHolidayNameCount(name, days, holidays, year)

    def test_school_autumn_break(self):
        name = "jesenske počitnice"
        self.assertNoHolidayName(name)
        for holidays in self.subdiv_school_holidays.values():
            self.assertHolidayName(
                name,
                holidays,
                "2020-10-26",
                "2020-11-08",
                "2021-10-25",
                "2021-11-01",
                "2022-10-31",
                "2022-11-04",
                "2023-10-30",
                "2023-11-03",
                "2024-10-28",
                "2024-11-01",
                "2025-10-27",
                "2025-10-31",
                "2026-10-26",
                "2026-10-30",
                "2027-10-25",
                "2027-10-29",
            )
            self.assertNoHoliday(
                holidays,
                "2020-10-25",
                "2020-11-09",
                "2021-10-24",
                "2021-11-02",
                "2022-10-30",
                "2022-11-05",
                "2026-10-25",
                "2026-10-31",
            )
            self.assertHolidayName(name, holidays, range(2020, self.end_year))
            for year in range(2020, self.end_year):
                match year:
                    case 2020:
                        days = 14
                    case 2021:
                        days = 8
                    case _:
                        days = 5
                self.assertHolidayNameCount(name, days, holidays, year)

    def test_school_free_day(self):
        name = "pouka prost dan"
        self.assertNoHolidayName(name)
        common_dts = (
            "2020-01-03",
            "2021-04-26",
            "2022-02-07",
            "2024-05-03",
            "2025-01-03",
            "2027-04-26",
        )
        for holidays in self.subdiv_school_holidays.values():
            self.assertHolidayName(name, holidays, *common_dts)
            self.assertNoHolidayName(name, holidays, 2026, range(2028, self.end_year))
        # In 2023, Apr 26 was granted only to Zahodna.
        self.assertHolidayName(name, self.subdiv_school_holidays["Zahodna"], "2023-04-26")
        self.assertNoHolidayName(name, self.subdiv_school_holidays["Vzhodna"], 2023)
        self.assertNoHoliday(self.subdiv_school_holidays["Vzhodna"], "2023-04-26")

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2026-01-01", "novo leto"),
            ("2026-01-02", "novo leto"),
            ("2026-02-08", "Prešernov dan, slovenski kulturni praznik"),
            ("2026-04-05", "velikonočna nedelja"),
            ("2026-04-06", "velikonočni ponedeljek"),
            ("2026-04-27", "dan upora proti okupatorju"),
            ("2026-05-01", "praznik dela"),
            ("2026-05-02", "praznik dela"),
            ("2026-05-24", "binkoštna nedelja"),
            ("2026-06-08", "dan Primoža Trubarja"),
            ("2026-06-25", "dan državnosti"),
            ("2026-08-15", "Marijino vnebovzetje"),
            (
                "2026-08-17",
                "priključitev Prekmurja in združitev prekmurskih Slovencev z matičnim narodom",
            ),
            ("2026-09-15", "priključitev Primorske k matični domovini"),
            ("2026-09-23", "dan slovenskega športa"),
            ("2026-10-25", "dan suverenosti"),
            ("2026-10-31", "dan reformacije"),
            ("2026-11-01", "dan spomina na mrtve"),
            ("2026-11-10", "dan znanosti"),
            ("2026-11-23", "dan Rudolfa Maistra"),
            ("2026-12-25", "božič"),
            ("2026-12-26", "dan samostojnosti in enotnosti"),
            categories=(PUBLIC, WORKDAY),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2026-01-01", "New Year's Day"),
            ("2026-01-02", "New Year's Day"),
            ("2026-02-08", "Prešeren's Day, the Slovenian Cultural Holiday"),
            ("2026-04-05", "Easter Sunday"),
            ("2026-04-06", "Easter Monday"),
            ("2026-04-27", "Day of Uprising Against Occupation"),
            ("2026-05-01", "Labor Day"),
            ("2026-05-02", "Labor Day"),
            ("2026-05-24", "Pentecost"),
            ("2026-06-08", "Primož Trubar Day"),
            ("2026-06-25", "Statehood Day"),
            ("2026-08-15", "Assumption Day"),
            (
                "2026-08-17",
                "Annexation of Prekmurje and Unification of Prekmurje Slovenes "
                "with the Mother Nation",
            ),
            ("2026-09-15", "Integration of Primorska into the Homeland"),
            ("2026-09-23", "Slovenian Sport's Day"),
            ("2026-10-25", "Sovereignty Day"),
            ("2026-10-31", "Reformation Day"),
            ("2026-11-01", "Day of Remembrance for the Dead"),
            ("2026-11-10", "Science Day"),
            ("2026-11-23", "Rudolf Maister Day"),
            ("2026-12-25", "Christmas Day"),
            ("2026-12-26", "Independence and Unity Day"),
            categories=(PUBLIC, WORKDAY),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2026-01-01", "Новий рік"),
            ("2026-01-02", "Новий рік"),
            ("2026-02-08", "День Прешерена, свято словенської культури"),
            ("2026-04-05", "Великдень"),
            ("2026-04-06", "Великодній понеділок"),
            ("2026-04-27", "День спротиву окупантам"),
            ("2026-05-01", "День праці"),
            ("2026-05-02", "День праці"),
            ("2026-05-24", "Пʼятидесятниця"),
            ("2026-06-08", "День Приможа Трубара"),
            ("2026-06-25", "День державності"),
            ("2026-08-15", "Внебовзяття Пресвятої Діви Марії"),
            (
                "2026-08-17",
                "Приєднання Прекмурʼя та обʼєднання прекмурських словенців з материнською нацією",
            ),
            ("2026-09-15", "Приєднання Словенського Приморʼя до батьківщини"),
            ("2026-09-23", "День словенського спорту"),
            ("2026-10-25", "День суверенітету"),
            ("2026-10-31", "День Реформації"),
            ("2026-11-01", "День памʼяті померлих"),
            ("2026-11-10", "День науки"),
            ("2026-11-23", "День Рудольфа Майстера"),
            ("2026-12-25", "Різдво Христове"),
            ("2026-12-26", "День незалежності та єднання"),
            categories=(PUBLIC, WORKDAY),
        )

    def _assert_school_l10n(self, language, *expected):
        for subdiv, dt, name in expected:
            self.assertHolidayName(
                name,
                Slovenia(subdiv=subdiv, years=2025, language=language, categories=SCHOOL),
                dt,
            )

    def test_l10n_default_school(self):
        self._assert_school_l10n(
            None,
            ("Vzhodna", "2025-01-01", "novoletne počitnice"),
            ("Vzhodna", "2025-01-03", "pouka prost dan"),
            ("Vzhodna", "2025-02-17", "zimske počitnice"),
            ("Zahodna", "2025-02-24", "zimske počitnice"),
            ("Vzhodna", "2025-04-27", "prvomajske počitnice"),
            ("Vzhodna", "2025-06-26", "poletne počitnice"),
            ("Vzhodna", "2025-10-27", "jesenske počitnice"),
        )

    def test_l10n_en_us_school(self):
        self._assert_school_l10n(
            "en_US",
            ("Vzhodna", "2025-01-01", "New Year Break"),
            ("Vzhodna", "2025-01-03", "School-Free Day"),
            ("Vzhodna", "2025-02-17", "Winter Break"),
            ("Zahodna", "2025-02-24", "Winter Break"),
            ("Vzhodna", "2025-04-27", "May Day Break"),
            ("Vzhodna", "2025-06-26", "Summer Break"),
            ("Vzhodna", "2025-10-27", "Autumn Break"),
        )

    def test_l10n_uk_school(self):
        self._assert_school_l10n(
            "uk",
            ("Vzhodna", "2025-01-01", "Новорічні канікули"),
            ("Vzhodna", "2025-01-03", "Вільний від навчання день"),
            ("Vzhodna", "2025-02-17", "Зимові канікули"),
            ("Zahodna", "2025-02-24", "Зимові канікули"),
            ("Vzhodna", "2025-04-27", "Першотравневі канікули"),
            ("Vzhodna", "2025-06-26", "Літні канікули"),
            ("Vzhodna", "2025-10-27", "Осінні канікули"),
        )
