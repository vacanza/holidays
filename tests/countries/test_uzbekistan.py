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

from holidays.countries.uzbekistan import Uzbekistan
from tests.common import CommonCountryTests, WorkingDayTests


class TestUzbekistan(CommonCountryTests, WorkingDayTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Uzbekistan)

    def test_special_holidays(self):
        self.assertHoliday(
            "2018-01-02",
            "2018-03-20",
            "2018-08-31",
            "2019-01-02",
            "2019-03-22",
            "2019-09-02",
            "2020-03-23",
            "2021-05-14",
            "2021-09-02",
            "2021-09-03",
            "2021-12-31",
            "2022-01-03",
            "2022-03-22",
            "2022-03-23",
            "2022-05-03",
            "2022-07-11",
            "2022-09-02",
            "2023-01-02",
            "2023-04-24",
            "2023-06-29",
            "2023-06-30",
            "2024-03-22",
            "2024-04-11",
            "2024-06-18",
            "2024-09-03",
            "2024-12-31",
            "2025-12-31",
            "2026-01-02",
            "2026-05-28",
            "2026-05-29",
            "2026-08-31",
            "2027-03-10",
            "2027-05-18",
            "2027-09-03",
            "2027-12-31",
        )

    def test_substituted_holidays(self):
        self.assertHoliday(
            "2018-01-03",
            "2018-03-19",
            "2018-03-22",
            "2018-08-23",
            "2018-08-24",
            "2018-09-03",
            "2018-09-04",
            "2018-12-31",
            "2019-01-03",
            "2019-06-06",
            "2019-09-03",
            "2019-12-31",
            "2020-01-02",
            "2020-08-31",
            "2021-03-22",
            "2021-07-21",
            "2021-07-22",
            "2022-01-04",
            "2022-05-04",
            "2022-07-12",
            "2023-01-03",
            "2023-03-20",
            "2023-03-22",
            "2024-01-02",
            "2024-04-12",
            "2024-12-30",
            "2025-01-02",
            "2026-12-31",
            "2027-05-19",
            "2027-09-02",
        )

    def test_workdays(self):
        self.assertWorkingDay(
            "2018-01-06",
            "2018-03-17",
            "2018-03-24",
            "2018-08-25",
            "2018-08-26",
            "2018-09-08",
            "2018-09-15",
            "2018-12-29",
            "2019-01-05",
            "2019-06-01",
            "2019-09-07",
            "2019-12-28",
            "2020-01-04",
            "2020-08-29",
            "2021-03-27",
            "2021-07-17",
            "2021-07-24",
            "2022-01-08",
            "2022-05-07",
            "2022-07-16",
            "2023-01-07",
            "2023-03-11",
            "2023-03-25",
            "2024-01-06",
            "2024-04-13",
            "2024-12-14",
            "2025-01-04",
            "2026-12-12",
            "2027-05-22",
            "2027-08-28",
        )

    def test_new_years_day(self):
        self.assertHolidayName("Yangi yil", (f"{year}-01-01" for year in self.full_range))

    def test_womens_day(self):
        self.assertHolidayName("Xotin-qizlar kuni", (f"{year}-03-08" for year in self.full_range))

    def test_nowruz(self):
        self.assertHolidayName("Navroʻz bayrami", (f"{year}-03-21" for year in self.full_range))

    def test_memory_and_honor_day(self):
        name_1992 = "Gʻalaba kuni"
        name_1999 = "Xotira va qadrlash kuni"
        self.assertHolidayName(
            name_1992, (f"{year}-05-09" for year in range(self.start_year, 1999))
        )
        self.assertHolidayName(name_1999, (f"{year}-05-09" for year in range(1999, self.end_year)))
        self.assertNoHolidayName(name_1992, range(1999, self.end_year))
        self.assertNoHolidayName(name_1999, range(self.start_year, 1999))

    def test_independence_day(self):
        self.assertHolidayName("Mustaqillik kuni", (f"{year}-09-01" for year in self.full_range))

    def test_teachers_and_instructors_day(self):
        name = "Oʻqituvchi va murabbiylar kuni"
        self.assertHolidayName(name, (f"{year}-10-01" for year in range(1997, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1997))

    def test_constitution_day(self):
        name = "Oʻzbekiston Respublikasi Konstitutsiyasi kuni"
        self.assertHolidayName(name, (f"{year}-12-08" for year in range(1993, self.end_year)))
        self.assertNoHolidayName(name, 1992)

    def test_eid_al_fitr(self):
        name = "Roʻza hayit"
        self.assertHolidayName(
            name,
            "2020-05-24",
            "2021-05-13",
            "2022-05-02",
            "2023-04-21",
            "2024-04-10",
            "2025-03-30",
            "2026-03-20",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_eid_al_adha(self):
        name = "Qurbon hayit"
        self.assertHolidayName(
            name,
            "2006-01-10",
            "2006-12-30",
            "2020-07-31",
            "2021-07-20",
            "2022-07-09",
            "2023-06-28",
            "2024-06-16",
            "2025-06-06",
            "2026-05-27",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_observed(self):
        obs_dts = (
            "2023-10-02",
            "2024-06-17",
            "2024-09-02",
            "2024-12-09",
            "2025-03-31",
        )
        self.assertHoliday(obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_2020(self):
        self.assertHolidaysInYear(
            2020,
            ("2020-01-01", "Yangi yil"),
            ("2020-01-02", "Dam olish kuni (04/01 2020 dan koʻchirilgan)"),
            ("2020-03-08", "Xotin-qizlar kuni"),
            ("2020-03-21", "Navroʻz bayrami"),
            ("2020-03-23", "Prezidentining farmoni bilan qoʻshimcha dam olish kuni"),
            ("2020-05-09", "Xotira va qadrlash kuni"),
            ("2020-05-24", "Roʻza hayit"),
            ("2020-07-31", "Qurbon hayit"),
            ("2020-08-31", "Dam olish kuni (29/08 2020 dan koʻchirilgan)"),
            ("2020-09-01", "Mustaqillik kuni"),
            ("2020-10-01", "Oʻqituvchi va murabbiylar kuni"),
            ("2020-12-08", "Oʻzbekiston Respublikasi Konstitutsiyasi kuni"),
        )

    def test_2021(self):
        self.assertHolidaysInYear(
            2021,
            ("2021-01-01", "Yangi yil"),
            ("2021-03-08", "Xotin-qizlar kuni"),
            ("2021-03-21", "Navroʻz bayrami"),
            ("2021-03-22", "Dam olish kuni (27/03 2021 dan koʻchirilgan)"),
            ("2021-05-09", "Xotira va qadrlash kuni"),
            ("2021-05-13", "Roʻza hayit"),
            ("2021-05-14", "Prezidentining farmoni bilan qoʻshimcha dam olish kuni"),
            ("2021-07-20", "Qurbon hayit"),
            ("2021-07-21", "Dam olish kuni (17/07 2021 dan koʻchirilgan)"),
            ("2021-07-22", "Dam olish kuni (24/07 2021 dan koʻchirilgan)"),
            ("2021-09-01", "Mustaqillik kuni"),
            ("2021-09-02", "Prezidentining farmoni bilan qoʻshimcha dam olish kuni"),
            ("2021-09-03", "Prezidentining farmoni bilan qoʻshimcha dam olish kuni"),
            ("2021-10-01", "Oʻqituvchi va murabbiylar kuni"),
            ("2021-12-08", "Oʻzbekiston Respublikasi Konstitutsiyasi kuni"),
            ("2021-12-31", "Prezidentining farmoni bilan qoʻshimcha dam olish kuni"),
        )

    def test_2022(self):
        self.assertHolidaysInYear(
            2022,
            ("2022-01-01", "Yangi yil"),
            ("2022-01-03", "Prezidentining farmoni bilan qoʻshimcha dam olish kuni"),
            ("2022-01-04", "Dam olish kuni (08/01 2022 dan koʻchirilgan)"),
            ("2022-03-08", "Xotin-qizlar kuni"),
            ("2022-03-21", "Navroʻz bayrami"),
            ("2022-03-22", "Prezidentining farmoni bilan qoʻshimcha dam olish kuni"),
            ("2022-03-23", "Prezidentining farmoni bilan qoʻshimcha dam olish kuni"),
            ("2022-05-02", "Roʻza hayit"),
            ("2022-05-03", "Prezidentining farmoni bilan qoʻshimcha dam olish kuni"),
            ("2022-05-04", "Dam olish kuni (07/05 2022 dan koʻchirilgan)"),
            ("2022-05-09", "Xotira va qadrlash kuni"),
            ("2022-07-09", "Qurbon hayit"),
            ("2022-07-11", "Prezidentining farmoni bilan qoʻshimcha dam olish kuni"),
            ("2022-07-12", "Dam olish kuni (16/07 2022 dan koʻchirilgan)"),
            ("2022-09-01", "Mustaqillik kuni"),
            ("2022-09-02", "Prezidentining farmoni bilan qoʻshimcha dam olish kuni"),
            ("2022-10-01", "Oʻqituvchi va murabbiylar kuni"),
            ("2022-12-08", "Oʻzbekiston Respublikasi Konstitutsiyasi kuni"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2023-01-01", "Yangi yil"),
            ("2023-01-02", "Prezidentining farmoni bilan qoʻshimcha dam olish kuni"),
            ("2023-01-03", "Dam olish kuni (07/01 2023 dan koʻchirilgan)"),
            ("2023-03-08", "Xotin-qizlar kuni"),
            ("2023-03-20", "Dam olish kuni (11/03 2023 dan koʻchirilgan)"),
            ("2023-03-21", "Navroʻz bayrami"),
            ("2023-03-22", "Dam olish kuni (25/03 2023 dan koʻchirilgan)"),
            ("2023-04-21", "Roʻza hayit"),
            ("2023-04-24", "Prezidentining farmoni bilan qoʻshimcha dam olish kuni"),
            ("2023-05-09", "Xotira va qadrlash kuni"),
            ("2023-06-28", "Qurbon hayit"),
            ("2023-06-29", "Prezidentining farmoni bilan qoʻshimcha dam olish kuni"),
            ("2023-06-30", "Prezidentining farmoni bilan qoʻshimcha dam olish kuni"),
            ("2023-09-01", "Mustaqillik kuni"),
            ("2023-10-01", "Oʻqituvchi va murabbiylar kuni"),
            ("2023-10-02", "Oʻqituvchi va murabbiylar kuni (koʻchirilgan)"),
            ("2023-12-08", "Oʻzbekiston Respublikasi Konstitutsiyasi kuni"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2023-01-01", "New Year's Day"),
            ("2023-01-02", "Additional day off by Presidential decree"),
            ("2023-01-03", "Day off (substituted from 01/07/2023)"),
            ("2023-03-08", "Women's Day"),
            ("2023-03-20", "Day off (substituted from 03/11/2023)"),
            ("2023-03-21", "Nowruz"),
            ("2023-03-22", "Day off (substituted from 03/25/2023)"),
            ("2023-04-21", "Eid al-Fitr"),
            ("2023-04-24", "Additional day off by Presidential decree"),
            ("2023-05-09", "Day of Memory and Honor"),
            ("2023-06-28", "Eid al-Adha"),
            ("2023-06-29", "Additional day off by Presidential decree"),
            ("2023-06-30", "Additional day off by Presidential decree"),
            ("2023-09-01", "Independence Day"),
            ("2023-10-01", "Teachers and Instructors Day"),
            ("2023-10-02", "Teachers and Instructors Day (observed)"),
            ("2023-12-08", "Constitution Day"),
        )

    def test_l10n_ru_uz(self):
        self.assertLocalizedHolidays(
            "ru_UZ",
            ("2023-01-01", "Новый год"),
            ("2023-01-02", "Дополнительный выходной по указу Президента"),
            ("2023-01-03", "Выходной (перенесено с 07.01.2023)"),
            ("2023-03-08", "День женщин"),
            ("2023-03-20", "Выходной (перенесено с 11.03.2023)"),
            ("2023-03-21", "Праздник Навруз"),
            ("2023-03-22", "Выходной (перенесено с 25.03.2023)"),
            ("2023-04-21", "Руза хайит"),
            ("2023-04-24", "Дополнительный выходной по указу Президента"),
            ("2023-05-09", "День памяти и почестей"),
            ("2023-06-28", "Курбан хайит"),
            ("2023-06-29", "Дополнительный выходной по указу Президента"),
            ("2023-06-30", "Дополнительный выходной по указу Президента"),
            ("2023-09-01", "День Независимости"),
            ("2023-10-01", "День учителя и наставника"),
            ("2023-10-02", "День учителя и наставника (выходной)"),
            ("2023-12-08", "День Конституции Республики Узбекистан"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2023-01-01", "Новий рік"),
            ("2023-01-02", "Додатковий вихідний згідно указу Президента"),
            ("2023-01-03", "Вихідний день (перенесено з 07.01.2023)"),
            ("2023-03-08", "День жінок"),
            ("2023-03-20", "Вихідний день (перенесено з 11.03.2023)"),
            ("2023-03-21", "Свято Новруз"),
            ("2023-03-22", "Вихідний день (перенесено з 25.03.2023)"),
            ("2023-04-21", "Рамазан-байрам"),
            ("2023-04-24", "Додатковий вихідний згідно указу Президента"),
            ("2023-05-09", "День памʼяті і шани"),
            ("2023-06-28", "Курбан-байрам"),
            ("2023-06-29", "Додатковий вихідний згідно указу Президента"),
            ("2023-06-30", "Додатковий вихідний згідно указу Президента"),
            ("2023-09-01", "День незалежності"),
            ("2023-10-01", "День вчителя і наставника"),
            ("2023-10-02", "День вчителя і наставника (вихідний)"),
            ("2023-12-08", "День Конституції Республіки Узбекистан"),
        )
