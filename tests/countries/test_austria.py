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

from holidays.constants import BANK, PROTESTANT, PUBLIC, SCHOOL
from holidays.countries.austria import Austria
from tests.common import CommonCountryTests


class TestAustria(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Austria, with_subdiv_categories=True)

    def test_new_years_day(self):
        self.assertHolidayName("Neujahr", (f"{year}-01-01" for year in self.full_range))

    def test_epiphany(self):
        name = "Heilige Drei Könige"
        self.assertHolidayName(
            name,
            (
                f"{year}-01-06"
                for year in (*range(self.start_year, 1946), *range(1950, self.end_year))
            ),
        )
        self.assertNoHolidayName(name, range(1946, 1950))

    def test_good_friday(self):
        name = "Karfreitag"
        # PUBLIC.
        self.assertNoHolidayName(name)
        # BANK.
        self.assertBankHolidayName(
            name,
            "2020-04-10",
            "2021-04-02",
            "2022-04-15",
            "2023-04-07",
            "2024-03-29",
            "2025-04-18",
        )
        self.assertBankHolidayName(name, self.full_range)
        # PROTESTANT.
        self.assertProtestantHolidayName(
            name,
            "2013-03-29",
            "2014-04-18",
            "2015-04-03",
            "2016-03-25",
            "2017-04-14",
            "2018-03-30",
        )
        self.assertProtestantHolidayName(name, range(1956, 2019))
        self.assertNoProtestantHolidayName(
            name, range(self.start_year, 1956), range(2019, self.end_year)
        )

    def test_easter_monday(self):
        name = "Ostermontag"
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

    def test_labor_day(self):
        name = "Staatsfeiertag"
        self.assertHolidayName(name, (f"{year}-05-01" for year in range(1946, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1946))

    def test_ascension_day(self):
        name = "Christi Himmelfahrt"
        self.assertHolidayName(
            name,
            "2020-05-21",
            "2021-05-13",
            "2022-05-26",
            "2023-05-18",
            "2024-05-09",
            "2025-05-29",
        )
        self.assertHolidayName(name, self.full_range)

    def test_whit_monday(self):
        name = "Pfingstmontag"
        self.assertHolidayName(
            name,
            "2020-06-01",
            "2021-05-24",
            "2022-06-06",
            "2023-05-29",
            "2024-05-20",
            "2025-06-09",
        )
        self.assertHolidayName(name, self.full_range)

    def test_corpus_christi(self):
        name = "Fronleichnam"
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

    def test_saint_peter_and_pauls_day(self):
        name = "Peter und Paul"
        self.assertHolidayName(name, (f"{year}-06-29" for year in range(self.start_year, 1946)))
        self.assertNoHolidayName(name, range(1946, self.end_year))

    def test_assumption_day(self):
        self.assertHolidayName("Mariä Himmelfahrt", (f"{year}-08-15" for year in self.full_range))

    def test_national_day(self):
        name = "Nationalfeiertag"
        self.assertHolidayName(name, (f"{year}-10-26" for year in range(1967, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1967))

    def test_all_saints_day(self):
        self.assertHolidayName("Allerheiligen", (f"{year}-11-01" for year in self.full_range))

    def test_immaculate_conception(self):
        name = "Mariä Empfängnis"
        self.assertHolidayName(
            name,
            (
                f"{year}-12-08"
                for year in (*range(self.start_year, 1945), *range(1955, self.end_year))
            ),
        )
        self.assertNoHolidayName(name, range(1945, 1955))

    def test_christmas_eve(self):
        name = "Heiliger Abend"
        self.assertNoHolidayName(name)
        self.assertBankHolidayName(name, (f"{year}-12-24" for year in self.full_range))

    def test_christmas_day(self):
        self.assertHolidayName("Christtag", (f"{year}-12-25" for year in self.full_range))

    def test_saint_stephens_day(self):
        self.assertHolidayName("Stephanstag", (f"{year}-12-26" for year in self.full_range))

    def test_new_years_eve(self):
        name = "Silvester"
        self.assertNoHolidayName(name)
        self.assertBankHolidayName(name, (f"{year}-12-31" for year in self.full_range))

    def test_saint_martins_day(self):
        name = "Hl. Martin"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_bank_holidays.items():
            if subdiv == "1":
                self.assertHolidayName(
                    name, holidays, (f"{year}-11-11" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_saint_josephs_day(self):
        name = "Hl. Josef"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_bank_holidays.items():
            if subdiv in {"2", "6", "7", "8"}:
                self.assertHolidayName(
                    name, holidays, (f"{year}-03-19" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_1920_carinthian_plebiscite_anniversary(self):
        name = "Tag der Volksabstimmung"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_bank_holidays.items():
            if subdiv == "2":
                self.assertHolidayName(
                    name, holidays, (f"{year}-10-10" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_saint_leopolds_day(self):
        name = "Hl. Leopold"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_bank_holidays.items():
            if subdiv in {"3", "9"}:
                self.assertHolidayName(
                    name, holidays, (f"{year}-11-15" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_saint_florians_day(self):
        name = "Hl. Florian"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_bank_holidays.items():
            if subdiv == "4":
                self.assertHolidayName(
                    name, holidays, (f"{year}-05-04" for year in range(2004, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 2004))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_saint_ruperts_day(self):
        name = "Hl. Rupert"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_bank_holidays.items():
            if subdiv == "5":
                self.assertHolidayName(
                    name, holidays, (f"{year}-09-24" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_2021(self):
        self.assertHolidaysInYear(
            2021,
            ("2021-01-01", "Neujahr"),
            ("2021-01-06", "Heilige Drei Könige"),
            ("2021-04-05", "Ostermontag"),
            ("2021-05-01", "Staatsfeiertag"),
            ("2021-05-13", "Christi Himmelfahrt"),
            ("2021-05-24", "Pfingstmontag"),
            ("2021-06-03", "Fronleichnam"),
            ("2021-08-15", "Mariä Himmelfahrt"),
            ("2021-10-26", "Nationalfeiertag"),
            ("2021-11-01", "Allerheiligen"),
            ("2021-12-08", "Mariä Empfängnis"),
            ("2021-12-25", "Christtag"),
            ("2021-12-26", "Stephanstag"),
        )

    def test_bank_2021(self):
        self.assertBankHolidaysInYear(
            2021,
            ("2021-04-02", "Karfreitag"),
            ("2021-12-24", "Heiliger Abend"),
            ("2021-12-31", "Silvester"),
        )

    def test_school_autumn_break(self):
        name = "Herbstferien"
        self.assertNoHolidayName(name)
        dts = (
            "2021-10-27",
            "2021-10-31",
            "2024-10-27",
            "2024-10-31",
            "2026-10-27",
            "2026-10-31",
        )
        for holidays in self.subdiv_school_holidays.values():
            self.assertHolidayName(name, holidays, dts)
            self.assertNoHoliday(holidays, "2021-10-26", "2021-11-01")
            self.assertHolidayName(name, holidays, range(2021, self.end_year))
            self.assertNoHolidayName(name, holidays, range(self.start_year, 2021))
            self.assertHolidayNameCount(name, 5, holidays, range(2021, self.end_year))

    def test_school_christmas_break(self):
        name = "Weihnachtsferien"
        self.assertNoHolidayName(name)
        dts = (
            "2021-12-24",
            "2021-12-31",
            "2022-01-01",
            "2022-01-06",
            # Dec 23 is part of the break when it falls on a Monday.
            "2024-12-23",
        )
        for holidays in self.subdiv_school_holidays.values():
            self.assertHolidayName(name, holidays, dts)
            self.assertNoHoliday(holidays, "2021-12-23", "2022-01-07", "2024-12-22")
            self.assertHolidayName(name, holidays, range(2021, self.end_year))
            self.assertNoHolidayName(name, holidays, range(self.start_year, 2021))
            for year in range(2021, self.end_year):
                self.assertHolidayNameCount(
                    name, 15 if year in {2024, 2030, 2041, 2047} else 14, holidays, year
                )

    def test_school_semester_break(self):
        name = "Semesterferien"
        self.assertNoHolidayName(name)
        # The week assigned to each Bundesland by § 2 Abs. 2 Z 1 lit. b, including the
        # BGBl. II Nr. 25/2021 move of 2021 (Oberösterreich, Steiermark) and the
        # § 2 Abs. 2a moves of 2024 (Vorarlberg) and 2027 (Salzburg, Tirol, Vorarlberg).
        subdiv_dates = {
            "1": (
                "2024-02-12",
                "2024-02-17",
                "2026-02-09",
                "2026-02-14",
                "2027-02-08",
                "2027-02-13",
            ),
            "2": (
                "2024-02-12",
                "2024-02-17",
                "2026-02-09",
                "2026-02-14",
                "2027-02-08",
                "2027-02-13",
            ),
            "3": (
                "2024-02-05",
                "2024-02-10",
                "2026-02-02",
                "2026-02-07",
                "2027-02-01",
                "2027-02-06",
            ),
            "4": (
                "2021-02-08",
                "2021-02-13",
                "2024-02-19",
                "2024-02-24",
                "2026-02-16",
                "2026-02-21",
                "2027-02-15",
                "2027-02-20",
            ),
            "5": (
                "2024-02-12",
                "2024-02-17",
                "2026-02-09",
                "2026-02-14",
                "2027-02-15",
                "2027-02-20",
            ),
            "6": (
                "2021-02-08",
                "2021-02-13",
                "2024-02-19",
                "2024-02-24",
                "2026-02-16",
                "2026-02-21",
                "2027-02-15",
                "2027-02-20",
            ),
            "7": (
                "2024-02-12",
                "2024-02-17",
                "2026-02-09",
                "2026-02-14",
                "2027-02-15",
                "2027-02-20",
            ),
            "8": (
                "2024-02-05",
                "2024-02-10",
                "2026-02-09",
                "2026-02-14",
                "2027-02-15",
                "2027-02-20",
            ),
            "9": (
                "2024-02-05",
                "2024-02-10",
                "2026-02-02",
                "2026-02-07",
                "2027-02-01",
                "2027-02-06",
            ),
        }
        for subdiv, holidays in self.subdiv_school_holidays.items():
            self.assertHolidayName(name, holidays, subdiv_dates[subdiv])
            self.assertHolidayName(name, holidays, range(2021, self.end_year))
            self.assertNoHolidayName(name, holidays, range(self.start_year, 2021))
            self.assertHolidayNameCount(name, 6, holidays, range(2021, self.end_year))
            if subdiv in {"4", "6"}:
                self.assertNoHoliday(holidays, "2021-02-15")

    def test_school_easter_break(self):
        name = "Osterferien"
        self.assertNoHolidayName(name)
        dts = (
            "2021-03-27",
            "2021-04-05",
            "2024-03-23",
            "2024-04-01",
            "2027-03-20",
            "2027-03-29",
        )
        for holidays in self.subdiv_school_holidays.values():
            self.assertHolidayName(name, holidays, dts)
            self.assertNoHoliday(holidays, "2021-03-26", "2021-04-06")
            self.assertHolidayName(name, holidays, range(2021, self.end_year))
            self.assertNoHolidayName(name, holidays, range(self.start_year, 2021))
            self.assertHolidayNameCount(name, 10, holidays, range(2021, self.end_year))

    def test_school_whit_break(self):
        name = "Pfingstferien"
        self.assertNoHolidayName(name)
        dts = (
            "2021-05-22",
            "2021-05-24",
            "2024-05-18",
            "2024-05-20",
            "2027-05-15",
            "2027-05-17",
        )
        for holidays in self.subdiv_school_holidays.values():
            self.assertHolidayName(name, holidays, dts)
            self.assertNoHoliday(holidays, "2021-05-21", "2021-05-25")
            self.assertHolidayName(name, holidays, range(2021, self.end_year))
            self.assertNoHolidayName(name, holidays, range(self.start_year, 2021))
            self.assertHolidayNameCount(name, 3, holidays, range(2021, self.end_year))

    def test_school_summer_break(self):
        name = "Hauptferien"
        self.assertNoHolidayName(name)
        # Burgenland, Niederösterreich and Wien start the school year a week before the rest.
        subdiv_dates = {
            "1": (
                "2021-07-03",
                "2021-09-05",
                "2025-06-28",
                "2025-08-31",
            ),
            "2": (
                "2021-07-10",
                "2021-09-12",
                "2025-07-05",
                "2025-09-07",
            ),
            "3": (
                "2021-07-03",
                "2021-09-05",
                "2025-06-28",
                "2025-08-31",
            ),
            "4": (
                "2021-07-10",
                "2021-09-12",
                "2025-07-05",
                "2025-09-07",
            ),
            "5": (
                "2021-07-10",
                "2021-09-12",
                "2025-07-05",
                "2025-09-07",
            ),
            "6": (
                "2021-07-10",
                "2021-09-12",
                "2025-07-05",
                "2025-09-07",
            ),
            "7": (
                "2021-07-10",
                "2021-09-12",
                "2025-07-05",
                "2025-09-07",
            ),
            "8": (
                "2021-07-10",
                "2021-09-12",
                "2025-07-05",
                "2025-09-07",
            ),
            "9": (
                "2021-07-03",
                "2021-09-05",
                "2025-06-28",
                "2025-08-31",
            ),
        }
        for subdiv, holidays in self.subdiv_school_holidays.items():
            self.assertHolidayName(name, holidays, subdiv_dates[subdiv])
            self.assertNoHoliday(
                holidays, "2021-07-02" if subdiv in {"1", "3", "9"} else "2021-07-09"
            )
            self.assertHolidayName(name, holidays, range(2021, self.end_year))
            self.assertNoHolidayName(name, holidays, range(self.start_year, 2021))
            # The school year start follows the break start by a fixed number of weeks.
            self.assertHolidayNameCount(name, 65, holidays, range(2021, self.end_year))

    def test_school_holidays_require_subdivision(self):
        self.assertNoSchoolHolidays(self.test_class(categories=SCHOOL, years=2026))

    def test_l10n_school(self):
        # Wien: the 1st February week and the earlier Hauptferien.
        dts = (
            "2026-02-02",
            "2026-03-28",
            "2026-05-23",
            "2026-07-04",
            "2026-10-27",
            "2026-12-24",
        )
        for language, names in (
            (
                "de",
                (
                    "Semesterferien",
                    "Osterferien",
                    "Pfingstferien",
                    "Hauptferien",
                    "Herbstferien",
                    "Weihnachtsferien",
                ),
            ),
            (
                "en_US",
                (
                    "Semester Break",
                    "Easter Break",
                    "Whit Break",
                    "Summer Break",
                    "Autumn Break",
                    "Christmas Break",
                ),
            ),
            (
                "ru",
                (
                    "Семестровые каникулы",
                    "Пасхальные каникулы",
                    "Каникулы на Троицу",
                    "Летние каникулы",
                    "Осенние каникулы",
                    "Рождественские каникулы",
                ),
            ),
            (
                "th",
                (
                    "ปิดเทอมภาคเรียน",
                    "ปิดเทอมอีสเตอร์",
                    "ปิดเทอมเพ็นเทคอสต์",
                    "ปิดเทอมฤดูร้อน",
                    "ปิดเทอมฤดูใบไม้ร่วง",
                    "ปิดเทอมคริสต์มาส",
                ),
            ),
            (
                "uk",
                (
                    "Семестрові канікули",
                    "Великодні канікули",
                    "Канікули на Трійцю",
                    "Літні канікули",
                    "Осінні канікули",
                    "Різдвяні канікули",
                ),
            ),
        ):
            holidays = self.test_class(
                subdiv="9", categories=SCHOOL, years=2026, language=language
            )
            for dt, name in zip(dts, names):
                self.assertEqual(name, holidays[dt], (language, dt))

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2022-01-01", "Neujahr"),
            ("2022-01-06", "Heilige Drei Könige"),
            ("2022-03-19", "Hl. Josef"),
            ("2022-04-15", "Karfreitag"),
            ("2022-04-18", "Ostermontag"),
            ("2022-05-01", "Staatsfeiertag"),
            ("2022-05-04", "Hl. Florian"),
            ("2022-05-26", "Christi Himmelfahrt"),
            ("2022-06-06", "Pfingstmontag"),
            ("2022-06-16", "Fronleichnam"),
            ("2022-08-15", "Mariä Himmelfahrt"),
            ("2022-09-24", "Hl. Rupert"),
            ("2022-10-10", "Tag der Volksabstimmung"),
            ("2022-10-26", "Nationalfeiertag"),
            ("2022-11-01", "Allerheiligen"),
            ("2022-11-11", "Hl. Martin"),
            ("2022-11-15", "Hl. Leopold"),
            ("2022-12-08", "Mariä Empfängnis"),
            ("2022-12-24", "Heiliger Abend"),
            ("2022-12-25", "Christtag"),
            ("2022-12-26", "Stephanstag"),
            ("2022-12-31", "Silvester"),
            categories=(BANK, PROTESTANT, PUBLIC),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2022-01-01", "New Year's Day"),
            ("2022-01-06", "Epiphany"),
            ("2022-03-19", "Saint Joseph's Day"),
            ("2022-04-15", "Good Friday"),
            ("2022-04-18", "Easter Monday"),
            ("2022-05-01", "Labor Day"),
            ("2022-05-04", "Saint Florian's Day"),
            ("2022-05-26", "Ascension Day"),
            ("2022-06-06", "Pentecost Monday"),
            ("2022-06-16", "Corpus Christi"),
            ("2022-08-15", "Assumption Day"),
            ("2022-09-24", "Saint Rupert's Day"),
            ("2022-10-10", "1920 Carinthian plebiscite"),
            ("2022-10-26", "National Day"),
            ("2022-11-01", "All Saints' Day"),
            ("2022-11-11", "Saint Martin's Day"),
            ("2022-11-15", "Saint Leopold's Day"),
            ("2022-12-08", "Immaculate Conception"),
            ("2022-12-24", "Christmas Eve"),
            ("2022-12-25", "Christmas Day"),
            ("2022-12-26", "Saint Stephen's Day"),
            ("2022-12-31", "New Year's Eve"),
            categories=(BANK, PROTESTANT, PUBLIC),
        )

    def test_l10n_ru(self):
        self.assertLocalizedHolidays(
            "ru",
            ("2022-01-01", "Новый год"),
            ("2022-01-06", "Праздник трёх волхвов"),
            ("2022-03-19", "День святого Иосифа"),
            ("2022-04-15", "Страстная пятница"),
            ("2022-04-18", "Пасхальный понедельник"),
            ("2022-05-01", "День труда"),
            ("2022-05-04", "День святого Флориана"),
            ("2022-05-26", "Вознесение Господне"),
            ("2022-06-06", "Понедельник после Троицы"),
            ("2022-06-16", "Праздник Тела и Крови Христовых"),
            ("2022-08-15", "Вознесение Девы Марии"),
            ("2022-09-24", "День святого Руперта"),
            ("2022-10-10", "Годовщина плебисцита 1920 года в Каринтии"),
            ("2022-10-26", "Национальный праздник"),
            ("2022-11-01", "День всех святых"),
            ("2022-11-11", "День святого Мартина"),
            ("2022-11-15", "День святого Леопольда"),
            ("2022-12-08", "Непорочное зачатие Девы Марии"),
            ("2022-12-24", "Рождественский сочельник"),
            ("2022-12-25", "Рождество Христово"),
            ("2022-12-26", "День святого Стефана"),
            ("2022-12-31", "Канун Нового года"),
            categories=(BANK, PROTESTANT, PUBLIC),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2022-01-01", "วันขึ้นปีใหม่"),
            ("2022-01-06", "วันสมโภชพระคริสต์แสดงองค์"),
            ("2022-03-19", "วันสมโภชนักบุญโยเซฟ"),
            ("2022-04-15", "วันศุกร์ประเสริฐ"),
            ("2022-04-18", "วันจันทร์อีสเตอร์"),
            ("2022-05-01", "วันแรงงาน"),
            ("2022-05-04", "วันสมโภชนักบุญฟลอเรียน"),
            ("2022-05-26", "วันสมโภชพระเยซูเจ้าเสด็จขึ้นสวรรค์"),
            ("2022-06-06", "วันจันทร์หลังวันสมโภชพระจิตเจ้า"),
            ("2022-06-16", "วันสมโภชพระคริสตวรกาย"),
            ("2022-08-15", "วันสมโภชแม่พระรับเกียรติยกขึ้นสวรรค์"),
            ("2022-09-24", "วันสมโภชนักบุญรูเพิร์ตแห่งซาลซ์บูร์ก"),
            ("2022-10-10", "วันครบรอบการลงประชามติคารินเทีย"),
            ("2022-10-26", "วันชาติออสเตรีย"),
            ("2022-11-01", "วันสมโภชนักบุญทั้งหลาย"),
            ("2022-11-11", "วันสมโภชนักบุญมาร์ติน"),
            ("2022-11-15", "วันสมโภชนักบุญลีโอโพลด์"),
            ("2022-12-08", "วันสมโภชแม่พระผู้ปฏิสนธินิรมล"),
            ("2022-12-24", "วันคริสต์มาสอีฟ"),
            ("2022-12-25", "วันคริสต์มาส"),
            ("2022-12-26", "วันสมโภชนักบุญสเตเฟน"),
            ("2022-12-31", "วันสิ้นปี"),
            categories=(BANK, PROTESTANT, PUBLIC),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2022-01-01", "Новий рік"),
            ("2022-01-06", "Богоявлення"),
            ("2022-03-19", "День Святого Йосипа"),
            ("2022-04-15", "Страсна пʼятниця"),
            ("2022-04-18", "Великодній понеділок"),
            ("2022-05-01", "День праці"),
            ("2022-05-04", "День Святого Флоріана"),
            ("2022-05-26", "Вознесіння Господнє"),
            ("2022-06-06", "Другий день Пʼятидесятниці"),
            ("2022-06-16", "Свято Тіла і Крові Христових"),
            ("2022-08-15", "Внебовзяття Пресвятої Діви Марії"),
            ("2022-09-24", "День Святого Руперта"),
            ("2022-10-10", "Річниця референдуму 1920 року в Карінтії"),
            ("2022-10-26", "Національне свято"),
            ("2022-11-01", "День усіх святих"),
            ("2022-11-11", "День Святого Мартина"),
            ("2022-11-15", "День Святого Леопольда"),
            ("2022-12-08", "Непорочне зачаття Діви Марії"),
            ("2022-12-24", "Святий вечір"),
            ("2022-12-25", "Різдво Христове"),
            ("2022-12-26", "День Святого Стефана"),
            ("2022-12-31", "Переддень Нового року"),
            categories=(BANK, PROTESTANT, PUBLIC),
        )
