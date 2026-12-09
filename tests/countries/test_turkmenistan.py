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

from holidays.countries.turkmenistan import Turkmenistan
from tests.common import CommonCountryTests


class TestTurkmenistan(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Turkmenistan)

    def test_special_holidays(self):
        self.assertHolidayName(
            "Iş güni däl",
            "2021-01-02",
            "2025-12-11",
            "2025-12-13",
            "2026-09-28",
        )

    def test_new_years_day(self):
        name = "Täze ýyl"
        self.assertHolidayName(name, (f"{year}-01-01" for year in self.full_range))
        obs_dts = (
            "2012-01-02",
            "2017-01-02",
            "2023-01-02",
        )
        self.assertHolidayName(f"{name} (dynç güni)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_state_flag_day(self):
        name = "Türkmenistanyň Döwlet baýdagynyň güni"
        self.assertHolidayName(name, (f"{year}-02-19" for year in range(1995, 2018)))
        self.assertNoHolidayName(name, range(self.start_year, 1995), range(2018, self.end_year))
        obs_dts = (
            "2012-02-20",
            "2017-02-20",
        )
        self.assertHolidayName(f"{name} (dynç güni)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_womens_day(self):
        name = "Halkara zenanlar güni"
        self.assertHolidayName(
            name,
            (
                f"{year}-03-08"
                for year in (*range(self.start_year, 2001), *range(2008, self.end_year))
            ),
        )
        self.assertNoHolidayName(name, range(2001, 2008))
        obs_dts = (
            "2015-03-09",
            "2020-03-09",
            "2026-03-09",
        )
        self.assertHolidayName(f"{name} (dynç güni)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_spring_festival(self):
        name = "Milli bahar baýramy"
        self.assertHolidayName(
            name,
            (f"{year}-03-20" for year in range(2001, 2008)),
            (f"{year}-03-21" for year in self.full_range),
            (f"{year}-03-22" for year in self.full_range),
        )
        obs_dts = (
            "2010-03-23",
            "2015-03-23",
            "2020-03-23",
            "2021-03-23",
        )
        self.assertHolidayName(f"{name} (dynç güni)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_victory_day(self):
        name = "1941-1945-nji ýyllaryň Beýik Watançylyk urşunda ýeňiş güni"
        self.assertHolidayName(name, (f"{year}-05-09" for year in range(self.start_year, 2018)))
        self.assertNoHolidayName(name, range(2018, self.end_year))
        obs_dts = ("2010-05-10",)
        self.assertHolidayName(f"{name} (dynç güni)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_unity_and_revival_day(self):
        name = "Galkynyş, Agzybirlik we Magtymguly Pyragynyň şygryýet güni"
        self.assertHolidayName(name, (f"{year}-05-18" for year in range(2009, 2015)))
        self.assertNoHolidayName(name, range(self.start_year, 2009), range(2015, self.end_year))
        obs_dts = ("2014-05-19",)
        self.assertHolidayName(f"{name} (dynç güni)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_state_flag_and_constitution_day_pre2018(self):
        name = "Türkmenistanyň Konstitusiýasynyň we Makhtumkuli Pyragynyň şygryýet güni"
        self.assertHolidayName(name, (f"{year}-05-18" for year in range(2015, 2018)))
        self.assertNoHolidayName(name, range(self.start_year, 2015), range(2018, self.end_year))

    def test_state_flag_and_constitution_day_post2018(self):
        name = "Türkmenistanyň Konstitusiýasynyň we Döwlet baýdagynyň güni"
        self.assertHolidayName(name, (f"{year}-05-18" for year in range(2018, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2018))
        obs_dts = ("2025-05-19",)
        self.assertHolidayName(f"{name} (dynç güni)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_independence_day(self):
        name = "Türkmenistanyň Garaşsyzlyk güni"
        self.assertHolidayName(
            name,
            (f"{year}-10-27" for year in range(self.start_year, 2018)),
            (f"{year}-10-28" for year in range(2008, 2018)),
            (f"{year}-09-27" for year in range(2018, self.end_year)),
        )
        obs_dts = (
            "2012-10-29",
            "2013-10-29",
            "2020-09-28",
            "2026-09-29",
        )
        self.assertHolidayName(f"{name} (dynç güni)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_memorial_day(self):
        name = "Hatyra güni"
        self.assertHolidayName(
            name,
            (f"{year}-10-06" for year in (*range(1995, 2009), *range(2015, self.end_year))),
            (f"{year}-01-12" for year in range(2009, 2015)),
        )
        self.assertNoHolidayName(name, range(self.start_year, 1995))
        obs_dts = (
            "2014-01-13",
            "2019-10-07",
            "2024-10-07",
        )
        self.assertHolidayName(f"{name} (dynç güni)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_national_memorial_day(self):
        name = "Milli ýatlama güni"
        self.assertHolidayName(name, (f"{year}-10-06" for year in range(2009, 2015)))
        self.assertNoHolidayName(name, range(self.start_year, 2009), range(2015, self.end_year))
        obs_dts = ("2013-10-07",)
        self.assertHolidayName(f"{name} (dynç güni)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_neutrality_day(self):
        name = "Halkara Bitaraplyk güni"
        self.assertHolidayName(name, (f"{year}-12-12" for year in range(1995, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1995))
        obs_dts = (
            "2010-12-13",
            "2021-12-13",
        )
        self.assertHolidayName(f"{name} (dynç güni)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_eid_al_fitr(self):
        name = "Oraza baýramy"
        self.assertHolidayName(
            name,
            "2021-05-13",
            "2022-05-02",
            "2023-04-21",
            "2024-04-10",
            "2025-03-30",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)
        obs_dts = (
            "2012-08-20",
            "2020-05-25",
            "2025-03-31",
        )
        self.assertIslamicNoEstimatedHolidayName(f"{name} (dynç güni)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_eid_al_adha(self):
        name = "Gurban baýramy"
        self.assertHolidayName(
            name,
            "2021-07-20",
            "2022-07-09",
            "2023-06-28",
            "2024-06-16",
            "2025-06-06",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)
        obs_dts = (
            "2014-10-07",
            "2019-08-12",
            "2024-06-17",
        )
        self.assertIslamicNoEstimatedHolidayName(f"{name} (dynç güni)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2024-01-01", "Täze ýyl"),
            ("2024-03-08", "Halkara zenanlar güni"),
            ("2024-03-21", "Milli bahar baýramy"),
            ("2024-03-22", "Milli bahar baýramy"),
            ("2024-04-10", "Oraza baýramy"),
            ("2024-05-18", "Türkmenistanyň Konstitusiýasynyň we Döwlet baýdagynyň güni"),
            ("2024-06-16", "Gurban baýramy"),
            ("2024-06-17", "Gurban baýramy (dynç güni)"),
            ("2024-09-27", "Türkmenistanyň Garaşsyzlyk güni"),
            ("2024-10-06", "Hatyra güni"),
            ("2024-10-07", "Hatyra güni (dynç güni)"),
            ("2024-12-12", "Halkara Bitaraplyk güni"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2024-01-01", "New Year's Day"),
            ("2024-03-08", "International Women's Day"),
            ("2024-03-21", "Spring Festival"),
            ("2024-03-22", "Spring Festival"),
            ("2024-04-10", "Eid al-Fitr"),
            ("2024-05-18", "Constitution and State Flag Day"),
            ("2024-06-16", "Eid al-Adha"),
            ("2024-06-17", "Eid al-Adha (observed)"),
            ("2024-09-27", "Independence Day"),
            ("2024-10-06", "Memorial Day"),
            ("2024-10-07", "Memorial Day (observed)"),
            ("2024-12-12", "International Neutrality Day"),
        )

    def test_l10n_ru(self):
        self.assertLocalizedHolidays(
            "ru",
            ("2024-01-01", "Новый год"),
            ("2024-03-08", "Международный женский день"),
            ("2024-03-21", "Национальный праздник весны"),
            ("2024-03-22", "Национальный праздник весны"),
            ("2024-04-10", "Ораза байрам"),
            (
                "2024-05-18",
                "День Конституции Туркменистана и Государственного флага Туркменистана",
            ),
            ("2024-06-16", "Курбан байрам"),
            ("2024-06-17", "Курбан байрам (выходной)"),
            ("2024-09-27", "День независимости"),
            ("2024-10-06", "День поминовения"),
            ("2024-10-07", "День поминовения (выходной)"),
            ("2024-12-12", "Международный день нейтралитета"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2024-01-01", "Новий рік"),
            ("2024-03-08", "Міжнародний жіночий день"),
            ("2024-03-21", "Національне свято весни"),
            ("2024-03-22", "Національне свято весни"),
            ("2024-04-10", "Рамазан-байрам"),
            (
                "2024-05-18",
                "День Конституції Туркменістану та Державного прапора Туркменістану",
            ),
            ("2024-06-16", "Курбан-байрам"),
            ("2024-06-17", "Курбан-байрам (вихідний)"),
            ("2024-09-27", "День незалежності"),
            ("2024-10-06", "День поминання"),
            ("2024-10-07", "День поминання (вихідний)"),
            ("2024-12-12", "Міжнародний день нейтралітету"),
        )
