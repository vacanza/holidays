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

from holidays.constants import HALF_DAY, OPTIONAL, PUBLIC, SCHOOL, UNOFFICIAL
from holidays.countries.aruba import Aruba
from holidays.countries.curacao import Curacao
from holidays.countries.netherlands import Netherlands
from holidays.utils import country_holidays
from tests.common import CommonCountryTests


class TestNetherlands(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(
            Netherlands, with_subdiv_categories=True, years_all_subdivs=range(2014, 2031)
        )

    def test_no_holidays(self):
        super().test_no_holidays()

        self.assertNoHolidays(Netherlands(categories=HALF_DAY, years=self.full_range))
        self.assertNoHolidays(Netherlands(categories=OPTIONAL, years=range(self.start_year, 1982)))
        self.assertNoHolidays(Netherlands(categories=SCHOOL, years=self.full_range))

        for subdiv in Netherlands.subdivisions:
            self.assertNoHolidays(
                Netherlands(
                    subdiv=subdiv,
                    categories=SCHOOL,
                    years=(*range(self.start_year, 2014), *range(2031, self.end_year)),
                )
            )

        for subdiv in ("AW", "Midden", "Noord", "Zuid"):
            self.assertNoHolidays(
                Netherlands(subdiv=subdiv, categories=HALF_DAY, years=self.full_range)
            )

        self.assertNoHolidays(
            Netherlands(subdiv="AW", years=1954),
            Netherlands(subdiv="AW", categories=(OPTIONAL, SCHOOL, UNOFFICIAL), years=2022),
            Netherlands(subdiv="CW", years=1954),
            Netherlands(subdiv="CW", categories=(OPTIONAL, SCHOOL, UNOFFICIAL), years=2022),
            Netherlands(subdiv="CW", categories=HALF_DAY, years=range(1955, 2010)),
        )

    def test_new_years_day(self):
        self.assertHolidayName("Nieuwjaarsdag", (f"{year}-01-01" for year in self.full_range))

    def test_good_friday(self):
        name = "Goede vrijdag"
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
        name = "Eerste paasdag"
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
        name = "Tweede paasdag"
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

    def test_queens_day(self):
        name = "Koninginnedag"
        self.assertHolidayName(
            name,
            "1967-05-01",
            "1972-05-01",
            "1978-05-01",
            "1989-04-29",
            "1995-04-29",
            "2000-04-29",
            "2006-04-29",
            "2013-04-30",
        )
        self.assertHolidayName(name, range(self.start_year, 2014))
        self.assertNoHolidayName(
            name,
            "1967-04-30",
            "1972-04-30",
            "1978-04-30",
            "1995-04-30",
            "1989-04-30",
            "2000-04-30",
            "2006-04-30",
        )
        self.assertNoHolidayName(name, range(2014, self.end_year))

    def test_king_day(self):
        name = "Koningsdag"
        self.assertHolidayName(
            name,
            "2016-04-27",
            "2017-04-27",
            "2018-04-27",
            "2019-04-27",
            "2020-04-27",
            "2021-04-27",
            "2022-04-27",
            "2023-04-27",
            "2024-04-27",
            "2025-04-26",
            "2031-04-26",
            "2036-04-26",
        )
        self.assertHolidayName(name, range(2014, self.end_year))
        self.assertNoHolidayName(
            name,
            "2014-04-27",
            "2025-04-27",
            "2031-04-27",
            "2036-04-27",
        )
        self.assertNoHolidayName(name, range(self.start_year, 2014))

    def test_liberation_day(self):
        name = "Bevrijdingsdag"
        # PUBLIC.
        self.assertHolidayName(
            name, (f"{year}-05-05" for year in self.full_range if year % 5 == 0)
        )
        self.assertNoHolidayName(
            name, (f"{year}-05-05" for year in self.full_range if year % 5 != 0)
        )
        # OPTIONAL.
        self.assertOptionalHolidayName(
            name, (f"{year}-05-05" for year in range(1982, self.end_year))
        )
        self.assertNoOptionalHolidayName(name, range(self.start_year, 1982))

    def test_ascension_day(self):
        name = "Hemelvaartsdag"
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

    def test_whit_sunday(self):
        name = "Eerste pinksterdag"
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

    def test_whit_monday(self):
        name = "Tweede pinksterdag"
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

    def test_christmas_day(self):
        self.assertHolidayName("Eerste kerstdag", (f"{year}-12-25" for year in self.full_range))

    def test_second_day_of_christmas(self):
        self.assertHolidayName("Tweede kerstdag", (f"{year}-12-26" for year in self.full_range))

    def test_school_and_public_categories(self):
        holidays = Netherlands(subdiv="Noord", years=2026, categories=(PUBLIC, SCHOOL))
        self.assertHolidayName("Koningsdag", holidays, "2026-04-27")
        self.assertHolidayName("Meivakantie", holidays, "2026-04-27")
        self.assertHolidayName("Zomervakantie", holidays, "2026-07-04")

    def test_public_category_excludes_school_holidays(self):
        holidays = Netherlands(subdiv="Noord", years=2026, categories=PUBLIC)
        self.assertNoHolidayName("Zomervakantie", holidays)
        self.assertNoHoliday(holidays, "2026-07-04")

    def test_school_autumn_break(self):
        name = "Herfstvakantie"
        self.assertNoHolidayName(name)

        self.assertSubdivNoordSchoolHolidayName(
            name,
            "2014-10-11",
            "2014-10-19",
            "2015-10-17",
            "2015-10-25",
            "2016-10-15",
            "2016-10-23",
            "2017-10-21",
            "2017-10-29",
            "2018-10-20",
            "2018-10-28",
            "2019-10-19",
            "2019-10-27",
            "2020-10-10",
            "2020-10-18",
            "2021-10-16",
            "2021-10-24",
            "2022-10-15",
            "2022-10-23",
            "2023-10-21",
            "2023-10-29",
            "2024-10-26",
            "2024-11-03",
            "2025-10-18",
            "2025-10-26",
            "2026-10-10",
            "2026-10-18",
            "2027-10-16",
            "2027-10-24",
            "2028-10-14",
            "2028-10-22",
            "2029-10-20",
            "2029-10-28",
        )
        self.assertNoSubdivNoordSchoolHoliday(
            "2014-10-10",
            "2014-10-20",
            "2029-10-19",
            "2029-10-29",
        )
        self.assertSubdivNoordSchoolHolidayName(name, range(2014, 2030))
        # One week, so nine days from the Saturday before it.
        self.assertSubdivNoordSchoolHolidayNameCount(name, 9, range(2014, 2030))

        self.assertSubdivMiddenSchoolHolidayName(
            name,
            "2014-10-18",
            "2014-10-26",
            "2015-10-17",
            "2015-10-25",
            "2016-10-15",
            "2016-10-23",
            "2017-10-14",
            "2017-10-22",
            "2018-10-20",
            "2018-10-28",
            "2019-10-19",
            "2019-10-27",
            "2020-10-17",
            "2020-10-25",
            "2021-10-16",
            "2021-10-24",
            "2022-10-22",
            "2022-10-30",
            "2023-10-14",
            "2023-10-22",
            "2024-10-26",
            "2024-11-03",
            "2025-10-18",
            "2025-10-26",
            "2026-10-17",
            "2026-10-25",
            "2027-10-16",
            "2027-10-24",
            "2028-10-21",
            "2028-10-29",
            "2029-10-20",
            "2029-10-28",
        )
        self.assertNoSubdivMiddenSchoolHoliday(
            "2014-10-17",
            "2014-10-27",
            "2029-10-19",
            "2029-10-29",
        )
        self.assertSubdivMiddenSchoolHolidayName(name, range(2014, 2030))
        # One week, so nine days from the Saturday before it.
        self.assertSubdivMiddenSchoolHolidayNameCount(name, 9, range(2014, 2030))

        self.assertSubdivZuidSchoolHolidayName(
            name,
            "2014-10-18",
            "2014-10-26",
            "2015-10-24",
            "2015-11-01",
            "2016-10-22",
            "2016-10-30",
            "2017-10-14",
            "2017-10-22",
            "2018-10-13",
            "2018-10-21",
            "2019-10-12",
            "2019-10-20",
            "2020-10-17",
            "2020-10-25",
            "2021-10-23",
            "2021-10-31",
            "2022-10-22",
            "2022-10-30",
            "2023-10-14",
            "2023-10-22",
            "2024-10-19",
            "2024-10-27",
            "2025-10-11",
            "2025-10-19",
            "2026-10-17",
            "2026-10-25",
            "2027-10-23",
            "2027-10-31",
            "2028-10-21",
            "2028-10-29",
            "2029-10-13",
            "2029-10-21",
        )
        self.assertNoSubdivZuidSchoolHoliday(
            "2014-10-17",
            "2014-10-27",
            "2029-10-12",
            "2029-10-22",
        )
        self.assertSubdivZuidSchoolHolidayName(name, range(2014, 2030))
        # One week, so nine days from the Saturday before it.
        self.assertSubdivZuidSchoolHolidayNameCount(name, 9, range(2014, 2030))

    def test_school_spring_break(self):
        name = "Voorjaarsvakantie"
        self.assertNoHolidayName(name)

        self.assertSubdivNoordSchoolHolidayName(
            name,
            "2014-02-22",
            "2014-03-02",
            "2015-02-21",
            "2015-03-01",
            "2016-02-27",
            "2016-03-06",
            "2017-02-18",
            "2017-02-26",
            "2018-02-24",
            "2018-03-04",
            "2019-02-16",
            "2019-02-24",
            "2020-02-15",
            "2020-02-23",
            "2021-02-20",
            "2021-02-28",
            "2022-02-19",
            "2022-02-27",
            "2023-02-25",
            "2023-03-05",
            "2024-02-17",
            "2024-02-25",
            "2025-02-15",
            "2025-02-23",
            "2026-02-21",
            "2026-03-01",
            "2027-02-20",
            "2027-02-28",
            "2028-02-19",
            "2028-02-27",
            "2029-02-17",
            "2029-02-25",
            "2030-02-16",
            "2030-02-24",
        )
        self.assertNoSubdivNoordSchoolHoliday(
            "2014-02-21",
            "2014-03-03",
            "2030-02-15",
            "2030-02-25",
        )
        self.assertSubdivNoordSchoolHolidayName(name, range(2014, 2031))
        # One week, so nine days from the Saturday before it.
        self.assertSubdivNoordSchoolHolidayNameCount(name, 9, range(2014, 2031))

        self.assertSubdivMiddenSchoolHolidayName(
            name,
            "2014-02-15",
            "2014-02-23",
            "2015-02-21",
            "2015-03-01",
            "2016-02-20",
            "2016-02-28",
            "2017-02-25",
            "2017-03-05",
            "2018-02-24",
            "2018-03-04",
            "2019-02-23",
            "2019-03-03",
            "2020-02-22",
            "2020-03-01",
            "2021-02-20",
            "2021-02-28",
            "2022-02-26",
            "2022-03-06",
            "2023-02-25",
            "2023-03-05",
            "2024-02-17",
            "2024-02-25",
            "2025-02-22",
            "2025-03-02",
            "2026-02-14",
            "2026-02-22",
            "2027-02-20",
            "2027-02-28",
            "2028-02-26",
            "2028-03-05",
            "2029-02-17",
            "2029-02-25",
            "2030-02-23",
            "2030-03-03",
        )
        self.assertNoSubdivMiddenSchoolHoliday(
            "2014-02-14",
            "2014-02-24",
            "2030-02-22",
            "2030-03-04",
        )
        self.assertSubdivMiddenSchoolHolidayName(name, range(2014, 2031))
        # One week, so nine days from the Saturday before it.
        self.assertSubdivMiddenSchoolHolidayNameCount(name, 9, range(2014, 2031))

        self.assertSubdivZuidSchoolHolidayName(
            name,
            "2014-02-15",
            "2014-02-23",
            "2015-02-14",
            "2015-02-22",
            "2016-02-20",
            "2016-02-28",
            "2017-02-25",
            "2017-03-05",
            "2018-02-17",
            "2018-02-25",
            "2019-02-23",
            "2019-03-03",
            "2020-02-22",
            "2020-03-01",
            "2021-02-13",
            "2021-02-21",
            "2022-02-26",
            "2022-03-06",
            "2023-02-18",
            "2023-02-26",
            "2024-02-10",
            "2024-02-18",
            "2025-02-22",
            "2025-03-02",
            "2026-02-14",
            "2026-02-22",
            "2027-02-13",
            "2027-02-21",
            "2028-02-26",
            "2028-03-05",
            "2029-02-10",
            "2029-02-18",
            "2030-02-23",
            "2030-03-03",
        )
        self.assertNoSubdivZuidSchoolHoliday(
            "2014-02-14",
            "2014-02-24",
            "2030-02-22",
            "2030-03-04",
        )
        self.assertSubdivZuidSchoolHolidayName(name, range(2014, 2031))
        # One week, so nine days from the Saturday before it.
        self.assertSubdivZuidSchoolHolidayNameCount(name, 9, range(2014, 2031))

    def test_school_summer_break(self):
        name = "Zomervakantie"
        self.assertNoHolidayName(name)

        self.assertSubdivNoordSchoolHolidayName(
            name,
            "2014-07-05",
            "2014-08-17",
            "2015-07-04",
            "2015-08-16",
            "2016-07-16",
            "2016-08-28",
            "2017-07-22",
            "2017-09-03",
            "2018-07-21",
            "2018-09-02",
            "2019-07-13",
            "2019-08-25",
            "2020-07-04",
            "2020-08-16",
            "2021-07-10",
            "2021-08-22",
            "2022-07-16",
            "2022-08-28",
            "2023-07-22",
            "2023-09-03",
            "2024-07-20",
            "2024-09-01",
            "2025-07-12",
            "2025-08-24",
            "2026-07-04",
            "2026-08-16",
            "2027-07-10",
            "2027-08-22",
            "2028-07-15",
            "2028-08-27",
            "2029-07-21",
            "2029-09-02",
            "2030-07-20",
            "2030-09-01",
        )
        self.assertNoSubdivNoordSchoolHoliday(
            "2014-07-04",
            "2014-08-18",
            "2030-07-19",
            "2030-09-02",
        )
        self.assertSubdivNoordSchoolHolidayName(name, range(2014, 2031))
        # Six weeks, so 44 days from the Saturday before them.
        self.assertSubdivNoordSchoolHolidayNameCount(name, 44, range(2014, 2031))

        self.assertSubdivMiddenSchoolHolidayName(
            name,
            "2014-07-19",
            "2014-08-31",
            "2015-07-11",
            "2015-08-23",
            "2016-07-09",
            "2016-08-21",
            "2017-07-08",
            "2017-08-20",
            "2018-07-14",
            "2018-08-26",
            "2019-07-20",
            "2019-09-01",
            "2020-07-18",
            "2020-08-30",
            "2021-07-17",
            "2021-08-29",
            "2022-07-09",
            "2022-08-21",
            "2023-07-08",
            "2023-08-20",
            "2024-07-13",
            "2024-08-25",
            "2025-07-19",
            "2025-08-31",
            "2026-07-18",
            "2026-08-30",
            "2027-07-17",
            "2027-08-29",
            "2028-07-08",
            "2028-08-20",
            "2029-07-07",
            "2029-08-19",
            "2030-07-13",
            "2030-08-25",
        )
        self.assertNoSubdivMiddenSchoolHoliday(
            "2014-07-18",
            "2014-09-01",
            "2030-07-12",
            "2030-08-26",
        )
        self.assertSubdivMiddenSchoolHolidayName(name, range(2014, 2031))
        # Six weeks, so 44 days from the Saturday before them.
        self.assertSubdivMiddenSchoolHolidayNameCount(name, 44, range(2014, 2031))

        self.assertSubdivZuidSchoolHolidayName(
            name,
            "2014-07-12",
            "2014-08-24",
            "2015-07-18",
            "2015-08-30",
            "2016-07-23",
            "2016-09-04",
            "2017-07-15",
            "2017-08-27",
            "2018-07-07",
            "2018-08-19",
            "2019-07-06",
            "2019-08-18",
            "2020-07-11",
            "2020-08-23",
            "2021-07-24",
            "2021-09-05",
            "2022-07-23",
            "2022-09-04",
            "2023-07-15",
            "2023-08-27",
            "2024-07-06",
            "2024-08-18",
            "2025-07-05",
            "2025-08-17",
            "2026-07-11",
            "2026-08-23",
            "2027-07-24",
            "2027-09-05",
            "2028-07-22",
            "2028-09-03",
            "2029-07-14",
            "2029-08-26",
            "2030-07-06",
            "2030-08-18",
        )
        self.assertNoSubdivZuidSchoolHoliday(
            "2014-07-11",
            "2014-08-25",
            "2030-07-05",
            "2030-08-19",
        )
        self.assertSubdivZuidSchoolHolidayName(name, range(2014, 2031))
        # Six weeks, so 44 days from the Saturday before them.
        self.assertSubdivZuidSchoolHolidayNameCount(name, 44, range(2014, 2031))

    def test_school_christmas_break(self):
        name = "Kerstvakantie"
        self.assertNoHolidayName(name)
        # Nationwide across European Netherlands regions.
        for region in ("Midden", "Noord", "Zuid"):
            holidays = self.subdiv_school_holidays[region]
            self.assertHolidayName(
                name,
                holidays,
                "2014-01-05",
                "2014-12-20",
                "2015-01-04",
                "2015-12-19",
                "2016-01-03",
                "2016-12-24",
                "2017-01-08",
                "2017-12-23",
                "2018-01-07",
                "2018-12-22",
                "2019-01-06",
                "2019-12-21",
                "2020-01-05",
                "2020-12-19",
                "2021-01-03",
                "2021-12-25",
                "2022-01-09",
                "2022-12-24",
                "2023-01-08",
                "2023-12-23",
                "2024-01-07",
                "2024-12-21",
                "2025-01-05",
                "2025-12-20",
                "2026-01-04",
                "2026-12-19",
                "2027-01-03",
                "2027-12-25",
                "2028-01-09",
                "2028-12-23",
                "2029-01-07",
                "2029-12-22",
                "2030-01-06",
            )
            self.assertNoHoliday(
                holidays,
                "2014-01-06",
                "2014-12-19",
                "2030-01-07",
                "2030-12-20",
            )
            self.assertHolidayName(name, holidays, range(2014, 2031))
            # Two weeks, split between the calendar years they span.
            self.assertHolidayNameCount(name, 10, holidays, 2021, 2027)
            self.assertHolidayNameCount(name, 11, holidays, 2016)
            self.assertHolidayNameCount(
                name,
                17,
                holidays,
                range(2014, 2016),
                range(2017, 2020),
                range(2022, 2024),
                range(2025, 2027),
                range(2029, 2031),
            )
            self.assertHolidayNameCount(name, 18, holidays, 2020, 2024, 2028)

    def test_school_may_break(self):
        name = "Meivakantie"
        self.assertNoHolidayName(name)
        # Nationwide across European Netherlands regions.
        for region in ("Midden", "Noord", "Zuid"):
            holidays = self.subdiv_school_holidays[region]
            self.assertHolidayName(
                name,
                holidays,
                "2014-04-26",
                "2014-05-05",
                "2015-05-02",
                "2015-05-10",
                "2016-04-30",
                "2016-05-08",
                "2017-04-22",
                "2017-04-30",
                "2018-04-28",
                "2018-05-06",
                "2019-04-27",
                "2019-05-05",
                "2020-04-25",
                "2020-05-03",
                "2021-05-01",
                "2021-05-09",
                "2022-04-30",
                "2022-05-08",
                "2023-04-29",
                "2023-05-07",
                "2024-04-27",
                "2024-05-05",
                "2025-04-26",
                "2025-05-04",
                "2026-04-25",
                "2026-05-03",
                "2027-04-24",
                "2027-05-02",
                "2028-04-29",
                "2028-05-07",
                "2029-04-28",
                "2029-05-06",
                "2030-04-27",
                "2030-05-05",
            )
            self.assertNoHoliday(
                holidays,
                "2014-04-25",
                "2014-05-06",
                "2030-04-26",
                "2030-05-06",
            )
            self.assertHolidayName(name, holidays, range(2014, 2031))
            # One week, extended through Liberation Day in 2014.
            self.assertHolidayNameCount(name, 9, holidays, range(2015, 2031))
            self.assertHolidayNameCount(name, 10, holidays, 2014)

    def test_remembrance_of_the_dead(self):
        name = "Dodenherdenking"
        self.assertNoHolidayName(name)
        self.assertUnofficialHolidayName(name, (f"{year}-05-04" for year in self.full_range))

    def test_mothers_day(self):
        name = "Moederdag"
        self.assertNoHolidayName(name)
        self.assertUnofficialHolidayName(
            name,
            "2020-05-10",
            "2021-05-09",
            "2022-05-08",
            "2023-05-14",
            "2024-05-12",
            "2025-05-11",
        )
        self.assertUnofficialHolidayName(name, self.full_range)

    def test_fathers_day(self):
        name = "Vaderdag"
        self.assertNoHolidayName(name)
        self.assertUnofficialHolidayName(
            name,
            "2020-06-21",
            "2021-06-20",
            "2022-06-19",
            "2023-06-18",
            "2024-06-16",
            "2025-06-15",
        )
        self.assertUnofficialHolidayName(name, self.full_range)

    def test_st_nicholas_eve(self):
        name = "Sinterklaasavond"
        self.assertNoHolidayName(name)
        self.assertUnofficialHolidayName(name, (f"{year}-12-05" for year in self.full_range))

    def test_new_years_eve(self):
        name = "Oudejaarsdag"
        self.assertNoHolidayName(name)
        self.assertUnofficialHolidayName(name, (f"{year}-12-31" for year in self.full_range))

    def test_subdiv_aruba(self):
        years = range(1955, self.end_year)
        for observed in (True, False):
            self.assertEqual(
                dict(Netherlands(subdiv="AW", years=years, observed=observed, language="en_US")),
                dict(Aruba(years=years, observed=observed, language="en_US")),
            )

        self.assertEqual(
            dict(country_holidays("NL", subdiv="AW", years=2023)),
            dict(country_holidays("AW", years=2023)),
        )
        self.assertEqual(
            dict(Netherlands(subdiv="Aruba", years=years, language="nl")),
            dict(Aruba(years=years, language="nl")),
        )

        # Native language (pap_AW) and all supported AW translations work via NL(subdiv="AW").
        for lang, expected_jan_25 in (
            ("pap_AW", "Dia di Betico"),
            ("nl", "Beticodag"),
            ("en_US", "Betico Day"),
            ("uk", "День Бетіко"),
        ):
            self.assertEqual(
                Netherlands(subdiv="AW", years=2023, language=lang)["2023-01-25"],
                expected_jan_25,
            )

        # Mainland Netherlands holidays must not leak into Aruba.
        nl_aw_all = Netherlands(
            subdiv="AW",
            years=2025,
            categories=Netherlands.supported_categories,
            language="nl",
        )
        self.assertEqual(dict(nl_aw_all), dict(Aruba(years=2025, language="nl")))
        self.assertNoHoliday(
            nl_aw_all,
            "2025-05-04",
            "2025-05-05",
            "2025-06-08",
            "2025-06-09",
            "2025-12-05",
            "2025-12-31",
        )

        # Lazy year expansion and dynamic attribute updates.
        nl_aw_lazy = Netherlands(subdiv="AW", language="en_US")
        self.assertIn("1955-01-01", nl_aw_lazy)
        self.assertIn("2022-05-02", nl_aw_lazy)
        self.assertNotIn("1954-01-01", nl_aw_lazy)
        nl_aw_lazy.observed = False
        self.assertIn("2022-05-01", nl_aw_lazy)
        self.assertNotIn("2022-05-02", nl_aw_lazy)

    def test_subdiv_curacao(self):
        years = range(1955, self.end_year)
        for observed in (True, False):
            for categories in (PUBLIC, HALF_DAY, (PUBLIC, HALF_DAY)):
                self.assertEqual(
                    dict(
                        Netherlands(
                            subdiv="CW",
                            years=years,
                            observed=observed,
                            categories=categories,
                            language="en_US",
                        )
                    ),
                    dict(
                        Curacao(
                            years=years,
                            observed=observed,
                            categories=categories,
                            language="en_US",
                        )
                    ),
                )

        self.assertEqual(
            dict(country_holidays("NL", subdiv="CW", years=2023)),
            dict(country_holidays("CW", years=2023)),
        )
        for alias in ("Curaçao", "Curacao"):
            self.assertEqual(
                dict(Netherlands(subdiv=alias, years=years, categories=(PUBLIC, HALF_DAY))),
                dict(Curacao(years=years, categories=(PUBLIC, HALF_DAY))),
            )

        # Native language (pap_CW) and all supported CW translations work via NL(subdiv="CW").
        for lang, expected_oct_10 in (
            ("pap_CW", "Dia di Pais Kòrsou"),
            ("nl", "Dag van Land Curaçao"),
            ("en_US", "Curaçao Day"),
            ("uk", "День Кюрасао"),
        ):
            self.assertEqual(
                Netherlands(subdiv="CW", years=2023, language=lang)["2023-10-10"],
                expected_oct_10,
            )

        # Historical rules and mainland isolation.
        nl_cw_all = Netherlands(
            subdiv="CW",
            years=(2009, 2010, 2025),
            categories=Netherlands.supported_categories,
            language="nl",
        )
        self.assertEqual(
            dict(nl_cw_all),
            dict(Curacao(years=(2009, 2010, 2025), categories=(HALF_DAY, PUBLIC), language="nl")),
        )
        self.assertIn("2009-05-31", nl_cw_all)  # Domingo di Pentekòstès (<= 2009).
        self.assertIn("2009-12-15", nl_cw_all)  # Dia di Reino (2008-2009).
        self.assertIn("2010-10-10", nl_cw_all)  # Dia di Pais Kòrsou (>= 2010).
        self.assertIn("2010-12-31", nl_cw_all)  # Vispu di Aña Nobo (HALF_DAY >= 2010).
        self.assertNoHoliday(
            nl_cw_all,
            "2025-05-04",
            "2025-05-05",
            "2025-06-08",
            "2025-06-09",
            "2025-12-05",
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2022-01-01", "Nieuwjaarsdag"),
            ("2022-01-25", "Beticodag"),
            ("2022-02-28", "Carnavalsmaandag; De maandag na de Grote Karnaval"),
            ("2022-03-18", "Nationale vlag en volkslied"),
            ("2022-04-15", "Goede vrijdag"),
            ("2022-04-17", "Eerste paasdag; Paasdag"),
            ("2022-04-18", "Tweede paasdag"),
            ("2022-04-27", "Koningsdag"),
            ("2022-05-02", "Dag van de Arbeid"),
            ("2022-05-04", "Dodenherdenking"),
            ("2022-05-05", "Bevrijdingsdag"),
            ("2022-05-08", "Moederdag"),
            ("2022-05-26", "Hemelvaartsdag"),
            ("2022-06-05", "Eerste pinksterdag"),
            ("2022-06-06", "Tweede pinksterdag"),
            ("2022-06-19", "Vaderdag"),
            ("2022-07-02", "Nationale vlag en volkslied"),
            ("2022-10-10", "Dag van Land Curaçao"),
            ("2022-12-05", "Sinterklaasavond"),
            ("2022-12-25", "Eerste kerstdag"),
            ("2022-12-26", "Tweede kerstdag"),
            ("2022-12-31", "Oudejaarsavond; Oudejaarsdag"),
            categories=(HALF_DAY, OPTIONAL, PUBLIC, UNOFFICIAL),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2022-01-01", "New Year's Day"),
            ("2022-01-25", "Betico Day"),
            ("2022-02-28", "Carnival Monday"),
            ("2022-03-18", "National Anthem and Flag Day"),
            ("2022-04-15", "Good Friday"),
            ("2022-04-17", "Easter Sunday"),
            ("2022-04-18", "Easter Monday"),
            ("2022-04-27", "King's Day"),
            ("2022-05-02", "Labor Day"),
            ("2022-05-04", "Remembrance of the Dead"),
            ("2022-05-05", "Liberation Day"),
            ("2022-05-08", "Mother's Day"),
            ("2022-05-26", "Ascension Day"),
            ("2022-06-05", "Pentecost"),
            ("2022-06-06", "Pentecost Monday"),
            ("2022-06-19", "Father's Day"),
            ("2022-07-02", "National Anthem and Flag Day"),
            ("2022-10-10", "Curaçao Day"),
            ("2022-12-05", "Saint Nicholas' Eve"),
            ("2022-12-25", "Christmas Day"),
            ("2022-12-26", "Second Day of Christmas"),
            ("2022-12-31", "New Year's Eve"),
            categories=(HALF_DAY, OPTIONAL, PUBLIC, UNOFFICIAL),
        )

    def test_l10n_fy(self):
        self.assertLocalizedHolidays(
            "fy",
            ("2022-01-01", "Aña Nobo; Nijjiersdei"),
            ("2022-01-25", "Dia di Betico"),
            ("2022-02-28", "Dialuna despues di Carnaval Grandi"),
            ("2022-03-18", "Dia di Himno y Bandera"),
            ("2022-04-15", "Bierna Santo; Bièrnèsantu; Goedfreed"),
            ("2022-04-17", "Pasku di Resurekshon; Peaskesnein"),
            (
                "2022-04-18",
                "Di dos dia di Pasco di Resureccion; "
                "Di dos dia di Pasku di Resurekshon; Peaskemoandei",
            ),
            ("2022-04-27", "Dia di Rey; Keningsdei"),
            ("2022-05-02", "Dia di Obrero"),
            ("2022-05-04", "Deadebetinking"),
            ("2022-05-05", "Befrijingsdei"),
            ("2022-05-08", "Memmedei"),
            ("2022-05-26", "Dia di Asenshon; Dia di Asuncion; Himelfeartsdei"),
            ("2022-06-05", "Pinkstersnein"),
            ("2022-06-06", "Pinkstermoandei"),
            ("2022-06-19", "Heitedei"),
            ("2022-07-02", "Dia di Himno i Bandera"),
            ("2022-10-10", "Dia di Pais Kòrsou"),
            ("2022-12-05", "Sinteklaasjûn"),
            ("2022-12-25", "Eerste Krystdei; Pasco di Nacemento; Pasku di Nasementu"),
            (
                "2022-12-26",
                "Di dos dia di Pasco di Nacemento; "
                "Di dos dia di Pasku di Nasementu; Twadde Krystdei",
            ),
            ("2022-12-31", "Aldjiersdei; Vispu di Aña Nobo"),
            categories=(HALF_DAY, OPTIONAL, PUBLIC, UNOFFICIAL),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2022-01-01", "Aña Nobo; วันขึ้นปีใหม่"),
            ("2022-01-25", "Dia di Betico"),
            ("2022-02-28", "Dialuna despues di Carnaval Grandi"),
            ("2022-03-18", "Dia di Himno y Bandera"),
            ("2022-04-15", "Bierna Santo; Bièrnèsantu; วันศุกร์ประเสริฐ"),
            ("2022-04-17", "Pasku di Resurekshon; วันอาทิตย์อีสเตอร์"),
            (
                "2022-04-18",
                "Di dos dia di Pasco di Resureccion; "
                "Di dos dia di Pasku di Resurekshon; วันจันทร์อีสเตอร์",
            ),
            ("2022-04-27", "Dia di Rey; วันเฉลิมพระชนมพรรษาสมเด็จพระราชาธิบดี"),
            ("2022-05-02", "Dia di Obrero"),
            ("2022-05-04", "วันรำลึกแห่งชาติ"),
            ("2022-05-05", "วันประกาศอิสรภาพ"),
            ("2022-05-08", "วันแม่"),
            ("2022-05-26", "Dia di Asenshon; Dia di Asuncion; วันสมโภชพระเยซูเจ้าเสด็จขึ้นสวรรค์"),
            ("2022-06-05", "วันสมโภชพระจิตเจ้า"),
            ("2022-06-06", "วันจันทร์หลังวันสมโภชพระจิตเจ้า"),
            ("2022-06-19", "วันพ่อ"),
            ("2022-07-02", "Dia di Himno i Bandera"),
            ("2022-10-10", "Dia di Pais Kòrsou"),
            ("2022-12-05", "วันก่อนวันนักบุญนิโคลัส"),
            ("2022-12-25", "Pasco di Nacemento; Pasku di Nasementu; วันคริสต์มาสวันแรก"),
            (
                "2022-12-26",
                "Di dos dia di Pasco di Nacemento; "
                "Di dos dia di Pasku di Nasementu; วันคริสต์มาสวันที่สอง",
            ),
            ("2022-12-31", "Vispu di Aña Nobo; วันสิ้นปี"),
            categories=(HALF_DAY, OPTIONAL, PUBLIC, UNOFFICIAL),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2022-01-01", "Новий рік"),
            ("2022-01-25", "День Бетіко"),
            ("2022-02-28", "Карнавальний понеділок"),
            ("2022-03-18", "День державного гімну та прапора"),
            ("2022-04-15", "Страсна пʼятниця"),
            ("2022-04-17", "Великдень"),
            ("2022-04-18", "Великодній понеділок"),
            ("2022-04-27", "День короля"),
            ("2022-05-02", "День праці"),
            ("2022-05-04", "День памʼяті загиблих"),
            ("2022-05-05", "День визволення"),
            ("2022-05-08", "День матері"),
            ("2022-05-26", "Вознесіння Господнє"),
            ("2022-06-05", "Пʼятидесятниця"),
            ("2022-06-06", "Другий день Пʼятидесятниці"),
            ("2022-06-19", "День батька"),
            ("2022-07-02", "День державного гімну та прапора"),
            ("2022-10-10", "День Кюрасао"),
            ("2022-12-05", "Переддень Дня святого Миколая"),
            ("2022-12-25", "Різдво Христове"),
            ("2022-12-26", "Другий день Різдва"),
            ("2022-12-31", "Переддень Нового року"),
            categories=(HALF_DAY, OPTIONAL, PUBLIC, UNOFFICIAL),
        )

    def _assert_school_l10n(self, language, *expected):
        for subdiv, dt, name in expected:
            self.assertHolidayName(
                name,
                Netherlands(subdiv=subdiv, years=2026, language=language, categories=SCHOOL),
                dt,
            )

    def test_l10n_default_school(self):
        self._assert_school_l10n(
            None,
            ("Noord", "2026-01-01", "Kerstvakantie"),
            ("Noord", "2026-02-21", "Voorjaarsvakantie"),
            ("Noord", "2026-04-25", "Meivakantie"),
            ("Noord", "2026-07-04", "Zomervakantie"),
            ("Midden", "2026-07-18", "Zomervakantie"),
            ("Zuid", "2026-07-11", "Zomervakantie"),
            ("Noord", "2026-10-10", "Herfstvakantie"),
        )

    def test_l10n_en_us_school(self):
        self._assert_school_l10n(
            "en_US",
            ("Noord", "2026-01-01", "Christmas Break"),
            ("Noord", "2026-02-21", "Spring Break"),
            ("Noord", "2026-04-25", "May Break"),
            ("Noord", "2026-07-04", "Summer Break"),
            ("Midden", "2026-07-18", "Summer Break"),
            ("Zuid", "2026-07-11", "Summer Break"),
            ("Noord", "2026-10-10", "Autumn Break"),
        )

    def test_l10n_fy_school(self):
        self._assert_school_l10n(
            "fy",
            ("Noord", "2026-01-01", "Krystfakânsje"),
            ("Noord", "2026-02-21", "Foarjiersfakânsje"),
            ("Noord", "2026-04-25", "Maaiefakânsje"),
            ("Noord", "2026-07-04", "Simmerfakânsje"),
            ("Midden", "2026-07-18", "Simmerfakânsje"),
            ("Zuid", "2026-07-11", "Simmerfakânsje"),
            ("Noord", "2026-10-10", "Hjerstfakânsje"),
        )

    def test_l10n_th_school(self):
        self._assert_school_l10n(
            "th",
            ("Noord", "2026-01-01", "ปิดเทอมคริสต์มาส"),
            ("Noord", "2026-02-21", "ปิดเทอมฤดูใบไม้ผลิ"),
            ("Noord", "2026-04-25", "ปิดเทอมเดือนพฤษภาคม"),
            ("Noord", "2026-07-04", "ปิดเทอมฤดูร้อน"),
            ("Midden", "2026-07-18", "ปิดเทอมฤดูร้อน"),
            ("Zuid", "2026-07-11", "ปิดเทอมฤดูร้อน"),
            ("Noord", "2026-10-10", "ปิดเทอมฤดูใบไม้ร่วง"),
        )

    def test_l10n_uk_school(self):
        self._assert_school_l10n(
            "uk",
            ("Noord", "2026-01-01", "Різдвяні канікули"),
            ("Noord", "2026-02-21", "Весняні канікули"),
            ("Noord", "2026-04-25", "Травневі канікули"),
            ("Noord", "2026-07-04", "Літні канікули"),
            ("Midden", "2026-07-18", "Літні канікули"),
            ("Zuid", "2026-07-11", "Літні канікули"),
            ("Noord", "2026-10-10", "Осінні канікули"),
        )
