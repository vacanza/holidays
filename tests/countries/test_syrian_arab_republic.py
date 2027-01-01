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

from holidays.countries.syrian_arab_republic import SyrianArabRepublic
from tests.common import CommonCountryTests


class TestSyrianArabRepublic(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(SyrianArabRepublic)

    def test_new_years_day(self):
        self.assertHolidayName(
            "عيد رأس السنة الميلادية", (f"{year}-01-01" for year in self.full_range)
        )

    def test_revolution_day(self):
        name = "الثورة السورية"
        self.assertHolidayName(name, (f"{year}-03-08" for year in range(self.start_year, 2026)))
        self.assertNoHolidayName(name, range(2026, self.end_year))

    def test_syrian_revolution_day(self):
        name = "عيد الثورة السورية"
        self.assertHolidayName(name, (f"{year}-03-18" for year in range(2026, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2026))

    def test_mothers_day(self):
        self.assertHolidayName("عيد الأم", (f"{year}-03-21" for year in self.full_range))

    def test_nowruz(self):
        name = "عيد النوروز"
        self.assertHolidayName(name, (f"{year}-03-21" for year in range(2026, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2026))

    def test_gregorian_easter_sunday(self):
        name = "عيد الفصح حسب التقويم الغربي"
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

    def test_julian_easter_sunday(self):
        name = "عيد الفصح حسب التقويم الشرقي"
        self.assertHolidayName(
            name,
            "2020-04-19",
            "2021-05-02",
            "2022-04-24",
            "2023-04-16",
            "2024-05-05",
            "2025-04-20",
        )
        self.assertHolidayName(name, self.full_range)

    def test_independence_day(self):
        name = "عيد الاستقلال"
        self.assertHolidayName(name, (f"{year}-04-17" for year in range(self.start_year, 2026)))
        self.assertNoHolidayName(name, range(2026, self.end_year))

    def test_evacuation_day(self):
        name = "عيد الجلاء"
        self.assertHolidayName(name, (f"{year}-04-17" for year in range(2026, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2026))

    def test_labor_day(self):
        self.assertHolidayName("عيد العمال", (f"{year}-05-01" for year in self.full_range))

    def test_martyrs_day(self):
        name = "عيد الشهداء"
        self.assertHolidayName(name, (f"{year}-05-06" for year in range(self.start_year, 2026)))
        self.assertNoHolidayName(name, range(2026, self.end_year))

    def test_tishreen_liberation_war_day(self):
        name = "ذكرى حرب تشرين التحريرية"
        self.assertHolidayName(name, (f"{year}-10-06" for year in range(self.start_year, 2025)))
        self.assertNoHolidayName(name, range(2025, self.end_year))

    def test_liberation_day(self):
        name = "عيد التحرير"
        self.assertHolidayName(name, (f"{year}-12-08" for year in range(2025, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2025))

    def test_christmas_day(self):
        name = "عيد الميلاد"
        self.assertHolidayName(name, (f"{year}-12-25" for year in range(2024, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2024))

    def test_boxing_day(self):
        name = "يوم الصناديق"
        self.assertHolidayName(name, "2024-12-26")
        self.assertNoHolidayName(name, range(self.start_year, 2024), range(2025, self.end_year))

    def test_hijri_new_year(self):
        name = "رأس السنة الهجرية"
        self.assertHolidayName(
            name,
            "2020-08-20",
            "2021-08-09",
            "2022-07-30",
            "2023-07-19",
            "2024-07-07",
            "2025-06-26",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_mawlid(self):
        name = "عيد المولد النبوي الشريف"
        self.assertHolidayName(
            name,
            "2020-10-29",
            "2021-10-19",
            "2022-10-08",
            "2023-09-27",
            "2024-09-15",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_eid_al_fitr(self):
        name = "عيد الفطر"
        self.assertHolidayName(
            name,
            "2020-05-24",
            "2020-05-25",
            "2020-05-26",
            "2021-05-13",
            "2021-05-14",
            "2021-05-15",
            "2022-05-02",
            "2022-05-03",
            "2022-05-04",
            "2023-04-21",
            "2023-04-22",
            "2023-04-23",
            "2024-04-10",
            "2024-04-11",
            "2024-04-12",
            "2025-03-31",
            "2025-04-01",
            "2025-04-02",
        )
        self.assertIslamicNoEstimatedHolidayNameCount(name, 3, set(self.full_range) - {2033})
        self.assertIslamicNoEstimatedHolidayNameCount(name, 6, 2033)

    def test_eid_al_adha(self):
        name = "عيد الأضحى"
        self.assertHolidayName(
            name,
            "2020-07-30",
            "2020-07-31",
            "2020-08-01",
            "2020-08-02",
            "2021-07-19",
            "2021-07-20",
            "2021-07-21",
            "2021-07-22",
            "2022-07-08",
            "2022-07-09",
            "2022-07-10",
            "2022-07-11",
            "2023-06-27",
            "2023-06-28",
            "2023-06-29",
            "2023-06-30",
            "2024-06-15",
            "2024-06-16",
            "2024-06-17",
            "2024-06-18",
            "2025-06-05",
            "2025-06-06",
            "2025-06-07",
            "2025-06-08",
        )
        self.assertIslamicNoEstimatedHolidayNameCount(
            name, 4, set(self.full_range) - {2006, 2007, 2039}
        )
        self.assertIslamicNoEstimatedHolidayNameCount(name, 6, 2006, 2007)
        self.assertIslamicNoEstimatedHolidayNameCount(name, 8, 2039)

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2026-01-01", "عيد رأس السنة الميلادية"),
            ("2026-03-18", "عيد الثورة السورية"),
            ("2026-03-20", "عيد الفطر (تقديري)"),
            ("2026-03-21", "عيد الأم; عيد الفطر (تقديري); عيد النوروز"),
            ("2026-03-22", "عيد الفطر (تقديري)"),
            ("2026-04-05", "عيد الفصح حسب التقويم الغربي"),
            ("2026-04-12", "عيد الفصح حسب التقويم الشرقي"),
            ("2026-04-17", "عيد الجلاء"),
            ("2026-05-01", "عيد العمال"),
            ("2026-05-26", "عيد الأضحى (تقديري)"),
            ("2026-05-27", "عيد الأضحى (تقديري)"),
            ("2026-05-28", "عيد الأضحى (تقديري)"),
            ("2026-05-29", "عيد الأضحى (تقديري)"),
            ("2026-06-16", "رأس السنة الهجرية (تقديري)"),
            ("2026-08-25", "عيد المولد النبوي الشريف (تقديري)"),
            ("2026-12-08", "عيد التحرير"),
            ("2026-12-25", "عيد الميلاد"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2026-01-01", "New Year's Day"),
            ("2026-03-18", "Syrian Revolution Day"),
            ("2026-03-20", "Eid al-Fitr (estimated)"),
            ("2026-03-21", "Eid al-Fitr (estimated); Mother's Day; Nowruz"),
            ("2026-03-22", "Eid al-Fitr (estimated)"),
            ("2026-04-05", "Gregorian Easter Sunday"),
            ("2026-04-12", "Julian Easter Sunday"),
            ("2026-04-17", "Evacuation Day"),
            ("2026-05-01", "Labor Day"),
            ("2026-05-26", "Eid al-Adha (estimated)"),
            ("2026-05-27", "Eid al-Adha (estimated)"),
            ("2026-05-28", "Eid al-Adha (estimated)"),
            ("2026-05-29", "Eid al-Adha (estimated)"),
            ("2026-06-16", "Islamic New Year (estimated)"),
            ("2026-08-25", "Prophet's Birthday (estimated)"),
            ("2026-12-08", "Liberation Day"),
            ("2026-12-25", "Christmas Day"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2026-01-01", "नए साल का दिन"),
            ("2026-03-18", "सीरियाई क्रांति दिवस"),
            ("2026-03-20", "ईद-उल-फितर (अनुमानित)"),
            ("2026-03-21", "ईद-उल-फितर (अनुमानित); नौरोज़; मातृ दिवस"),
            ("2026-03-22", "ईद-उल-फितर (अनुमानित)"),
            ("2026-04-05", "ग्रेगोरियन ईस्टर रविवार"),
            ("2026-04-12", "जूलियन ईस्टर रविवार"),
            ("2026-04-17", "सेना वापसी दिवस"),
            ("2026-05-01", "मजदूर दिवस"),
            ("2026-05-26", "ईद-उल-ज़ुहा (अनुमानित)"),
            ("2026-05-27", "ईद-उल-ज़ुहा (अनुमानित)"),
            ("2026-05-28", "ईद-उल-ज़ुहा (अनुमानित)"),
            ("2026-05-29", "ईद-उल-ज़ुहा (अनुमानित)"),
            ("2026-06-16", "इस्लामी नव वर्ष (अनुमानित)"),
            ("2026-08-25", "मिलाद-उन-नबी (अनुमानित)"),
            ("2026-12-08", "मुक्ति दिवस"),
            ("2026-12-25", "क्रिसमस"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2026-01-01", "نئے سال کا دن"),
            ("2026-03-18", "شامی انقلاب کا دن"),
            ("2026-03-20", "عید الفطر (اندازاً)"),
            ("2026-03-21", "عید الفطر (اندازاً); ماں کا دن; نوروز"),
            ("2026-03-22", "عید الفطر (اندازاً)"),
            ("2026-04-05", "مغربی تقویم کے مطابق ایسٹر"),
            ("2026-04-12", "مشرقی تقویم کے مطابق ایسٹر"),
            ("2026-04-17", "انخلا کا دن"),
            ("2026-05-01", "یوم مزدور"),
            ("2026-05-26", "عید الاضحی (اندازاً)"),
            ("2026-05-27", "عید الاضحی (اندازاً)"),
            ("2026-05-28", "عید الاضحی (اندازاً)"),
            ("2026-05-29", "عید الاضحی (اندازاً)"),
            ("2026-06-16", "اسلامی نیا سال (اندازاً)"),
            ("2026-08-25", "عید میلاد النبی (اندازاً)"),
            ("2026-12-08", "یوم نجات"),
            ("2026-12-25", "کرسمس کا دن"),
        )
