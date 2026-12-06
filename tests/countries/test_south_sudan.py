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

from holidays.countries.south_sudan import SouthSudan
from tests.common import CommonCountryTests


class TestSouthSudan(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(SouthSudan)

    def test_new_years_day(self):
        self.assertHolidayName("New Year's Day", (f"{year}-01-01" for year in self.full_range))

    def test_peace_agreement_day(self):
        self.assertHolidayName(
            "Peace Agreement Day", (f"{year}-01-09" for year in self.full_range)
        )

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

    def test_holy_saturday(self):
        name = "Holy Saturday"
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

    def test_easter_sunday(self):
        name = "Easter Sunday"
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
        self.assertHolidayName(name, self.full_range)

    def test_international_labor_day(self):
        self.assertHolidayName(
            "International Labour Day", (f"{year}-05-01" for year in self.full_range)
        )

    def test_spla_day(self):
        self.assertHolidayName("SPLA Day", (f"{year}-05-16" for year in self.full_range))

    def test_independence_day(self):
        self.assertHolidayName("Independence Day", (f"{year}-07-09" for year in self.full_range))

    def test_martyrs_day(self):
        self.assertHolidayName("Martyrs' Day", (f"{year}-07-30" for year in self.full_range))

    def test_christmas_eve(self):
        self.assertHolidayName("Christmas Eve", (f"{year}-12-24" for year in self.full_range))

    def test_christmas_day(self):
        self.assertHolidayName("Christmas Day", (f"{year}-12-25" for year in self.full_range))

    def test_second_day_of_christmas(self):
        self.assertHolidayName(
            "Second Day of Christmas", (f"{year}-12-26" for year in self.full_range)
        )

    def test_eid_al_fitr(self):
        name = "Eid al-Fitr"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-05-22",
            "2021-05-13",
            "2022-05-02",
            "2023-04-21",
            "2024-04-10",
            "2025-03-31",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_eid_al_adha(self):
        name = "Eid al-Adha"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-07-31",
            "2021-07-18",
            "2022-07-09",
            "2023-06-28",
            "2024-06-16",
            "2025-06-06",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_eid_al_fitr_holiday(self):
        name = "Eid al-Fitr Holiday"
        self.assertNoHolidayName(name)
        self.assertIslamicIslamicNoEstimatedHolidayName(
            name,
            "2020-05-23",
            "2020-05-24",
            "2021-05-14",
            "2021-05-15",
            "2022-05-03",
            "2022-05-04",
            "2023-04-22",
            "2023-04-23",
            "2024-04-11",
            "2024-04-12",
            "2025-04-01",
            "2025-04-02",
        )
        self.assertIslamicIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_eid_al_adha_holiday(self):
        name = "Eid al-Adha Holiday"
        self.assertNoHolidayName(name)
        self.assertIslamicIslamicNoEstimatedHolidayName(
            name,
            "2020-08-01",
            "2020-08-02",
            "2021-07-19",
            "2021-07-20",
            "2022-07-10",
            "2022-07-11",
            "2023-06-29",
            "2023-06-30",
            "2024-06-17",
            "2024-06-18",
            "2025-06-07",
            "2025-06-08",
        )
        self.assertIslamicIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_2020(self):
        self.assertHolidaysInYear(
            2020,
            ("2020-01-01", "New Year's Day"),
            ("2020-01-09", "Peace Agreement Day"),
            ("2020-04-10", "Good Friday"),
            ("2020-04-11", "Holy Saturday"),
            ("2020-04-12", "Easter Sunday"),
            ("2020-04-13", "Easter Monday"),
            ("2020-05-01", "International Labour Day"),
            ("2020-05-16", "SPLA Day"),
            ("2020-05-22", "Eid al-Fitr"),
            ("2020-07-09", "Independence Day"),
            ("2020-07-30", "Martyrs' Day"),
            ("2020-07-31", "Eid al-Adha"),
            ("2020-12-24", "Christmas Eve"),
            ("2020-12-25", "Christmas Day"),
            ("2020-12-26", "Second Day of Christmas"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2026-01-01", "New Year's Day"),
            ("2026-01-09", "Peace Agreement Day"),
            ("2026-03-20", "Eid al-Fitr (estimated)"),
            ("2026-03-21", "Eid al-Fitr Holiday (estimated)"),
            ("2026-03-22", "Eid al-Fitr Holiday (estimated)"),
            ("2026-04-03", "Good Friday"),
            ("2026-04-04", "Holy Saturday"),
            ("2026-04-05", "Easter Sunday"),
            ("2026-04-06", "Easter Monday"),
            ("2026-05-01", "International Labour Day"),
            ("2026-05-16", "SPLA Day"),
            ("2026-05-27", "Eid al-Adha (estimated)"),
            ("2026-05-28", "Eid al-Adha Holiday (estimated)"),
            ("2026-05-29", "Eid al-Adha Holiday (estimated)"),
            ("2026-07-09", "Independence Day"),
            ("2026-07-30", "Martyrs' Day"),
            ("2026-12-24", "Christmas Eve"),
            ("2026-12-25", "Christmas Day"),
            ("2026-12-26", "Second Day of Christmas"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2026-01-01", "New Year's Day"),
            ("2026-01-09", "Peace Agreement Day"),
            ("2026-03-20", "Eid al-Fitr (estimated)"),
            ("2026-03-21", "Eid al-Fitr Holiday (estimated)"),
            ("2026-03-22", "Eid al-Fitr Holiday (estimated)"),
            ("2026-04-03", "Good Friday"),
            ("2026-04-04", "Holy Saturday"),
            ("2026-04-05", "Easter Sunday"),
            ("2026-04-06", "Easter Monday"),
            ("2026-05-01", "International Labor Day"),
            ("2026-05-16", "SPLA Day"),
            ("2026-05-27", "Eid al-Adha (estimated)"),
            ("2026-05-28", "Eid al-Adha Holiday (estimated)"),
            ("2026-05-29", "Eid al-Adha Holiday (estimated)"),
            ("2026-07-09", "Independence Day"),
            ("2026-07-30", "Martyrs' Day"),
            ("2026-12-24", "Christmas Eve"),
            ("2026-12-25", "Christmas Day"),
            ("2026-12-26", "Second Day of Christmas"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2026-01-01", "نئے سال کا دن"),
            ("2026-01-09", "یوم معاہدۂ امن"),
            ("2026-03-20", "عید الفطر (اندازاً)"),
            ("2026-03-21", "عید الفطر کی تعطیل (اندازاً)"),
            ("2026-03-22", "عید الفطر کی تعطیل (اندازاً)"),
            ("2026-04-03", "گڈ فرائیڈے"),
            ("2026-04-04", "مقدس ہفتہ"),
            ("2026-04-05", "ایسٹر اتوار"),
            ("2026-04-06", "ایسٹر پیر"),
            ("2026-05-01", "مزدوروں کا عالمی دن"),
            ("2026-05-16", "ایس پی ایل اے کا دن"),
            ("2026-05-27", "عید الاضحی (اندازاً)"),
            ("2026-05-28", "عید الاضحی کی تعطیل (اندازاً)"),
            ("2026-05-29", "عید الاضحی کی تعطیل (اندازاً)"),
            ("2026-07-09", "یوم آزادی"),
            ("2026-07-30", "شہداء کا دن"),
            ("2026-12-24", "کرسمس کی شام"),
            ("2026-12-25", "کرسمس کا دن"),
            ("2026-12-26", "کرسمس کا دوسرا دن"),
        )
