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

from holidays.constants import PUBLIC, SCHOOL
from holidays.countries.poland import Poland
from tests.common import CommonCountryTests


class TestPoland(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Poland, with_subdiv_categories=True)

    def test_no_holidays(self):
        super().test_no_holidays()
        self.assertNoSchoolHolidays()

    def test_special_holidays(self):
        self.assertHoliday("2018-11-12")

    def test_new_years_day(self):
        self.assertHolidayName("Nowy Rok", (f"{year}-01-01" for year in self.full_range))

    def test_epiphany(self):
        name = "Święto Trzech Króli"
        self.assertHolidayName(
            name,
            (
                f"{year}-01-06"
                for year in (*range(self.start_year, 1961), *range(2011, self.end_year))
            ),
        )
        self.assertNoHolidayName(name, range(1961, 2011))

    def test_candlemas(self):
        name = "Oczyszczenie Najświętszej Marii Panny"
        self.assertHolidayName(name, (f"{year}-02-02" for year in range(self.start_year, 1951)))
        self.assertNoHolidayName(name, range(1951, self.end_year))

    def test_easter_sunday(self):
        name = "Niedziela Wielkanocna"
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
        name = "Poniedziałek Wielkanocny"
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

    def test_national_day(self):
        name = "Święto Państwowe"
        self.assertHolidayName(name, (f"{year}-05-01" for year in range(1950, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1950))

    def test_national_day_of_the_third_of_may(self):
        name = "Święto Narodowe Trzeciego Maja"
        self.assertHolidayName(
            name,
            (
                f"{year}-05-03"
                for year in (*range(self.start_year, 1951), *range(1990, self.end_year))
            ),
        )
        self.assertNoHolidayName(name, range(1951, 1990))

    def test_national_victory_and_freedom_day(self):
        name = "Narodowe Święto Zwycięstwa i Wolności"
        self.assertHolidayName(name, (f"{year}-05-09" for year in range(1946, 1951)))
        self.assertNoHolidayName(name, range(self.start_year, 1946), range(1951, self.end_year))

    def test_ascension_day(self):
        name = "Wniebowstąpienie Pańskie"
        self.assertHolidayName(
            name,
            "1930-05-29",
            "1934-05-10",
            "1939-05-18",
            "1945-05-10",
            "1950-05-18",
        )
        self.assertHolidayName(name, range(self.start_year, 1951))
        self.assertNoHolidayName(name, range(1951, self.end_year))

    def test_pentecost(self):
        name = "Zielone Świątki"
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

    def test_pentecost_monday(self):
        name = "Drugi dzień Zielonych Świątek"
        self.assertHolidayName(
            name,
            "1930-06-09",
            "1934-05-21",
            "1939-05-29",
            "1945-05-21",
            "1950-05-29",
        )
        self.assertHolidayName(name, range(self.start_year, 1951))
        self.assertNoHolidayName(name, range(1951, self.end_year))

    def test_corpus_christi(self):
        name = "Dzień Bożego Ciała"
        self.assertHolidayName(
            name,
            "2020-06-11",
            "2021-06-03",
            "2022-06-16",
            "2023-06-08",
            "2024-05-30",
            "2025-06-19",
        )
        self.assertHolidayName(name, self.full_range)

    def test_saints_peter_and_paul_day(self):
        name = "Uroczystość Świętych Apostołów Piotra i Pawła"
        self.assertHolidayName(name, (f"{year}-06-29" for year in range(self.start_year, 1951)))
        self.assertNoHolidayName(name, range(1951, self.end_year))

    def test_national_day_of_rebirth_of_poland(self):
        name = "Narodowe Święto Odrodzenia Polski"
        self.assertHolidayName(name, (f"{year}-07-22" for year in range(1945, 1990)))
        self.assertNoHolidayName(name, range(self.start_year, 1945), range(1990, self.end_year))

    def test_assumption_day(self):
        name = "Wniebowzięcie Najświętszej Marii Panny"
        self.assertHolidayName(
            name,
            (
                f"{year}-08-15"
                for year in (*range(self.start_year, 1961), *range(1989, self.end_year))
            ),
        )
        self.assertNoHolidayName(name, range(1961, 1989))

    def test_all_saints_day(self):
        self.assertHolidayName(
            "Uroczystość Wszystkich Świętych", (f"{year}-11-01" for year in self.full_range)
        )

    def test_national_independence_day(self):
        name = "Narodowe Święto Niepodległości"
        self.assertHolidayName(
            name, (f"{year}-11-11" for year in (*range(1937, 1945), *range(1989, self.end_year)))
        )
        self.assertNoHolidayName(name, range(self.start_year, 1937), range(1945, 1989))

    def test_immaculate_conception_of_the_blessed_virgin_mary(self):
        name = "Niepokalane Poczęcie Najświętszej Marii Panny"
        self.assertHolidayName(name, (f"{year}-12-08" for year in range(self.start_year, 1951)))
        self.assertNoHolidayName(name, range(1951, self.end_year))

    def test_christmas_eve(self):
        name = "Wigilia Bożego Narodzenia"
        self.assertHolidayName(name, (f"{year}-12-24" for year in range(2025, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2025))

    def test_christmas_day(self):
        self.assertHolidayName(
            "Boże Narodzenie (pierwszy dzień)", (f"{year}-12-25" for year in self.full_range)
        )

    def test_second_day_of_christmas(self):
        self.assertHolidayName(
            "Boże Narodzenie (drugi dzień)", (f"{year}-12-26" for year in self.full_range)
        )

    def test_school_winter_break(self):
        name = "Ferie zimowe"
        self.assertNoHolidayName(name)
        # The two-week period the minister assigns to each voivodeship.
        subdiv_dates = {
            "02": (
                "2018-01-15",
                "2018-01-28",
                "2025-02-03",
                "2025-02-16",
                "2026-02-02",
                "2026-02-15",
                "2028-02-14",
                "2028-02-27",
            ),
            "04": (
                "2018-02-12",
                "2018-02-25",
                "2025-01-20",
                "2025-02-02",
                "2028-01-17",
                "2028-01-30",
            ),
            "06": (
                "2018-01-29",
                "2018-02-11",
                "2025-02-17",
                "2025-03-02",
                "2028-02-14",
                "2028-02-27",
            ),
            "08": (
                "2018-02-12",
                "2018-02-25",
                "2025-01-20",
                "2025-02-02",
                "2028-01-17",
                "2028-01-30",
            ),
            "10": (
                "2018-01-29",
                "2018-02-11",
                "2025-02-17",
                "2025-03-02",
                "2028-01-31",
                "2028-02-13",
            ),
            "12": (
                "2018-02-12",
                "2018-02-25",
                "2025-01-20",
                "2025-02-02",
                "2028-02-14",
                "2028-02-27",
            ),
            "14": (
                "2018-01-15",
                "2018-01-28",
                "2025-02-03",
                "2025-02-16",
                "2026-01-19",
                "2026-02-01",
                "2028-01-31",
                "2028-02-13",
            ),
            "16": (
                "2018-01-15",
                "2018-01-28",
                "2025-02-03",
                "2025-02-16",
                "2028-02-14",
                "2028-02-27",
            ),
            "18": (
                "2018-01-29",
                "2018-02-11",
                "2025-02-17",
                "2025-03-02",
                "2026-02-16",
                "2026-03-01",
                "2028-01-31",
                "2028-02-13",
            ),
            "20": (
                "2018-01-22",
                "2018-02-04",
                "2025-01-27",
                "2025-02-09",
                "2028-01-17",
                "2028-01-30",
            ),
            "22": (
                "2018-01-29",
                "2018-02-11",
                "2025-02-17",
                "2025-03-02",
                "2028-01-17",
                "2028-01-30",
            ),
            "24": (
                "2018-01-29",
                "2018-02-11",
                "2025-02-17",
                "2025-03-02",
                "2028-02-14",
                "2028-02-27",
            ),
            "26": (
                "2018-02-12",
                "2018-02-25",
                "2025-01-20",
                "2025-02-02",
                "2028-01-17",
                "2028-01-30",
            ),
            "28": (
                "2018-01-22",
                "2018-02-04",
                "2025-01-27",
                "2025-02-09",
                "2028-01-31",
                "2028-02-13",
            ),
            "30": (
                "2018-02-12",
                "2018-02-25",
                "2025-01-20",
                "2025-02-02",
                "2028-01-17",
                "2028-01-30",
            ),
            "32": (
                "2018-01-15",
                "2018-01-28",
                "2025-02-03",
                "2025-02-16",
                "2028-01-17",
                "2028-01-30",
            ),
        }
        for subdiv, holidays in self.subdiv_school_holidays.items():
            self.assertHolidayName(name, holidays, subdiv_dates[subdiv])
            # Set nationwide for the 2020-2021 school year by the COVID-19 regulation.
            self.assertHolidayName(name, holidays, "2021-01-04", "2021-01-17")
            self.assertHolidayNameCount(name, 14, holidays, range(2018, 2029))
            # Announced about two years ahead, so later years have none yet.
            self.assertNoHolidayName(
                name, holidays, range(self.start_year, 2018), range(2029, self.end_year)
            )

    def test_school_spring_break(self):
        name = "Wiosenna przerwa świąteczna"
        self.assertNoHolidayName(name)
        dts = (
            "2018-03-29",
            "2018-04-03",
            "2020-04-09",
            "2020-04-14",
            "2026-04-02",
            "2026-04-07",
        )
        for holidays in self.subdiv_school_holidays.values():
            self.assertHolidayName(name, holidays, dts)
            self.assertNoHoliday(holidays, "2018-03-28", "2018-04-04")
            self.assertHolidayNameCount(name, 6, holidays, range(2018, self.end_year))
            self.assertNoHolidayName(name, holidays, range(self.start_year, 2018))

    def test_school_summer_break(self):
        name = "Ferie letnie"
        self.assertNoHolidayName(name)
        dts = (
            "2018-06-23",
            "2018-09-02",
            # Classes end on the Wednesday when Corpus Christi takes the Thursday.
            "2019-06-20",
            "2019-09-01",
            "2020-06-27",
            "2020-08-31",
            "2023-06-24",
            "2023-09-03",
            "2024-06-22",
            "2024-09-01",
            "2025-06-28",
            "2025-08-31",
            "2026-06-27",
            "2026-08-31",
        )
        no_dts = (
            "2018-06-22",
            "2018-09-03",
            "2019-06-19",
            "2019-09-02",
            "2020-09-01",
            "2023-09-04",
            "2024-09-02",
            "2025-09-01",
            "2026-09-01",
        )
        for holidays in self.subdiv_school_holidays.values():
            self.assertHolidayName(name, holidays, dts)
            self.assertNoHoliday(holidays, no_dts)
            self.assertHolidayName(name, holidays, range(2018, self.end_year))
            self.assertNoHolidayName(name, holidays, range(self.start_year, 2018))

    def test_school_christmas_break(self):
        name = "Zimowa przerwa świąteczna"
        self.assertNoHolidayName(name)
        dts = (
            "2018-12-23",
            "2018-12-31",
            # Dec 22 is part of the break when it falls on a Monday.
            "2025-12-22",
            "2025-12-31",
        )
        ten_day_years = {2025, 2031, 2036, 2042}
        for holidays in self.subdiv_school_holidays.values():
            self.assertHolidayName(name, holidays, dts)
            self.assertNoHoliday(holidays, "2018-12-22", "2019-01-01", "2025-12-21")
            self.assertHolidayNameCount(name, 10, holidays, ten_day_years)
            self.assertHolidayNameCount(
                name, 9, holidays, set(range(2018, self.end_year)) - ten_day_years
            )
            self.assertNoHolidayName(name, holidays, range(self.start_year, 2018))

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "Nowy Rok"),
            ("2025-01-06", "Święto Trzech Króli"),
            ("2025-04-20", "Niedziela Wielkanocna"),
            ("2025-04-21", "Poniedziałek Wielkanocny"),
            ("2025-05-01", "Święto Państwowe"),
            ("2025-05-03", "Święto Narodowe Trzeciego Maja"),
            ("2025-06-08", "Zielone Świątki"),
            ("2025-06-19", "Dzień Bożego Ciała"),
            ("2025-08-15", "Wniebowzięcie Najświętszej Marii Panny"),
            ("2025-11-01", "Uroczystość Wszystkich Świętych"),
            ("2025-11-11", "Narodowe Święto Niepodległości"),
            ("2025-12-24", "Wigilia Bożego Narodzenia"),
            ("2025-12-25", "Boże Narodzenie (pierwszy dzień)"),
            ("2025-12-26", "Boże Narodzenie (drugi dzień)"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2018-01-01", "Nowy Rok"),
            ("2018-01-06", "Święto Trzech Króli"),
            ("2018-04-01", "Niedziela Wielkanocna"),
            ("2018-04-02", "Poniedziałek Wielkanocny"),
            ("2018-05-01", "Święto Państwowe"),
            ("2018-05-03", "Święto Narodowe Trzeciego Maja"),
            ("2018-05-20", "Zielone Świątki"),
            ("2018-05-31", "Dzień Bożego Ciała"),
            ("2018-08-15", "Wniebowzięcie Najświętszej Marii Panny"),
            ("2018-11-01", "Uroczystość Wszystkich Świętych"),
            ("2018-11-11", "Narodowe Święto Niepodległości"),
            ("2018-11-12", "Narodowe Święto Niepodległości - 100-lecie"),
            ("2018-12-25", "Boże Narodzenie (pierwszy dzień)"),
            ("2018-12-26", "Boże Narodzenie (drugi dzień)"),
            categories=PUBLIC,
        )

    def test_l10n_de(self):
        self.assertLocalizedHolidays(
            "de",
            ("2018-01-01", "Neujahr"),
            ("2018-01-06", "Heilige Drei Könige"),
            ("2018-04-01", "Ostersonntag"),
            ("2018-04-02", "Ostermontag"),
            ("2018-05-01", "Nationalfeiertag"),
            ("2018-05-03", "Nationalfeiertag am 3. Mai"),
            ("2018-05-20", "Pfingsten"),
            ("2018-05-31", "Fronleichnam"),
            ("2018-08-15", "Mariä Himmelfahrt"),
            ("2018-11-01", "Allerheiligen"),
            ("2018-11-11", "Nationalfeiertag der Unabhängigkeit"),
            ("2018-11-12", "Nationalfeiertag der Unabhängigkeit - 100. Jahrestag"),
            ("2018-12-25", "Erster Weihnachtstag"),
            ("2018-12-26", "Zweiter Weihnachtstag"),
            categories=PUBLIC,
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2018-01-01", "New Year's Day"),
            ("2018-01-06", "Epiphany"),
            ("2018-04-01", "Easter Sunday"),
            ("2018-04-02", "Easter Monday"),
            ("2018-05-01", "National Day"),
            ("2018-05-03", "National Day of the Third of May"),
            ("2018-05-20", "Pentecost"),
            ("2018-05-31", "Corpus Christi"),
            ("2018-08-15", "Assumption Day"),
            ("2018-11-01", "All Saints' Day"),
            ("2018-11-11", "National Independence Day"),
            ("2018-11-12", "National Independence Day - 100th anniversary"),
            ("2018-12-25", "Christmas Day"),
            ("2018-12-26", "Second Day of Christmas"),
            categories=PUBLIC,
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2018-01-01", "नए साल का दिन"),
            ("2018-01-06", "एपिफेनी"),
            ("2018-04-01", "ईस्टर रविवार"),
            ("2018-04-02", "ईस्टर सोमवार"),
            ("2018-05-01", "राष्ट्रीय दिवस"),
            ("2018-05-03", "तीन मई का राष्ट्रीय दिवस"),
            ("2018-05-20", "पेंतेकोस्त"),
            ("2018-05-31", "कॉर्पस क्रिस्टी"),
            ("2018-08-15", "धन्य कुँवारी मरियम का स्वर्गारोहण"),
            ("2018-11-01", "सर्व संत दिवस"),
            ("2018-11-11", "राष्ट्रीय स्वतंत्रता दिवस"),
            ("2018-11-12", "राष्ट्रीय स्वतंत्रता दिवस - 100वीं वर्षगाँठ"),
            ("2018-12-25", "क्रिसमस दिवस"),
            ("2018-12-26", "क्रिसमस का दूसरा दिन"),
            categories=PUBLIC,
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2018-01-01", "Новий рік"),
            ("2018-01-06", "Богоявлення"),
            ("2018-04-01", "Великдень"),
            ("2018-04-02", "Великодній понеділок"),
            ("2018-05-01", "Національне свято"),
            ("2018-05-03", "Національне свято Третього Травня"),
            ("2018-05-20", "Пʼятидесятниця"),
            ("2018-05-31", "Свято Тіла і Крові Христових"),
            ("2018-08-15", "Внебовзяття Пресвятої Діви Марії"),
            ("2018-11-01", "День усіх святих"),
            ("2018-11-11", "День незалежності"),
            ("2018-11-12", "100-а річниця Дня незалежності"),
            ("2018-12-25", "Різдво Христове"),
            ("2018-12-26", "Другий день Різдва"),
            categories=PUBLIC,
        )

    def _assert_school_l10n(self, language, *expected):
        holidays = Poland(subdiv="02", years=2026, language=language, categories=SCHOOL)
        for dt, name in expected:
            self.assertHolidayName(name, holidays, dt)

    def test_l10n_default_school(self):
        self._assert_school_l10n(
            None,
            ("2026-02-02", "Ferie zimowe"),
            ("2026-04-02", "Wiosenna przerwa świąteczna"),
            ("2026-06-27", "Ferie letnie"),
            ("2026-12-23", "Zimowa przerwa świąteczna"),
        )

    def test_l10n_de_school(self):
        self._assert_school_l10n(
            "de",
            ("2026-02-02", "Winterferien"),
            ("2026-04-02", "Frühlingsferien"),
            ("2026-06-27", "Sommerferien"),
            ("2026-12-23", "Weihnachtsferien"),
        )

    def test_l10n_en_us_school(self):
        self._assert_school_l10n(
            "en_US",
            ("2026-02-02", "Winter Break"),
            ("2026-04-02", "Spring Break"),
            ("2026-06-27", "Summer Break"),
            ("2026-12-23", "Christmas Break"),
        )

    def test_l10n_hi_school(self):
        self._assert_school_l10n(
            "hi",
            ("2026-02-02", "शीतकालीन अवकाश"),
            ("2026-04-02", "वसंत अवकाश"),
            ("2026-06-27", "ग्रीष्मकालीन अवकाश"),
            ("2026-12-23", "क्रिसमस अवकाश"),
        )

    def test_l10n_uk_school(self):
        self._assert_school_l10n(
            "uk",
            ("2026-02-02", "Зимові канікули"),
            ("2026-04-02", "Весняні канікули"),
            ("2026-06-27", "Літні канікули"),
            ("2026-12-23", "Різдвяні канікули"),
        )
