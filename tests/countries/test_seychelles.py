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

from holidays.countries.seychelles import Seychelles
from tests.common import CommonCountryTests


class TestSeychelles(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Seychelles)

    def test_special_holidays(self):
        self.assertHoliday(
            "2007-05-12",
            "2011-05-21",
            "2011-10-01",
            "2015-12-05",
            "2015-12-18",
            "2016-09-10",
            "2019-03-07",
            "2020-01-03",
            "2020-10-24",
            "2020-10-26",
            "2025-09-27",
            "2025-10-11",
            "2025-10-13",
            "2025-10-27",
            "2026-02-01",
            "2026-06-30",
        )

    def test_special_holidays_observed(self):
        name = "Abolition of Slavery Day"
        self.assertHolidayName(name, "2026-02-01")
        self.assertHolidayName(f"{name} (observed)", "2026-02-02")
        self.assertNoHolidayName(name, range(self.start_year, 2026), range(2027, self.end_year))
        self.assertNoHolidayName(
            f"{name} (observed)", range(self.start_year, 2026), range(2027, self.end_year)
        )

    def test_new_years_day(self):
        self.assertHolidayName("New Year's Day", (f"{year}-01-01" for year in self.full_range))

    def test_new_year_holiday(self):
        name = "New Year Holiday"
        self.assertHolidayName(name, (f"{year}-01-02" for year in self.full_range))
        obs_dts = (
            "2000-01-03",
            "2005-01-03",
            "2011-01-03",
            "2022-01-03",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_good_friday(self):
        name = "Good Friday"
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

    def test_easter_saturday(self):
        name = "Easter Saturday"
        self.assertHolidayName(
            name,
            "2020-04-11",
            "2021-04-03",
            "2022-04-16",
            "2023-04-08",
            "2024-03-30",
            "2025-04-19",
        )
        self.assertHolidayName(name, self.full_range)

    def test_easter_monday(self):
        name = "Easter Monday"
        self.assertHolidayName(
            name,
            "2020-04-13",
            "2021-04-05",
            "2022-04-18",
            "2023-04-10",
            "2024-04-01",
            "2025-04-21",
        )
        self.assertHolidayName(name, range(2017, self.end_year))
        self.assertNoHolidayName(name, range(self.start_year, 2017))

    def test_labor_day(self):
        name = "Labour Day"
        self.assertHolidayName(name, (f"{year}-05-01" for year in self.full_range))
        obs_dts = (
            "2005-05-02",
            "2011-05-02",
            "2016-05-02",
            "2022-05-02",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_corpus_christi(self):
        name = "The Fete Dieu"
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

    def test_liberation_day(self):
        name = "Liberation Day"
        self.assertHolidayName(name, (f"{year}-06-05" for year in range(self.start_year, 2017)))
        self.assertNoHolidayName(name, range(2017, self.end_year))
        obs_dts = (
            "2005-06-06",
            "2011-06-06",
            "2016-06-06",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_national_day_and_constitution_day(self):
        name_1994 = "National Day"
        name_2015 = "Constitution Day"
        self.assertHolidayName(
            name_1994, (f"{year}-06-18" for year in range(self.start_year, 2015))
        )
        self.assertHolidayName(name_2015, (f"{year}-06-18" for year in range(2015, self.end_year)))
        self.assertNoHolidayName(name_1994, range(2015, self.end_year))
        self.assertNoHolidayName(name_2015, range(self.start_year, 2015))
        obs_dts_1994 = (
            "2000-06-19",
            "2006-06-19",
        )
        obs_dts_2015 = (
            "2017-06-19",
            "2023-06-19",
        )
        self.assertHolidayName(f"{name_1994} (observed)", obs_dts_1994)
        self.assertHolidayName(f"{name_2015} (observed)", obs_dts_2015)
        self.assertNoNonObservedHoliday(obs_dts_1994, obs_dts_2015)

    def test_independence_day(self):
        name_1994 = "Independence Day"
        name_2015 = "Independence (National) Day"
        self.assertHolidayName(
            name_1994, (f"{year}-06-29" for year in range(self.start_year, 2015))
        )
        self.assertHolidayName(name_2015, (f"{year}-06-29" for year in range(2015, self.end_year)))
        self.assertNoHolidayName(name_1994, range(2015, self.end_year))
        self.assertNoHolidayName(name_2015, range(self.start_year, 2015))
        obs_dts_1994 = (
            "2003-06-30",
            "2008-06-30",
            "2014-06-30",
        )
        obs_dts_2015 = ("2025-06-30",)
        self.assertHolidayName(f"{name_1994} (observed)", obs_dts_1994)
        self.assertHolidayName(f"{name_2015} (observed)", obs_dts_2015)
        self.assertNoNonObservedHoliday(obs_dts_1994, obs_dts_2015)

    def test_assumption_day(self):
        name = "Assumption Day"
        self.assertHolidayName(name, (f"{year}-08-15" for year in self.full_range))
        obs_dts = (
            "2004-08-16",
            "2010-08-16",
            "2021-08-16",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_all_saints_day(self):
        name = "All Saints Day"
        self.assertHolidayName(name, (f"{year}-11-01" for year in self.full_range))
        obs_dts = (
            "2009-11-02",
            "2015-11-02",
            "2020-11-02",
            "2026-11-02",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_immaculate_conception(self):
        name = "The Feast of the Immaculate Conception"
        self.assertHolidayName(name, (f"{year}-12-08" for year in self.full_range))
        obs_dts = (
            "2002-12-09",
            "2013-12-09",
            "2019-12-09",
            "2024-12-09",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_christmas_day(self):
        name = "Christmas Day"
        self.assertHolidayName(name, (f"{year}-12-25" for year in self.full_range))
        obs_dts = (
            "2005-12-26",
            "2011-12-26",
            "2016-12-26",
            "2022-12-26",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_2009(self):
        # https://web.archive.org/web/20091208104016/https://www.cbs.sc/PublicHolidays.html
        self.assertHolidaysInYear(
            2009,
            ("2009-01-01", "New Year's Day"),
            ("2009-01-02", "New Year Holiday"),
            ("2009-04-10", "Good Friday"),
            ("2009-04-11", "Easter Saturday"),
            ("2009-05-01", "Labour Day"),
            ("2009-06-05", "Liberation Day"),
            ("2009-06-11", "The Fete Dieu"),
            ("2009-06-18", "National Day"),
            ("2009-06-29", "Independence Day"),
            ("2009-08-15", "Assumption Day"),
            ("2009-11-01", "All Saints Day"),
            ("2009-11-02", "All Saints Day (observed)"),
            ("2009-12-08", "The Feast of the Immaculate Conception"),
            ("2009-12-25", "Christmas Day"),
        )

    def test_2012(self):
        # https://web.archive.org/web/20121023221205/https://www.cbs.sc/PublicHolidays.html
        self.assertHolidaysInYear(
            2012,
            ("2012-01-01", "New Year's Day"),
            ("2012-01-02", "New Year Holiday"),
            ("2012-04-06", "Good Friday"),
            ("2012-04-07", "Easter Saturday"),
            ("2012-05-01", "Labour Day"),
            ("2012-06-05", "Liberation Day"),
            ("2012-06-07", "The Fete Dieu"),
            ("2012-06-18", "National Day"),
            ("2012-06-29", "Independence Day"),
            ("2012-08-15", "Assumption Day"),
            ("2012-11-01", "All Saints Day"),
            ("2012-12-08", "The Feast of the Immaculate Conception"),
            ("2012-12-25", "Christmas Day"),
        )

    def test_2019(self):
        # https://web.archive.org/web/20191029202210/http://cbs.sc/PublicHolidays.html
        self.assertHolidaysInYear(
            2019,
            ("2019-01-01", "New Year's Day"),
            ("2019-01-02", "New Year Holiday"),
            ("2019-03-07", "Funeral of the Former President France Albert René"),
            ("2019-04-19", "Good Friday"),
            ("2019-04-20", "Easter Saturday"),
            ("2019-04-22", "Easter Monday"),
            ("2019-05-01", "Labour Day"),
            ("2019-06-20", "The Fete Dieu"),
            ("2019-06-18", "Constitution Day"),
            ("2019-06-29", "Independence (National) Day"),
            ("2019-08-15", "Assumption Day"),
            ("2019-11-01", "All Saints Day"),
            ("2019-12-08", "The Feast of the Immaculate Conception"),
            ("2019-12-09", "The Feast of the Immaculate Conception (observed)"),
            ("2019-12-25", "Christmas Day"),
        )

    def test_2021(self):
        # https://web.archive.org/web/20211206090711/https://www.cbs.sc/PublicHolidays.html
        self.assertHolidaysInYear(
            2021,
            ("2021-01-01", "New Year's Day"),
            ("2021-01-02", "New Year Holiday"),
            ("2021-04-02", "Good Friday"),
            ("2021-04-03", "Easter Saturday"),
            ("2021-04-05", "Easter Monday"),
            ("2021-05-01", "Labour Day"),
            ("2021-06-03", "The Fete Dieu"),
            ("2021-06-18", "Constitution Day"),
            ("2021-06-29", "Independence (National) Day"),
            ("2021-08-15", "Assumption Day"),
            ("2021-08-16", "Assumption Day (observed)"),
            ("2021-11-01", "All Saints Day"),
            ("2021-12-08", "The Feast of the Immaculate Conception"),
            ("2021-12-25", "Christmas Day"),
        )

    def test_2023(self):
        # https://web.archive.org/web/20230318041823/https://www.cbs.sc/PublicHolidays.html
        self.assertHolidaysInYear(
            2023,
            ("2023-01-01", "New Year's Day"),
            ("2023-01-02", "New Year Holiday"),
            ("2023-04-07", "Good Friday"),
            ("2023-04-08", "Easter Saturday"),
            ("2023-04-10", "Easter Monday"),
            ("2023-05-01", "Labour Day"),
            ("2023-06-08", "The Fete Dieu"),
            ("2023-06-18", "Constitution Day"),
            ("2023-06-19", "Constitution Day (observed)"),
            ("2023-06-29", "Independence (National) Day"),
            ("2023-08-15", "Assumption Day"),
            ("2023-11-01", "All Saints Day"),
            ("2023-12-08", "The Feast of the Immaculate Conception"),
            ("2023-12-25", "Christmas Day"),
        )

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "New Year's Day"),
            ("2025-01-02", "New Year Holiday"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-19", "Easter Saturday"),
            ("2025-04-21", "Easter Monday"),
            ("2025-05-01", "Labour Day"),
            ("2025-06-18", "Constitution Day"),
            ("2025-06-19", "The Fete Dieu"),
            ("2025-06-29", "Independence (National) Day"),
            ("2025-06-30", "Independence (National) Day (observed)"),
            ("2025-08-15", "Assumption Day"),
            ("2025-09-27", "General Election Day"),
            ("2025-10-11", "Presidential Election Day"),
            ("2025-10-13", "Bridge Public Holiday"),
            ("2025-10-27", "Bridge Public Holiday"),
            ("2025-11-01", "All Saints Day"),
            ("2025-12-08", "The Feast of the Immaculate Conception"),
            ("2025-12-25", "Christmas Day"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "New Year's Day"),
            ("2026-01-02", "New Year Holiday"),
            ("2026-02-01", "Abolition of Slavery Day"),
            ("2026-02-02", "Abolition of Slavery Day (observed)"),
            ("2026-04-03", "Good Friday"),
            ("2026-04-04", "Easter Saturday"),
            ("2026-04-06", "Easter Monday"),
            ("2026-05-01", "Labour Day"),
            ("2026-06-04", "The Fete Dieu"),
            ("2026-06-18", "Constitution Day"),
            ("2026-06-29", "Independence (National) Day"),
            ("2026-06-30", "50th Anniversary of Independence"),
            ("2026-08-15", "Assumption Day"),
            ("2026-11-01", "All Saints Day"),
            ("2026-11-02", "All Saints Day (observed)"),
            ("2026-12-08", "The Feast of the Immaculate Conception"),
            ("2026-12-25", "Christmas Day"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2026-01-01", "New Year's Day"),
            ("2026-01-02", "New Year Holiday"),
            ("2026-02-01", "Abolition of Slavery Day"),
            ("2026-02-02", "Abolition of Slavery Day (observed)"),
            ("2026-04-03", "Good Friday"),
            ("2026-04-04", "Easter Saturday"),
            ("2026-04-06", "Easter Monday"),
            ("2026-05-01", "Labour Day"),
            ("2026-06-04", "The Fete Dieu"),
            ("2026-06-18", "Constitution Day"),
            ("2026-06-29", "Independence (National) Day"),
            ("2026-06-30", "50th Anniversary of Independence"),
            ("2026-08-15", "Assumption Day"),
            ("2026-11-01", "All Saints Day"),
            ("2026-11-02", "All Saints Day (observed)"),
            ("2026-12-08", "The Feast of the Immaculate Conception"),
            ("2026-12-25", "Christmas Day"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2026-01-01", "New Year's Day"),
            ("2026-01-02", "New Year Holiday"),
            ("2026-02-01", "Abolition of Slavery Day"),
            ("2026-02-02", "Abolition of Slavery Day (observed)"),
            ("2026-04-03", "Good Friday"),
            ("2026-04-04", "Easter Saturday"),
            ("2026-04-06", "Easter Monday"),
            ("2026-05-01", "Labor Day"),
            ("2026-06-04", "Corpus Christi"),
            ("2026-06-18", "Constitution Day"),
            ("2026-06-29", "Independence (National) Day"),
            ("2026-06-30", "50th Anniversary of Independence"),
            ("2026-08-15", "Assumption Day"),
            ("2026-11-01", "All Saints' Day"),
            ("2026-11-02", "All Saints' Day (observed)"),
            ("2026-12-08", "Immaculate Conception"),
            ("2026-12-25", "Christmas Day"),
        )

    def test_l10n_fr(self):
        self.assertLocalizedHolidays(
            "fr",
            ("2026-01-01", "Jour de l'an"),
            ("2026-01-02", "Congé du Nouvel An"),
            ("2026-02-01", "Journée de l'abolition de l'esclavage"),
            ("2026-02-02", "Journée de l'abolition de l'esclavage (observé)"),
            ("2026-04-03", "Vendredi saint"),
            ("2026-04-04", "Samedi saint"),
            ("2026-04-06", "Lundi de Pâques"),
            ("2026-05-01", "Fête du Travail"),
            ("2026-06-04", "Fête-Dieu"),
            ("2026-06-18", "Jour de la Constitution"),
            ("2026-06-29", "Jour de l'indépendance (Fête nationale)"),
            ("2026-06-30", "50e anniversaire de l'indépendance"),
            ("2026-08-15", "Assomption"),
            ("2026-11-01", "Toussaint"),
            ("2026-11-02", "Toussaint (observé)"),
            ("2026-12-08", "Immaculée Conception"),
            ("2026-12-25", "Noël"),
        )
