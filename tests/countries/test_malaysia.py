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

from holidays.countries.malaysia import Malaysia
from tests.common import CommonCountryTests


class TestMalaysia(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Malaysia, with_subdiv_special_flags=True)

    def test_2023(self):
        rows = (
            ("2023-01-01", (0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1)),
            ("2023-01-02", (0, 0, 0, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1)),
            ("2023-01-14", (0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
            ("2023-01-22", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)),
            ("2023-01-23", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)),
            ("2023-01-24", (0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1)),
            ("2023-02-01", (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1)),
            ("2023-02-05", (1, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1)),
            ("2023-02-06", (0, 0, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1)),
            ("2023-02-18", (0, 1, 0, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0)),
            ("2023-02-19", (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0)),
            ("2023-03-04", (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0)),
            ("2023-03-05", (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0)),
            ("2023-03-23", (1, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
            ("2023-04-07", (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0)),
            ("2023-04-08", (0, 0, 1, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1)),
            ("2023-04-09", (0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0)),
            ("2023-04-15", (0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
            ("2023-04-21", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)),
            ("2023-04-22", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)),
            ("2023-04-23", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)),
            ("2023-04-24", (0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)),
            ("2023-04-26", (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0)),
            ("2023-05-01", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)),
            ("2023-05-04", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)),
            ("2023-05-17", (0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0)),
            ("2023-05-22", (0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
            ("2023-05-30", (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0)),
            ("2023-05-31", (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0)),
            ("2023-06-01", (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0)),
            ("2023-06-02", (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0)),
            ("2023-06-05", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)),
            ("2023-06-18", (0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
            ("2023-06-28", (0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0)),
            ("2023-06-29", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)),
            ("2023-06-30", (0, 1, 1, 0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0)),
            ("2023-07-02", (0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
            ("2023-07-07", (0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
            ("2023-07-08", (0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
            ("2023-07-19", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)),
            ("2023-07-22", (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0)),
            ("2023-07-30", (0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
            ("2023-07-31", (0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
            ("2023-08-23", (1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
            ("2023-08-24", (0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
            ("2023-08-31", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)),
            ("2023-09-16", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)),
            ("2023-09-17", (0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0)),
            ("2023-09-28", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)),
            ("2023-09-29", (0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
            ("2023-09-30", (0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
            ("2023-10-07", (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0)),
            ("2023-10-14", (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0)),
            ("2023-11-03", (0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0)),
            ("2023-11-12", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 1, 1, 1)),
            ("2023-11-13", (0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 1, 1)),
            ("2023-12-11", (0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0)),
            ("2023-12-24", (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0)),
            ("2023-12-25", (1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1)),
        )

        for col, subdiv in enumerate(Malaysia.subdivisions):
            subdiv_holidays = self.subdiv_holidays[subdiv]
            for dt, is_holiday in rows:
                self.assertEqual(dt in subdiv_holidays, is_holiday[col])

    def test_special_holidays(self):
        self.assertHoliday(
            "1999-11-29",
            "2017-04-24",
            "2017-09-04",
            "2018-05-09",
            "2019-07-30",
            "2022-11-18",
            "2022-11-19",
            "2022-11-28",
            "2023-04-21",
            "2025-09-15",
            "2026-03-20",
        )

    def test_special_subdiv_holidays(self):
        for subdiv in ("01", "02", "03", "11"):
            self.assertHoliday(
                self.subdiv_holidays[subdiv],
                "2018-05-10",
                "2018-05-13",
                "2022-05-04",
            )
            self.assertNoNonObservedHoliday(
                self.subdiv_holidays_non_observed[subdiv],
                "2022-05-04",
            )

        self.assertSubdiv02Holiday("2022-01-18")

        for subdiv in ("04", "05", "06", "07", "08", "09", "10", "14", "15", "16"):
            self.assertHoliday(self.subdiv_holidays[subdiv], "2018-05-10", "2018-05-11")

        self.assertSubdiv04Holiday("2024-08-26")

        for subdiv in ("04", "05", "06", "07", "08", "09", "10", "11", "12", "14", "15", "16"):
            self.assertHoliday(self.subdiv_holidays[subdiv], "2007-01-02")
            self.assertNoNonObservedHoliday(
                self.subdiv_holidays_non_observed[subdiv],
                "2007-01-02",
            )

        self.assertSubdiv10Holiday("2026-10-25", "2026-10-26")
        self.assertNoSubdiv10NonObservedHoliday("2026-10-26")

        self.assertSubdiv13Holiday("2018-05-17", "2018-05-18", "2026-06-04")
        self.assertNoSubdiv13NonObservedHoliday("2026-06-04")

        for subdiv in ("14", "15", "16"):
            self.assertHoliday(self.subdiv_holidays[subdiv], "2021-12-03")

    def test_new_years_day(self):
        name = "Tahun Baharu"
        self.assertNoHolidayName(name)
        start_years = {
            "14": 1974,
            "15": 1985,
            "16": 2001,
        }
        for subdiv, holidays in self.subdiv_holidays.items():
            match subdiv:
                case "04" | "05" | "06" | "07" | "08" | "10" | "12" | "13":
                    self.assertHolidayName(
                        name, holidays, (f"{year}-01-01" for year in self.full_range)
                    )
                case "14" | "15" | "16":
                    start_year = start_years[subdiv]
                    self.assertHolidayName(
                        name,
                        holidays,
                        (f"{year}-01-01" for year in range(start_year, self.end_year)),
                    )
                    self.assertNoHolidayName(name, holidays, range(self.start_year, start_year))
                case _:
                    self.assertNoHolidayName(name, holidays)

    def test_federal_territory_day(self):
        name = "Hari Wilayah Persekutuan"
        self.assertNoHolidayName(name)
        start_years = {
            "14": 1974,
            "15": 2006,
            "16": 2001,
        }
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv in {"14", "15", "16"}:
                start_year = start_years[subdiv]
                self.assertHolidayName(
                    name,
                    holidays,
                    "2014-02-03",
                    (
                        f"{year}-02-01"
                        for year in (*range(start_year, 2014), *range(2015, self.end_year))
                    ),
                )
                self.assertNoHolidayName(name, holidays, "2014-02-01")
                self.assertNoHolidayName(name, holidays, range(self.start_year, start_year))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_labor_day(self):
        name = "Hari Pekerja"
        self.assertHolidayName(name, (f"{year}-05-01" for year in range(1973, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1973))

    def test_good_friday(self):
        name = "Good Friday"
        self.assertNoHolidayName(name)
        dts_1 = (
            "2000-04-21",
            "2001-04-13",
            "2002-03-29",
            "2003-04-18",
            "2004-04-09",
            "2005-03-25",
        )
        dts_2 = (
            "2020-04-10",
            "2021-04-02",
            "2022-04-15",
            "2023-04-07",
            "2024-03-29",
            "2025-04-18",
        )
        for subdiv, holidays in self.subdiv_holidays.items():
            match subdiv:
                case "12" | "13":
                    self.assertHolidayName(name, holidays, dts_1, dts_2)
                    self.assertHolidayName(name, holidays, self.full_range)
                case "15":
                    self.assertHolidayName(name, holidays, dts_1)
                    self.assertHolidayName(name, holidays, range(1985, 2006))
                    self.assertNoHolidayName(
                        name, holidays, range(self.start_year, 1985), range(2006, self.end_year)
                    )
                case _:
                    self.assertNoHolidayName(name, holidays)

    def test_pesta_kaamatan(self):
        name = "Pesta Kaamatan"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            match subdiv:
                case "12":
                    self.assertHolidayName(
                        name,
                        holidays,
                        (f"{year}-05-30" for year in self.full_range),
                        (f"{year}-05-31" for year in self.full_range),
                    )
                case "15":
                    self.assertHolidayName(
                        name,
                        holidays,
                        (f"{year}-05-30" for year in range(1985, self.end_year)),
                        (f"{year}-05-31" for year in range(1985, self.end_year)),
                    )
                    self.assertNoHolidayName(name, holidays, range(self.start_year, 1985))
                case _:
                    self.assertNoHolidayName(name, holidays)

    def test_yang_di_pertuan_agong_birthday(self):
        name = "Hari Keputeraan Rasmi Seri Paduka Baginda Yang di-Pertuan Agong"
        self.assertHolidayName(
            name,
            "2020-06-08",
            "2021-06-07",
            "2022-06-06",
            "2023-06-05",
            "2024-06-03",
            "2025-06-02",
        )
        self.assertHolidayName(name, self.full_range)

    def test_malaysia_day(self):
        name = "Hari Malaysia"
        self.assertHolidayName(name, (f"{year}-09-16" for year in range(2010, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2010))

    def test_diwali(self):
        name = "Hari Deepavali"
        self.assertNoHolidayName(name)
        dts = (
            "2020-11-14",
            "2021-11-04",
            "2022-10-24",
            "2023-11-12",
            "2024-10-31",
            "2025-10-20",
        )
        for subdiv, holidays in self.subdiv_holidays.items():
            match subdiv:
                case "13":
                    self.assertNoHolidayName(name, holidays)
                case "15":
                    self.assertHolidayName(name, holidays, dts)
                    self.assertHolidayName(name, holidays, range(2013, self.end_year))
                    self.assertNoHolidayName(name, holidays, range(self.start_year, 2013))
                case _:
                    self.assertHolidayName(name, holidays, dts)

    def test_thaipusam(self):
        name = "Hari Thaipusam"
        self.assertNoHolidayName(name)
        dts = (
            "2020-02-08",
            "2021-01-28",
            "2022-01-18",
            "2023-02-05",
            "2024-01-25",
            "2025-02-11",
        )
        for subdiv, holidays in self.subdiv_holidays.items():
            match subdiv:
                case "01" | "05" | "07" | "08" | "10":
                    self.assertHolidayName(name, holidays, dts)
                    self.assertHolidayName(name, holidays, self.full_range)
                case "02":
                    self.assertHolidayName(name, holidays, "2022-01-18")
                    self.assertNoHolidayName(
                        name, holidays, range(self.start_year, 2022), range(2023, self.end_year)
                    )
                case "14":
                    self.assertHolidayName(name, holidays, dts)
                    self.assertHolidayName(name, holidays, range(1974, self.end_year))
                    self.assertNoHolidayName(name, holidays, range(self.start_year, 1974))
                case "16":
                    self.assertHolidayName(name, holidays, dts)
                    self.assertHolidayName(name, holidays, range(2001, self.end_year))
                    self.assertNoHolidayName(name, holidays, range(self.start_year, 2001))
                case _:
                    self.assertNoHolidayName(name, holidays)

    def test_islamic_new_year(self):
        name = "Awal Muharam"
        self.assertHolidayName(
            name,
            "2020-08-20",
            "2021-08-10",
            "2022-07-30",
            "2023-07-19",
            "2024-07-07",
            "2025-06-27",
        )
        self.assertIslamicNoEstimatedHolidayName(name, range(1995, self.end_year))
        self.assertNoIslamicNoEstimatedHolidayName(name, range(self.start_year, 1995))

    def test_prophets_birthday(self):
        name = "Hari Keputeraan Nabi Muhammad S.A.W."
        self.assertHolidayName(
            name,
            "2020-10-29",
            "2021-10-19",
            "2022-10-10",
            "2023-09-28",
            "2024-09-16",
            "2025-09-05",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_eid_al_fitr(self):
        name = "Hari Raya Puasa"
        self.assertHolidayName(
            name,
            "2020-05-24",
            "2021-05-13",
            "2022-05-02",
            "2023-04-22",
            "2024-04-10",
            "2025-03-31",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_eid_al_fitr_second_day(self):
        name = "Hari Raya Puasa (Hari Kedua)"
        self.assertHolidayName(
            name,
            "2020-05-25",
            "2021-05-14",
            "2022-05-03",
            "2023-04-23",
            "2024-04-11",
            "2025-04-01",
        )
        self.assertIslamicNoEstimatedNonObservedHolidayName(name, self.full_range)

    def test_eid_al_adha(self):
        name = "Hari Raya Qurban"
        self.assertHolidayName(
            name,
            "2020-07-31",
            "2021-07-20",
            "2022-07-10",
            "2023-06-29",
            "2024-06-17",
            "2025-06-07",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_isra_and_miraj(self):
        name = "Israk dan Mikraj"
        self.assertNoHolidayName(name)
        dt_1 = (
            "2015-05-16",
            "2016-05-05",
            "2017-04-24",
            "2018-04-14",
            "2019-04-03",
        )
        dt_2 = (
            "2020-03-22",
            "2021-03-11",
            "2022-03-01",
            "2023-02-18",
            "2024-02-08",
            "2025-01-27",
        )
        for subdiv, holidays in self.subdiv_islamic_no_estimated_holidays.items():
            match subdiv:
                case "02" | "05" | "09":
                    self.assertHolidayName(name, holidays, dt_1, dt_2)
                    self.assertHolidayName(name, holidays, self.full_range)
                case "11":
                    self.assertHolidayName(name, holidays, dt_2)
                    self.assertHolidayName(name, holidays, range(2020, self.end_year))
                    self.assertNoHolidayName(name, holidays, range(self.start_year, 2020))
                case _:
                    self.assertNoHolidayName(name, holidays)

    def test_beginning_of_ramadan(self):
        name = "Awal Ramadan"
        self.assertNoHolidayName(name)
        dts_1 = (
            "2020-04-24",
            "2021-04-13",
            "2022-04-03",
            "2023-03-23",
            "2024-03-12",
        )
        dts_2 = ("2025-03-02",)
        for subdiv, holidays in self.subdiv_islamic_no_estimated_holidays.items():
            match subdiv:
                case "01" | "02":
                    self.assertHolidayName(name, holidays, dts_1, dts_2)
                    self.assertHolidayName(name, holidays, self.full_range)
                case "04":
                    self.assertHolidayName(name, holidays, dts_1)
                    self.assertHolidayName(name, holidays, range(self.start_year, 2025))
                    self.assertNoHolidayName(name, holidays, range(2025, self.end_year))
                case _:
                    self.assertNoHolidayName(name, holidays)

    def test_eid_al_fitr_third_day(self):
        name = "Hari Raya Puasa (Hari Ketiga)"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_islamic_no_estimated_holidays.items():
            if subdiv == "04":
                self.assertHolidayName(name, holidays, "2025-04-02")
                self.assertHolidayName(name, holidays, range(2025, self.end_year))
                self.assertNoHolidayName(name, holidays, range(self.start_year, 2025))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_nuzul_al_quran_day(self):
        name = "Hari Nuzul Al-Quran"
        self.assertNoHolidayName(name)
        dts = (
            "2020-05-10",
            "2021-04-29",
            "2022-04-19",
            "2023-04-08",
            "2024-03-28",
            "2025-03-18",
        )
        for subdiv, holidays in self.subdiv_islamic_no_estimated_holidays.items():
            match subdiv:
                case "03" | "06" | "07" | "08" | "09" | "10" | "11":
                    self.assertHolidayName(name, holidays, dts)
                    self.assertHolidayName(name, holidays, self.full_range)
                case "14" | "15" | "16":
                    self.assertHolidayName(name, holidays, dts)
                    self.assertHolidayName(name, holidays, range(2014, self.end_year))
                    self.assertNoHolidayName(name, holidays, range(self.start_year, 2014))
                case _:
                    self.assertNoHolidayName(name, holidays)

    def test_arafat_day(self):
        name = "Hari Arafah"
        self.assertNoHolidayName(name)
        dts_1 = (
            "2020-07-30",
            "2021-07-19",
            "2022-07-09",
        )
        dts_2 = (
            "2023-06-28",
            "2024-06-16",
            "2025-06-06",
            # Eid al-Adha falls on 2072-01-01.
            "2071-12-31",
        )
        for subdiv, holidays in self.subdiv_islamic_no_estimated_holidays.items():
            match subdiv:
                case "03":
                    self.assertHolidayName(name, holidays, dts_2)
                    self.assertHolidayName(name, holidays, range(2023, self.end_year))
                    self.assertNoHolidayName(name, holidays, range(self.start_year, 2023))
                case "11":
                    self.assertHolidayName(name, holidays, dts_1, dts_2)
                    self.assertHolidayName(name, holidays, self.full_range)
                case _:
                    self.assertNoHolidayName(name, holidays)

    def test_eid_al_adha_second_day(self):
        name = "Hari Raya Qurban (Hari Kedua)"
        self.assertNoHolidayName(name)
        dts = (
            "2020-08-01",
            "2021-07-21",
            "2022-07-11",
            "2023-06-30",
            "2024-06-18",
            "2025-06-08",
        )
        for subdiv, holidays in self.subdiv_islamic_no_estimated_holidays.items():
            if subdiv in {"02", "03", "09", "11"}:
                self.assertHolidayName(name, holidays, dts)
                self.assertHolidayName(name, holidays, self.full_range)
            else:
                self.assertNoHolidayName(name, holidays)

    def test_observed(self):
        dts = (
            "2012-02-06",
            "2012-08-21",
            "2012-09-17",
            "2013-02-12",
            "2014-09-01",
            "2014-10-06",
            "2015-05-04",
            "2016-05-02",
            "2016-12-26",
            "2017-01-30",
            "2017-06-27",
            "2018-09-10",
            "2018-09-17",
            "2019-05-20",
            "2019-08-12",
            "2020-01-27",
            "2020-05-26",
            "2022-05-04",
            "2022-05-16",
            "2022-07-11",
            "2022-12-26",
            "2023-01-24",
            "2023-04-24",
            "2024-02-12",
            "2024-07-08",
            "2025-09-01",
        )
        self.assertHoliday(dts)
        self.assertNoNonObservedHoliday(dts)

    def test_birthday_of_sultan_of_johor(self):
        name = "Hari Keputeraan Sultan Johor"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "01":
                self.assertHolidayName(
                    name, holidays, (f"{year}-03-23" for year in range(2015, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 2015))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_sultan_of_johor_hol(self):
        name = "Hari Hol Almarhum Sultan Iskandar"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_islamic_no_estimated_holidays.items():
            if subdiv == "01":
                self.assertHolidayName(
                    name,
                    holidays,
                    "2020-09-24",
                    "2021-09-13",
                    "2022-09-03",
                    "2023-08-23",
                    "2024-08-11",
                    "2025-07-31",
                )
                self.assertHolidayName(name, holidays, range(2011, self.end_year))
                self.assertNoHolidayName(name, holidays, range(self.start_year, 2011))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_birthday_of_sultan_of_kedah(self):
        name = "Hari Keputeraan Sultan Kedah"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "02":
                self.assertHolidayName(
                    name,
                    holidays,
                    "2014-01-19",
                    "2015-01-18",
                    "2016-01-17",
                    "2017-01-15",
                    "2018-01-21",
                    "2019-01-20",
                    "2020-06-21",
                    "2021-06-20",
                    "2022-06-19",
                    "2023-06-18",
                    "2024-06-30",
                    "2025-06-15",
                    "2026-07-05",
                )
                self.assertHolidayName(name, holidays, self.full_range)
            else:
                self.assertNoHolidayName(name, holidays)

    def test_birthday_of_sultan_of_kelantan(self):
        name = "Hari Keputeraan Sultan Kelantan"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "03":
                self.assertHolidayName(
                    name,
                    holidays,
                    (f"{year}-03-30" for year in range(2010, 2012)),
                    (f"{year}-03-31" for year in range(2010, 2012)),
                )
                self.assertHolidayName(
                    name,
                    holidays,
                    (f"{year}-11-11" for year in range(2012, 2023)),
                    (f"{year}-11-12" for year in range(2012, 2023)),
                )
                self.assertHolidayName(
                    name,
                    holidays,
                    (f"{year}-09-29" for year in range(2023, self.end_year)),
                    (f"{year}-09-30" for year in range(2023, self.end_year)),
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 2010))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_malacca_declaration_of_independence_day(self):
        name = "Hari Pengisytiharan Tarikh Kemerdekaan"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "04":
                self.assertHolidayName(
                    name, holidays, (f"{year}-02-20" for year in range(2024, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 2024))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_declaration_malacca_as_historical_city(self):
        name = "Hari Perisytiharan Melaka Sebagai Bandaraya Bersejarah"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "04":
                self.assertHolidayName(
                    name, holidays, (f"{year}-04-15" for year in range(1989, 2024))
                )
                self.assertNoHolidayName(
                    name, holidays, range(self.start_year, 1989), range(2024, self.end_year)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_birthday_of_governor_of_malacca(self):
        name = "Hari Jadi Yang di-Pertua Negeri Melaka"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "04":
                self.assertHolidayName(
                    name, holidays, (f"{year}-08-24" for year in range(2020, self.end_year))
                )
                self.assertHolidayName(
                    name,
                    holidays,
                    "2015-10-09",
                    "2016-10-14",
                    "2017-10-13",
                    "2018-10-12",
                    "2019-10-11",
                )
                self.assertHolidayName(name, holidays, range(self.start_year, 2025))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_birthday_of_sultan_of_negeri_sembilan(self):
        name = "Hari Keputeraan Yang di-Pertuan Besar Negeri Sembilan"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "05":
                self.assertHolidayName(
                    name, holidays, (f"{year}-01-14" for year in range(2009, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 2009))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_sultan_of_pahang_hol(self):
        name = "Hari Hol Sultan Pahang"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "06":
                self.assertHolidayName(
                    name,
                    holidays,
                    (f"{year}-05-22" for year in range(2020, self.end_year)),
                    (f"{year}-05-07" for year in range(1975, 2020)),
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1975))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_birthday_of_sultan_of_pahang(self):
        name = "Hari Keputeraan Sultan Pahang"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "06":
                self.assertHolidayName(
                    name,
                    holidays,
                    "2022-08-01",
                    "2026-07-31",
                    (
                        f"{year}-07-30"
                        for year in (
                            *range(2019, 2022),
                            *range(2023, 2026),
                            *range(2027, self.end_year),
                        )
                    ),
                    (f"{year}-10-24" for year in range(1975, 2019)),
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1975))
                self.assertNoHolidayName(name, holidays, "2022-07-30", "2026-07-30")
            else:
                self.assertNoHolidayName(name, holidays)

    def test_george_town_heritage_day(self):
        name = "Hari Ulang Tahun Perisytiharan Tapak Warisan Dunia"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "07":
                self.assertHolidayName(
                    name, holidays, (f"{year}-07-07" for year in range(2009, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 2009))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_birthday_of_governor_of_penang(self):
        name = "Hari Jadi Yang di-Pertua Negeri Pulau Pinang"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "07":
                self.assertHolidayName(
                    name,
                    holidays,
                    "2020-07-11",
                    "2021-07-10",
                    "2022-07-09",
                    "2023-07-08",
                    "2024-07-13",
                    "2025-07-12",
                )
                self.assertHolidayName(name, holidays, self.full_range)
            else:
                self.assertNoHolidayName(name, holidays)

    def test_birthday_of_sultan_of_perak(self):
        name = "Hari Keputeraan Sultan Perak"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "08":
                self.assertHolidayName(
                    name, holidays, (f"{year}-04-19" for year in range(1984, 2015))
                )
                self.assertHolidayName(
                    name,
                    holidays,
                    "2015-11-27",
                    "2016-11-04",
                    "2017-11-03",
                    "2018-11-02",
                    "2019-11-01",
                    "2020-11-06",
                    "2021-11-05",
                    "2022-11-04",
                    "2023-11-03",
                    "2024-11-01",
                    "2025-11-07",
                )
                self.assertHolidayName(name, holidays, range(2015, self.end_year))
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1984))
                obs_dts = (
                    "1987-04-20",
                    "1992-04-20",
                    "1998-04-20",
                    "2009-04-20",
                )
                self.assertHoliday(holidays, obs_dts)
                self.assertNoSubdiv08NonObservedHoliday(obs_dts)
            else:
                self.assertNoHolidayName(name, holidays)

    def test_birthday_of_raja_of_perlis(self):
        name = "Hari Ulang Tahun Keputeraan Raja Perlis"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "09":
                self.assertHolidayName(
                    name,
                    holidays,
                    (
                        f"{year}-05-17"
                        for year in (*range(2000, 2018), *range(2022, self.end_year))
                    ),
                    (f"{year}-07-17" for year in range(2018, 2022)),
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 2000))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_birthday_of_sultan_of_selangor(self):
        name = "Hari Keputeraan Sultan Selangor"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "10":
                self.assertHolidayName(
                    name, holidays, (f"{year}-12-11" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_installation_of_sultan_of_terengganu(self):
        name = "Hari Ulang Tahun Pertabalan Sultan Terengganu"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "11":
                self.assertHolidayName(
                    name, holidays, (f"{year}-03-04" for year in range(2000, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 2000))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_birthday_of_sultan_of_terengganu(self):
        name = "Hari Keputeraan Sultan Terengganu"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "11":
                self.assertHolidayName(
                    name, holidays, (f"{year}-04-26" for year in range(2000, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 2000))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_birthday_of_governor_of_sabah(self):
        name = "Hari Jadi Yang di-Pertua Negeri Sabah"
        self.assertNoHolidayName(name)
        dts_1 = (
            "2001-09-16",
            "2002-09-16",
            "2003-09-16",
            "2004-09-16",
            "2005-02-11",
        )
        dts_2 = (
            "2010-10-02",
            "2011-10-01",
            "2020-10-03",
            "2021-10-02",
            "2022-10-01",
            "2023-10-07",
            "2024-10-05",
        )
        for subdiv, holidays in self.subdiv_holidays.items():
            match subdiv:
                case "12":
                    self.assertHolidayName(
                        name,
                        holidays,
                        dts_1,
                        dts_2,
                        (f"{year}-03-30" for year in range(2025, self.end_year)),
                    )
                    self.assertNoHolidayName(name, holidays, range(self.start_year, 2001))
                case "15":
                    self.assertHolidayName(name, holidays, dts_1)
                    self.assertNoHolidayName(
                        name, holidays, range(self.start_year, 2001), range(2006, self.end_year)
                    )
                case _:
                    self.assertNoHolidayName(name, holidays)

    def test_christmas_eve(self):
        name = "Krismas (Eve)"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "12":
                self.assertHolidayName(
                    name, holidays, (f"{year}-12-24" for year in range(2019, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 2019))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_dayak_festival_day(self):
        name = "Perayaan Hari Gawai Dayak"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "13":
                self.assertHolidayName(
                    name,
                    holidays,
                    (f"{year}-06-01" for year in range(1965, self.end_year)),
                    (f"{year}-06-02" for year in range(1965, self.end_year)),
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1965))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_birthday_of_governor_of_sarawak(self):
        name = "Hari Jadi Yang di-Pertua Negeri Sarawak"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "13":
                self.assertHolidayName(
                    name,
                    holidays,
                    "2012-10-13",
                    "2013-10-12",
                    "2014-10-11",
                    "2015-10-10",
                    "2016-10-08",
                    "2017-10-14",
                    "2018-10-13",
                    "2019-10-12",
                    "2020-10-10",
                    "2021-10-09",
                    "2022-10-08",
                    "2023-10-14",
                    "2024-10-12",
                    "2025-10-11",
                )
                self.assertHolidayName(name, holidays, self.full_range)
            else:
                self.assertNoHolidayName(name, holidays)

    def test_sarawak_independence_day(self):
        name = "Hari Kemerdekaan Sarawak"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "13":
                self.assertHolidayName(
                    name, holidays, (f"{year}-07-22" for year in range(2017, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 2017))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_no_subdiv_holidays(self):
        start_years = {
            "14": 1974,
            "15": 1985,
            "16": 2001,
        }
        for subdiv, start_year in start_years.items():
            dt_start, dt_end = f"{self.start_year}-01-01", f"{start_year}-01-01"
            common_holidays = self.holidays[dt_start:dt_end]
            self.assertEqual(self.subdiv_holidays[subdiv][dt_start:dt_end], common_holidays)

    def test_weekend(self):
        for dt in (
            "1994-12-31",  # SAT.
            "1995-01-01",  # SUN.
            "1995-01-07",  # SAT.
            "1995-01-08",  # SUN.
            "2013-12-28",  # SAT.
            "2013-12-29",  # SUN.
            "2014-01-04",  # SAT.
            "2014-01-05",  # SUN.
            "2024-12-28",  # SAT.
            "2024-12-29",  # SUN.
            "2025-01-04",  # SAT.
            "2025-01-05",  # SUN.
        ):
            self.assertTrue(self.holidays.is_weekend(dt))

        for dt in (
            "1994-12-30",  # FRI.
            "1995-01-06",  # FRI.
            "2013-12-27",  # FRI.
            "2014-01-03",  # FRI.
            "2024-12-27",  # FRI.
            "2025-01-03",  # FRI.
        ):
            self.assertFalse(self.holidays.is_weekend(dt))

        for subdiv in ("02", "03", "11"):
            subdiv_holidays = self.subdiv_holidays[subdiv]

            for dt in (
                "1994-12-30",  # FRI.
                "1994-12-31",  # SAT.
                "1995-01-06",  # FRI.
                "1995-01-07",  # SAT.
                "2013-12-27",  # FRI.
                "2013-12-28",  # SAT.
                "2014-01-03",  # FRI.
                "2014-01-04",  # SAT.
                "2024-12-27",  # FRI.
                "2024-12-28",  # SAT.
                "2025-01-03",  # FRI.
                "2025-01-04",  # SAT.
            ):
                self.assertTrue(subdiv_holidays.is_weekend(dt))

            for dt in (
                "1994-12-25",  # SUN.
                "1995-01-01",  # SUN.
                "2013-12-29",  # SUN.
                "2014-01-05",  # SUN.
                "2024-12-29",  # SUN.
                "2025-01-05",  # SUN.
            ):
                self.assertFalse(subdiv_holidays.is_weekend(dt))

        subdiv_01_holidays = self.subdiv_holidays["01"]

        for dt in (
            "1994-12-30",  # FRI.
            "1994-12-31",  # SAT.
            "1995-01-01",  # SUN.
            "1995-01-07",  # SAT.
            "1995-01-08",  # SUN.
            "2013-12-28",  # SAT.
            "2013-12-29",  # SUN.
            "2014-01-03",  # FRI.
            "2014-01-04",  # SAT.
            "2024-12-27",  # FRI.
            "2024-12-27",  # SAT.
            "2025-01-04",  # SAT.
            "2025-01-05",  # SUN.
        ):
            self.assertTrue(subdiv_01_holidays.is_weekend(dt))

        for dt in (
            "1994-12-25",  # SUN.
            "1995-01-06",  # FRI.
            "2013-12-27",  # FRI.
            "2014-01-05",  # SUN.
            "2024-12-29",  # SUN.
            "2025-01-03",  # FRI.
        ):
            self.assertFalse(subdiv_01_holidays.is_weekend(dt))

    def test_2024(self):
        self.assertHolidaysInYear(
            2024,
            ("2024-02-10", "Tahun Baharu Cina"),
            ("2024-02-11", "Tahun Baharu Cina (Hari Kedua)"),
            ("2024-02-12", "Cuti Tahun Baharu Cina (Hari Kedua)"),
            ("2024-04-10", "Hari Raya Puasa"),
            ("2024-04-11", "Hari Raya Puasa (Hari Kedua)"),
            ("2024-05-01", "Hari Pekerja"),
            ("2024-05-22", "Hari Wesak"),
            ("2024-06-03", "Hari Keputeraan Rasmi Seri Paduka Baginda Yang di-Pertuan Agong"),
            ("2024-06-17", "Hari Raya Qurban"),
            ("2024-07-07", "Awal Muharam"),
            ("2024-07-08", "Cuti Awal Muharam"),
            ("2024-08-31", "Hari Kebangsaan"),
            ("2024-09-16", "Hari Keputeraan Nabi Muhammad S.A.W.; Hari Malaysia"),
            ("2024-12-25", "Hari Krismas"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2023-01-01", "Tahun Baharu"),
            ("2023-01-02", "Cuti Tahun Baharu"),
            ("2023-01-14", "Hari Keputeraan Yang di-Pertuan Besar Negeri Sembilan"),
            ("2023-01-22", "Tahun Baharu Cina"),
            ("2023-01-23", "Tahun Baharu Cina (Hari Kedua)"),
            ("2023-01-24", "Cuti Tahun Baharu Cina"),
            ("2023-02-01", "Hari Wilayah Persekutuan"),
            ("2023-02-05", "Hari Thaipusam"),
            ("2023-02-06", "Cuti Hari Thaipusam"),
            ("2023-02-18", "Israk dan Mikraj"),
            ("2023-02-19", "Cuti Israk dan Mikraj"),
            ("2023-03-04", "Hari Ulang Tahun Pertabalan Sultan Terengganu"),
            ("2023-03-05", "Cuti Hari Ulang Tahun Pertabalan Sultan Terengganu"),
            ("2023-03-23", "Awal Ramadan; Hari Keputeraan Sultan Johor"),
            ("2023-04-07", "Good Friday"),
            ("2023-04-08", "Hari Nuzul Al-Quran"),
            ("2023-04-09", "Cuti Hari Nuzul Al-Quran"),
            ("2023-04-15", "Hari Perisytiharan Melaka Sebagai Bandaraya Bersejarah"),
            ("2023-04-21", "Hari Raya Puasa (pergantian hari)"),
            ("2023-04-22", "Hari Raya Puasa"),
            ("2023-04-23", "Hari Raya Puasa (Hari Kedua)"),
            ("2023-04-24", "Cuti Hari Raya Puasa; Cuti Hari Raya Puasa (Hari Kedua)"),
            ("2023-04-26", "Hari Keputeraan Sultan Terengganu"),
            ("2023-05-01", "Hari Pekerja"),
            ("2023-05-04", "Hari Wesak"),
            ("2023-05-17", "Hari Ulang Tahun Keputeraan Raja Perlis"),
            ("2023-05-22", "Hari Hol Sultan Pahang"),
            ("2023-05-30", "Pesta Kaamatan"),
            ("2023-05-31", "Pesta Kaamatan"),
            ("2023-06-01", "Perayaan Hari Gawai Dayak"),
            ("2023-06-02", "Perayaan Hari Gawai Dayak"),
            ("2023-06-05", "Hari Keputeraan Rasmi Seri Paduka Baginda Yang di-Pertuan Agong"),
            ("2023-06-18", "Hari Keputeraan Sultan Kedah"),
            ("2023-06-28", "Hari Arafah"),
            ("2023-06-29", "Hari Raya Qurban"),
            ("2023-06-30", "Hari Raya Qurban (Hari Kedua)"),
            ("2023-07-02", "Cuti Hari Raya Qurban (Hari Kedua)"),
            ("2023-07-07", "Hari Ulang Tahun Perisytiharan Tapak Warisan Dunia"),
            ("2023-07-08", "Hari Jadi Yang di-Pertua Negeri Pulau Pinang"),
            ("2023-07-19", "Awal Muharam"),
            ("2023-07-22", "Hari Kemerdekaan Sarawak"),
            ("2023-07-30", "Hari Keputeraan Sultan Pahang"),
            ("2023-07-31", "Cuti Hari Keputeraan Sultan Pahang"),
            ("2023-08-23", "Hari Hol Almarhum Sultan Iskandar"),
            ("2023-08-24", "Hari Jadi Yang di-Pertua Negeri Melaka"),
            ("2023-08-31", "Hari Kebangsaan"),
            ("2023-09-16", "Hari Malaysia"),
            ("2023-09-17", "Cuti Hari Malaysia"),
            ("2023-09-28", "Hari Keputeraan Nabi Muhammad S.A.W."),
            ("2023-09-29", "Hari Keputeraan Sultan Kelantan"),
            ("2023-09-30", "Hari Keputeraan Sultan Kelantan"),
            ("2023-10-07", "Hari Jadi Yang di-Pertua Negeri Sabah"),
            ("2023-10-14", "Hari Jadi Yang di-Pertua Negeri Sarawak"),
            ("2023-11-03", "Hari Keputeraan Sultan Perak"),
            ("2023-11-12", "Hari Deepavali"),
            ("2023-11-13", "Cuti Hari Deepavali"),
            ("2023-12-11", "Hari Keputeraan Sultan Selangor"),
            ("2023-12-24", "Krismas (Eve)"),
            ("2023-12-25", "Hari Krismas"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2023-01-01", "New Year's Day"),
            ("2023-01-02", "New Year's Day (observed)"),
            ("2023-01-14", "Birthday of the Sultan of Negeri Sembilan"),
            ("2023-01-22", "Chinese New Year"),
            ("2023-01-23", "Chinese New Year (Second Day)"),
            ("2023-01-24", "Chinese New Year (observed)"),
            ("2023-02-01", "Federal Territory Day"),
            ("2023-02-05", "Thaipusam"),
            ("2023-02-06", "Thaipusam (observed)"),
            ("2023-02-18", "Isra' and Mi'raj"),
            ("2023-02-19", "Isra' and Mi'raj (observed)"),
            ("2023-03-04", "Anniversary of the Installation of the Sultan of Terengganu"),
            (
                "2023-03-05",
                "Anniversary of the Installation of the Sultan of Terengganu (observed)",
            ),
            ("2023-03-23", "Beginning of Ramadan; Birthday of the Sultan of Johor"),
            ("2023-04-07", "Good Friday"),
            ("2023-04-08", "Nuzul Al-Quran Day"),
            ("2023-04-09", "Nuzul Al-Quran Day (observed)"),
            ("2023-04-15", "Declaration of Malacca as a Historical City"),
            ("2023-04-21", "Eid al-Fitr (additional holiday)"),
            ("2023-04-22", "Eid al-Fitr"),
            ("2023-04-23", "Eid al-Fitr (Second Day)"),
            ("2023-04-24", "Eid al-Fitr (Second Day) (observed); Eid al-Fitr (observed)"),
            ("2023-04-26", "Birthday of the Sultan of Terengganu"),
            ("2023-05-01", "Labor Day"),
            ("2023-05-04", "Vesak Day"),
            ("2023-05-17", "Birthday of the Raja of Perlis"),
            ("2023-05-22", "The Sultan of Pahang Hol"),
            ("2023-05-30", "Pesta Kaamatan"),
            ("2023-05-31", "Pesta Kaamatan"),
            ("2023-06-01", "Dayak Festival Day"),
            ("2023-06-02", "Dayak Festival Day"),
            ("2023-06-05", "Birthday of HM Yang di-Pertuan Agong"),
            ("2023-06-18", "Birthday of The Sultan of Kedah"),
            ("2023-06-28", "Day of Arafah"),
            ("2023-06-29", "Eid al-Adha"),
            ("2023-06-30", "Eid al-Adha (Second Day)"),
            ("2023-07-02", "Eid al-Adha (Second Day) (observed)"),
            ("2023-07-07", "George Town Heritage Day"),
            ("2023-07-08", "Birthday of the Governor of Penang"),
            ("2023-07-19", "Islamic New Year"),
            ("2023-07-22", "Sarawak Independence Day"),
            ("2023-07-30", "Birthday of the Sultan of Pahang"),
            ("2023-07-31", "Birthday of the Sultan of Pahang (observed)"),
            ("2023-08-23", "The Sultan of Johor Hol"),
            ("2023-08-24", "Birthday of the Governor of Malacca"),
            ("2023-08-31", "National Day"),
            ("2023-09-16", "Malaysia Day"),
            ("2023-09-17", "Malaysia Day (observed)"),
            ("2023-09-28", "Prophet Muhammad's Birthday"),
            ("2023-09-29", "Birthday of the Sultan of Kelantan"),
            ("2023-09-30", "Birthday of the Sultan of Kelantan"),
            ("2023-10-07", "Birthday of the Governor of Sabah"),
            ("2023-10-14", "Birthday of the Governor of Sarawak"),
            ("2023-11-03", "Birthday of the Sultan of Perak"),
            ("2023-11-12", "Diwali"),
            ("2023-11-13", "Diwali (observed)"),
            ("2023-12-11", "Birthday of The Sultan of Selangor"),
            ("2023-12-24", "Christmas Eve"),
            ("2023-12-25", "Christmas Day"),
        )

    def test_l10n_ta(self):
        self.assertLocalizedHolidays(
            "ta",
            ("2023-01-01", "புத்தாண்டு தினம்"),
            ("2023-01-02", "புத்தாண்டு தினம் (மாற்று விடுமுறை)"),
            ("2023-01-14", "நெகிரி செம்பிலான் ஆட்சியாளர் பிறந்தநாள்"),
            ("2023-01-22", "சீனப் புத்தாண்டு"),
            ("2023-01-23", "சீனப் புத்தாண்டு (இரண்டாம் நாள்)"),
            ("2023-01-24", "சீனப் புத்தாண்டு (மாற்று விடுமுறை)"),
            ("2023-02-01", "கூட்டரசுப் பிரதேச தினம்"),
            ("2023-02-05", "தைப்பூசம்"),
            ("2023-02-06", "தைப்பூசம் (மாற்று விடுமுறை)"),
            ("2023-02-18", "இஸ்ரா மற்றும் மிஃராஜ்"),
            ("2023-02-19", "இஸ்ரா மற்றும் மிஃராஜ் (மாற்று விடுமுறை)"),
            ("2023-03-04", "திரங்கானு சுல்தான் அரியணை ஏறிய ஆண்டு நிறைவு"),
            ("2023-03-05", "திரங்கானு சுல்தான் அரியணை ஏறிய ஆண்டு நிறைவு (மாற்று விடுமுறை)"),
            ("2023-03-23", "ஜொகூர் சுல்தான் பிறந்தநாள்; ரமலான் தொடக்கம்"),
            ("2023-04-07", "புனித வெள்ளி"),
            ("2023-04-08", "நுசுல் அல்-குர்ஆன் தினம்"),
            ("2023-04-09", "நுசுல் அல்-குர்ஆன் தினம் (மாற்று விடுமுறை)"),
            ("2023-04-15", "மலாக்கா வரலாற்று நகரமாகப் பிரகடனப்படுத்தப்பட்ட தினம்"),
            ("2023-04-21", "நோன்புப் பெருநாள் (கூடுதல் விடுமுறை)"),
            ("2023-04-22", "நோன்புப் பெருநாள்"),
            ("2023-04-23", "நோன்புப் பெருநாள் (இரண்டாம் நாள்)"),
            (
                "2023-04-24",
                "நோன்புப் பெருநாள் (இரண்டாம் நாள்) (மாற்று விடுமுறை); நோன்புப் பெருநாள் (மாற்று விடுமுறை)",
            ),
            ("2023-04-26", "திரங்கானு சுல்தான் பிறந்தநாள்"),
            ("2023-05-01", "தொழிலாளர் தினம்"),
            ("2023-05-04", "விசாக தினம்"),
            ("2023-05-17", "பெர்லிஸ் ராஜா பிறந்தநாள்"),
            ("2023-05-22", "பகாங் சுல்தான் நினைவு நாள்"),
            ("2023-05-30", "காமாத்தான் அறுவடைத் திருவிழா"),
            ("2023-05-31", "காமாத்தான் அறுவடைத் திருவிழா"),
            ("2023-06-01", "டயாக் திருவிழா தினம்"),
            ("2023-06-02", "டயாக் திருவிழா தினம்"),
            ("2023-06-05", "மாட்சிமை தங்கிய மாமன்னரின் பிறந்தநாள்"),
            ("2023-06-18", "கெடா சுல்தான் பிறந்தநாள்"),
            ("2023-06-28", "அரஃபா தினம்"),
            ("2023-06-29", "ஹஜ்ஜுப் பெருநாள்"),
            ("2023-06-30", "ஹஜ்ஜுப் பெருநாள் (இரண்டாம் நாள்)"),
            ("2023-07-02", "ஹஜ்ஜுப் பெருநாள் (இரண்டாம் நாள்) (மாற்று விடுமுறை)"),
            ("2023-07-07", "ஜார்ஜ் டவுன் பாரம்பரிய தினம்"),
            ("2023-07-08", "பினாங்கு ஆளுநர் பிறந்தநாள்"),
            ("2023-07-19", "இஸ்லாமியப் புத்தாண்டு"),
            ("2023-07-22", "சரவாக் சுதந்திர தினம்"),
            ("2023-07-30", "பகாங் சுல்தான் பிறந்தநாள்"),
            ("2023-07-31", "பகாங் சுல்தான் பிறந்தநாள் (மாற்று விடுமுறை)"),
            ("2023-08-23", "ஜொகூர் சுல்தான் நினைவு நாள்"),
            ("2023-08-24", "மலாக்கா ஆளுநர் பிறந்தநாள்"),
            ("2023-08-31", "தேசிய தினம்"),
            ("2023-09-16", "மலேசிய தினம்"),
            ("2023-09-17", "மலேசிய தினம் (மாற்று விடுமுறை)"),
            ("2023-09-28", "நபிகள் நாயகம் பிறந்தநாள்"),
            ("2023-09-29", "கிளந்தான் சுல்தான் பிறந்தநாள்"),
            ("2023-09-30", "கிளந்தான் சுல்தான் பிறந்தநாள்"),
            ("2023-10-07", "சபா ஆளுநர் பிறந்தநாள்"),
            ("2023-10-14", "சரவாக் ஆளுநர் பிறந்தநாள்"),
            ("2023-11-03", "பேராக் சுல்தான் பிறந்தநாள்"),
            ("2023-11-12", "தீபாவளி"),
            ("2023-11-13", "தீபாவளி (மாற்று விடுமுறை)"),
            ("2023-12-11", "சிலாங்கூர் சுல்தான் பிறந்தநாள்"),
            ("2023-12-24", "கிறிஸ்துமஸ் ஈவ்"),
            ("2023-12-25", "கிறிஸ்துமஸ்"),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2023-01-01", "วันขึ้นปีใหม่"),
            ("2023-01-02", "ชดเชยวันขึ้นปีใหม่"),
            ("2023-01-14", "วันคล้ายวันประสูติสุลต่านแห่งรัฐเนเกรีเซมบิลัน"),
            ("2023-01-22", "วันตรุษจีน"),
            ("2023-01-23", "วันตรุษจีนวันที่สอง"),
            ("2023-01-24", "ชดเชยวันตรุษจีน"),
            ("2023-02-01", "วันเขตสหพันธรัฐ"),
            ("2023-02-05", "วันไทปูซัม"),
            ("2023-02-06", "ชดเชยวันไทปูซัม"),
            ("2023-02-18", "วันเมี๊ยะราจ"),
            ("2023-02-19", "ชดเชยวันเมี๊ยะราจ"),
            ("2023-03-04", "วันครบรอบพระราชพิธีสถาปนาสุลต่านแห่งรัฐตรังกานู"),
            ("2023-03-05", "ชดเชยวันครบรอบพระราชพิธีสถาปนาสุลต่านแห่งรัฐตรังกานู"),
            ("2023-03-23", "วันคล้ายวันพระราชสมภพสุลต่านแห่งรัฐยะโฮร์; วันแรกการถือศีลอด"),
            ("2023-04-07", "วันศุกร์ประเสริฐ"),
            ("2023-04-08", "วันนูซุลอัลกุรอาน"),
            ("2023-04-09", "ชดเชยวันนูซุลอัลกุรอาน"),
            ("2023-04-15", "วันรำลึกการประกาศมะละกาเป็นเมืองประวัติศาสตร์"),
            ("2023-04-21", "วันอีฎิ้ลฟิตริ (เพิ่มเติม)"),
            ("2023-04-22", "วันอีฎิ้ลฟิตริ"),
            ("2023-04-23", "วันอีฎิ้ลฟิตริวันที่สอง"),
            ("2023-04-24", "ชดเชยวันอีฎิ้ลฟิตริ; ชดเชยวันอีฎิ้ลฟิตริวันที่สอง"),
            ("2023-04-26", "วันคล้ายวันประสูติสุลต่านแห่งรัฐตรังกานู"),
            ("2023-05-01", "วันแรงงาน"),
            ("2023-05-04", "วันวิสาขบูชา"),
            ("2023-05-17", "วันคล้ายวันประสูติสุลต่านแห่งรัฐปะลิส"),
            ("2023-05-22", "วันคล้ายวันสิ้นพระชนม์สุลต่านแห่งรัฐปะหังองค์ก่อน"),
            ("2023-05-30", "เทศกาลกามะตัน"),
            ("2023-05-31", "เทศกาลกามะตัน"),
            ("2023-06-01", "วันเทศกาลกาไวดายัค"),
            ("2023-06-02", "วันเทศกาลกาไวดายัค"),
            ("2023-06-05", "วันคล้ายวันพระราชสมภพสมเด็จพระราชาธิบดีแห่งมาเลเซีย"),
            ("2023-06-18", "วันคล้ายวันประสูติสุลต่านแห่งรัฐเกดะห์"),
            ("2023-06-28", "วันอารอฟะห์"),
            ("2023-06-29", "วันอีดิ้ลอัฎฮา"),
            ("2023-06-30", "วันอีดิ้ลอัฎฮาวันที่สอง"),
            ("2023-07-02", "ชดเชยวันอีดิ้ลอัฎฮาวันที่สอง"),
            ("2023-07-07", "วันครบรอบการประกาศจอร์จทาวน์เป็นมรดกโลก"),
            ("2023-07-08", "วันคล้ายวันเกิดผู้ว่าการรัฐปีนัง"),
            ("2023-07-19", "วันขึ้นปีใหม่อิสลาม"),
            ("2023-07-22", "วันประกาศเอกราชรัฐซาราวัก"),
            ("2023-07-30", "วันคล้ายวันประสูติสุลต่านแห่งรัฐปะหัง"),
            ("2023-07-31", "ชดเชยวันคล้ายวันประสูติสุลต่านแห่งรัฐปะหัง"),
            ("2023-08-23", "วันคล้ายวันสวรรคตสุลต่านแห่งรัฐยะโฮร์องค์ก่อน"),
            ("2023-08-24", "วันคล้ายวันเกิดผู้ว่าการรัฐมะละกา"),
            ("2023-08-31", "วันชาติมาเลเซีย"),
            ("2023-09-16", "วันเฉลิมฉลองการจัดตั้งสหพันธรัฐมาเลเซีย"),
            ("2023-09-17", "ชดเชยวันเฉลิมฉลองการจัดตั้งสหพันธรัฐมาเลเซีย"),
            ("2023-09-28", "วันเมาลิดนบี"),
            ("2023-09-29", "วันคล้ายวันประสูติสุลต่านแห่งรัฐกลันตัน"),
            ("2023-09-30", "วันคล้ายวันประสูติสุลต่านแห่งรัฐกลันตัน"),
            ("2023-10-07", "วันคล้ายวันเกิดผู้ว่าการรัฐซาบาห์"),
            ("2023-10-14", "วันคล้ายวันเกิดผู้ว่าการรัฐซาราวัก"),
            ("2023-11-03", "วันคล้ายวันประสูติสุลต่านแห่งรัฐเประก์"),
            ("2023-11-12", "วันดีปาวลี"),
            ("2023-11-13", "ชดเชยวันดีปาวลี"),
            ("2023-12-11", "วันคล้ายวันประสูติสุลต่านแห่งรัฐสลังงอร์"),
            ("2023-12-24", "วันคริสต์มาสอีฟ"),
            ("2023-12-25", "วันคริสต์มาส"),
        )
