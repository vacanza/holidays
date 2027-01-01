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

from holidays.countries.burkina_faso import BurkinaFaso
from tests.common import CommonCountryTests


class TestBurkinaFaso(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(BurkinaFaso)

    def test_new_years_day(self):
        name = "New Year's Day"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(name, (f"{year}-01-01" for year in self.full_range))
        obs_dts = (
            "2012-01-02",
            "2017-01-02",
            "2023-01-02",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)
        self.assertNoHolidayName(name_observed, range(2026, self.end_year))

    def test_observed_since(self):
        self.assertNotIn("2023-01-02", BurkinaFaso(years=2023, observed_since=2024))
        self.assertIn("2023-01-02", BurkinaFaso(years=2023, observed_since=2023))
        self.assertIn("2023-01-02", BurkinaFaso(years=2023))
        self.assertNotIn("2023-01-02", BurkinaFaso(years=2023, observed=False))
        self.assertNotIn("2026-03-09", BurkinaFaso(years=2026, observed_since=2023))
        self.assertIn("2026-03-08", BurkinaFaso(years=2026, observed_since=2023))

    def test_revolution_day(self):
        name = "Revolution Day"
        self.assertHolidayName(name, (f"{year}-01-03" for year in range(1967, 2027)))
        self.assertNoHolidayName(name, range(self.start_year, 1967))
        self.assertNoHolidayName(name, range(2027, self.end_year))
        obs_dts = (
            "2010-01-04",
            "2016-01-04",
            "2021-01-04",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_international_womens_day(self):
        name = "International Women's Day"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(name, (f"{year}-03-08" for year in self.full_range))
        obs_dts = (
            "2015-03-09",
            "2020-03-09",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)
        self.assertNoHolidayName(name_observed, range(2026, self.end_year))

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
        self.assertHolidayName(name, range(self.start_year, 2026))
        self.assertNoHolidayName(name, range(2026, self.end_year))

    def test_labor_day(self):
        name = "Labour Day"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(name, (f"{year}-05-01" for year in self.full_range))
        obs_dts = (
            "2011-05-02",
            "2016-05-02",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)
        self.assertNoHolidayName(name_observed, range(2026, self.end_year))

    def test_customs_and_traditions_day(self):
        name = "Customs and Traditions Day"
        self.assertHolidayName(name, (f"{year}-05-15" for year in range(2024, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2024))

    def test_independence_day(self):
        name = "Independence Day"
        self.assertHolidayName(name, (f"{year}-08-05" for year in range(self.start_year, 2026)))
        self.assertNoHolidayName(name, range(2026, self.end_year))
        obs_dts = (
            "2012-08-06",
            "2018-08-06",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_assumption_day(self):
        name = "Assumption Day"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(name, (f"{year}-08-15" for year in self.full_range))
        obs_dts = (
            "2010-08-16",
            "2021-08-16",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)
        self.assertNoHolidayName(name_observed, range(2026, self.end_year))

    def test_martyrs_day(self):
        name = "Martyrs' Day"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(name, (f"{year}-10-31" for year in range(2016, 2026)))
        self.assertNoHolidayName(name, range(self.start_year, 2016))
        self.assertNoHolidayName(name, range(2026, self.end_year))
        obs_dts = ("2021-11-01",)
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoNonObservedHolidayName(name_observed, obs_dts)

    def test_all_saints_day(self):
        name = "All Saints' Day"
        self.assertHolidayName(name, (f"{year}-11-01" for year in range(self.start_year, 2026)))
        self.assertNoHolidayName(name, range(2026, self.end_year))
        obs_dts = (
            "2015-11-02",
            "2020-11-02",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_national_day(self):
        name = "National Day"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(name, (f"{year}-12-11" for year in self.full_range))
        obs_dts = (
            "2011-12-12",
            "2022-12-12",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)
        self.assertNoHolidayName(name_observed, range(2026, self.end_year))

    def test_christmas_day(self):
        name = "Christmas Day"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(name, (f"{year}-12-25" for year in self.full_range))
        obs_dts = (
            "2011-12-26",
            "2016-12-26",
            "2022-12-26",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)
        self.assertNoHolidayName(name_observed, range(2026, self.end_year))

    def test_eid_al_fitr(self):
        name = "Eid al-Fitr"
        self.assertHolidayName(
            name,
            "2014-07-29",
            "2015-07-18",
            "2016-07-07",
            "2017-06-26",
            "2026-03-20",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_eid_al_adha(self):
        name = "Eid al-Adha"
        self.assertHolidayName(
            name,
            "2014-10-05",
            "2015-09-24",
            "2016-09-13",
            "2017-09-02",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_prophets_birthday(self):
        name = "Mawlid"
        self.assertHolidayName(
            name,
            "2014-01-14",
            "2015-01-03",
            "2015-12-24",
            "2016-12-12",
            "2017-12-01",
            "2026-08-26",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2024-01-01", "New Year's Day"),
            ("2024-01-03", "Revolution Day"),
            ("2024-03-08", "International Women's Day"),
            ("2024-04-01", "Easter Monday"),
            ("2024-04-10", "Eid al-Fitr"),
            ("2024-05-01", "Labour Day"),
            ("2024-05-09", "Ascension Day"),
            ("2024-05-15", "Customs and Traditions Day"),
            ("2024-06-16", "Eid al-Adha (estimated)"),
            ("2024-08-05", "Independence Day"),
            ("2024-08-15", "Assumption Day"),
            ("2024-09-15", "Mawlid (estimated)"),
            ("2024-10-31", "Martyrs' Day"),
            ("2024-11-01", "All Saints' Day"),
            ("2024-12-11", "National Day"),
            ("2024-12-25", "Christmas Day"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2024-01-01", "New Year's Day"),
            ("2024-01-03", "Revolution Day"),
            ("2024-03-08", "International Women's Day"),
            ("2024-04-01", "Easter Monday"),
            ("2024-04-10", "Eid al-Fitr"),
            ("2024-05-01", "Labor Day"),
            ("2024-05-09", "Ascension Day"),
            ("2024-05-15", "Customs and Traditions Day"),
            ("2024-06-16", "Eid al-Adha (estimated)"),
            ("2024-08-05", "Independence Day"),
            ("2024-08-15", "Assumption Day"),
            ("2024-09-15", "Prophet's Birthday (estimated)"),
            ("2024-10-31", "Martyrs' Day"),
            ("2024-11-01", "All Saints' Day"),
            ("2024-12-11", "National Day"),
            ("2024-12-25", "Christmas Day"),
        )

    def test_l10n_fr(self):
        self.assertLocalizedHolidays(
            "fr",
            ("2024-01-01", "Jour de l'An"),
            ("2024-01-03", "Soulèvement populaire"),
            ("2024-03-08", "Journée internationale de la femme"),
            ("2024-04-01", "Lundi de Pâques"),
            ("2024-04-10", "Jour de Ramadan"),
            ("2024-05-01", "Fête du travail"),
            ("2024-05-09", "Ascension"),
            ("2024-05-15", "Journée des coutumes et traditions"),
            ("2024-06-16", "Jour de Tabaski (estimé)"),
            ("2024-08-05", "Proclamation de l'Indépendance"),
            ("2024-08-15", "Assomption"),
            ("2024-09-15", "Mouloud (estimé)"),
            ("2024-10-31", "Journée nationale des martyrs"),
            ("2024-11-01", "Toussaint"),
            ("2024-12-11", "Fête nationale"),
            ("2024-12-25", "Jour de Noël"),
        )
