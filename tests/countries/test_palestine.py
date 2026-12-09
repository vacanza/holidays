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

from holidays.countries.palestine import Palestine
from tests.common import CommonCountryTests


class TestPalestine(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Palestine)

    def test_new_years_day(self):
        name = "رأس السنة الميلادي"
        self.assertHolidayName(name, (f"{year}-01-01" for year in self.full_range))
        self.assertCatholicHolidayName(name, (f"{year}-01-01" for year in self.full_range))
        self.assertNoOrthodoxHolidayName(name)

    def test_womens_day(self):
        self.assertHolidayName("يوم المراة العالمي", (f"{year}-03-08" for year in self.full_range))

    def test_labor_day(self):
        self.assertHolidayName("عيد العمال", (f"{year}-05-01" for year in self.full_range))

    def test_independence_day(self):
        self.assertHolidayName("عيد الاستقلال", (f"{year}-11-15" for year in self.full_range))

    def test_christmas_orthodox(self):
        name = "عيد الميلاد المجيد الشرقي"
        self.assertHolidayName(name, (f"{year}-01-07" for year in self.full_range))
        self.assertOrthodoxHolidayName(name, (f"{year}-01-08" for year in self.full_range))

    def test_new_years_day_orthodox(self):
        name = "عيد رأس السنة الشرقي"
        self.assertNoHolidayName(name)
        self.assertNoCatholicHolidayName(name)
        self.assertOrthodoxHolidayName(name, (f"{year}-01-14" for year in self.full_range))

    def test_epiphany_orthodox(self):
        name = "عيد الغطاس"
        self.assertNoHolidayName(name)
        self.assertOrthodoxHolidayName(name, (f"{year}-01-19" for year in self.full_range))

    def test_palm_sunday_orthodox(self):
        name = "أحد الشعانين"
        self.assertNoHolidayName(name)
        self.assertOrthodoxHolidayName(
            name,
            "2020-04-12",
            "2021-04-25",
            "2022-04-17",
            "2023-04-09",
            "2024-04-28",
            "2025-04-13",
        )
        self.assertOrthodoxHolidayName(name, self.full_range)

    def test_holy_thursday_orthodox(self):
        name = "خميس الغسل"
        self.assertNoHolidayName(name)
        self.assertOrthodoxHolidayName(
            name,
            "2020-04-16",
            "2021-04-29",
            "2022-04-21",
            "2023-04-13",
            "2024-05-02",
            "2025-04-17",
        )
        self.assertOrthodoxHolidayName(name, self.full_range)

    def test_good_friday_orthodox(self):
        name = "الجمعة العظيمة"
        self.assertNoHolidayName(name)
        self.assertOrthodoxHolidayName(
            name,
            "2020-04-17",
            "2021-04-30",
            "2022-04-22",
            "2023-04-14",
            "2024-05-03",
            "2025-04-18",
        )
        self.assertOrthodoxHolidayName(name, self.full_range)

    def test_holy_saturday_orthodox(self):
        name = "سبت النور"
        self.assertNoHolidayName(name)
        self.assertOrthodoxHolidayName(
            name,
            "2020-04-18",
            "2021-05-01",
            "2022-04-23",
            "2023-04-15",
            "2024-05-04",
            "2025-04-19",
        )
        self.assertOrthodoxHolidayName(name, self.full_range)

    def test_easter_sunday_orthodox(self):
        name = "عيد الفصح المجيد"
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

    def test_easter_monday_orthodox(self):
        name = "عيد الفصح المجيد"
        self.assertOrthodoxHolidayName(
            name,
            "2020-04-20",
            "2021-05-03",
            "2022-04-25",
            "2023-04-17",
            "2024-05-06",
            "2025-04-21",
        )
        self.assertOrthodoxHolidayName(name, self.full_range)

    def test_ascension_thursday_orthodox(self):
        name = "خميس الصعود"
        self.assertNoHolidayName(name)
        self.assertOrthodoxHolidayName(
            name,
            "2020-05-28",
            "2021-06-10",
            "2022-06-02",
            "2023-05-25",
            "2024-06-13",
            "2025-05-29",
        )
        self.assertOrthodoxHolidayName(name, self.full_range)

    def test_pentecost_orthodox(self):
        name = "أحد العنصرة"
        self.assertNoHolidayName(name)
        self.assertOrthodoxHolidayName(
            name,
            "2020-06-07",
            "2021-06-20",
            "2022-06-12",
            "2023-06-04",
            "2024-06-23",
            "2025-06-08",
        )
        self.assertOrthodoxHolidayName(name, self.full_range)

    def test_epiphany_catholic(self):
        name = "عيد الغطاس"
        self.assertNoHolidayName(name)
        self.assertCatholicHolidayName(name, (f"{year}-01-06" for year in self.full_range))

    def test_palm_sunday_catholic(self):
        name = "أحد الشعانين"
        self.assertNoHolidayName(name)
        self.assertCatholicHolidayName(
            name,
            "2020-04-05",
            "2021-03-28",
            "2022-04-10",
            "2023-04-02",
            "2024-03-24",
            "2025-04-13",
        )
        self.assertCatholicHolidayName(name, self.full_range)

    def test_holy_thursday_catholic(self):
        name = "خميس الغسل"
        self.assertNoHolidayName(name)
        self.assertCatholicHolidayName(
            name,
            "2020-04-09",
            "2021-04-01",
            "2022-04-14",
            "2023-04-06",
            "2024-03-28",
            "2025-04-17",
        )
        self.assertCatholicHolidayName(name, self.full_range)

    def test_good_friday_catholic(self):
        name = "الجمعة العظيمة"
        self.assertNoHolidayName(name)
        self.assertCatholicHolidayName(
            name,
            "2020-04-10",
            "2021-04-02",
            "2022-04-15",
            "2023-04-07",
            "2024-03-29",
            "2025-04-18",
        )
        self.assertCatholicHolidayName(name, self.full_range)

    def test_holy_saturday_catholic(self):
        name = "سبت النور"
        self.assertNoHolidayName(name)
        self.assertCatholicHolidayName(
            name,
            "2020-04-11",
            "2021-04-03",
            "2022-04-16",
            "2023-04-08",
            "2024-03-30",
            "2025-04-19",
        )
        self.assertCatholicHolidayName(name, self.full_range)

    def test_easter_sunday_catholic(self):
        name = "عيد الفصح المجيد"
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

    def test_easter_monday_catholic(self):
        name = "عيد الفصح المجيد"
        self.assertCatholicHolidayName(
            name,
            "2020-04-13",
            "2021-04-05",
            "2022-04-18",
            "2023-04-10",
            "2024-04-01",
            "2025-04-21",
        )
        self.assertCatholicHolidayName(name, self.full_range)

    def test_ascension_thursday_catholic(self):
        name = "خميس الصعود"
        self.assertNoHolidayName(name)
        self.assertCatholicHolidayName(
            name,
            "2020-05-21",
            "2021-05-13",
            "2022-05-26",
            "2023-05-18",
            "2024-05-09",
            "2025-05-29",
        )
        self.assertCatholicHolidayName(name, self.full_range)

    def test_pentecost_catholic(self):
        name = "أحد العنصرة"
        self.assertNoHolidayName(name)
        self.assertCatholicHolidayName(
            name,
            "2020-05-31",
            "2021-05-23",
            "2022-06-05",
            "2023-05-28",
            "2024-05-19",
            "2025-06-08",
        )
        self.assertCatholicHolidayName(name, self.full_range)

    def test_christmas_catholic(self):
        name = "عيد الميلاد المجيد الغربي"
        self.assertHolidayName(name, (f"{year}-12-25" for year in self.full_range))
        self.assertCatholicHolidayName(name, (f"{year}-12-26" for year in self.full_range))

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
        self.assertHolidayName(name, self.full_range)

    def test_mawlid(self):
        name = "ذكرى المولد النبوي الشريف"
        self.assertHolidayName(
            name,
            "2020-10-29",
            "2021-10-18",
            "2022-10-08",
            "2023-09-27",
            "2024-09-15",
        )
        self.assertHolidayName(name, self.full_range)

    def test_isra_and_miraj(self):
        name = "ذكرى الإسراء والمعراج"
        self.assertHolidayName(
            name,
            "2020-03-22",
            "2021-03-11",
            "2022-02-28",
            "2023-02-18",
            "2024-02-08",
            "2025-01-27",
        )
        self.assertHolidayName(name, self.full_range)

    def test_eid_al_fitr(self):
        name = "عيد الفطر السعيد"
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
            "2025-03-30",
            "2025-03-31",
            "2025-04-01",
        )
        self.assertHolidayName(name, self.full_range)

    def test_eid_al_adha(self):
        name = "عيد الأضحى المبارك"
        self.assertHolidayName(
            name,
            "2020-07-31",
            "2020-08-01",
            "2020-08-02",
            "2020-08-03",
            "2021-07-20",
            "2021-07-21",
            "2021-07-22",
            "2021-07-23",
            "2022-07-09",
            "2022-07-10",
            "2022-07-11",
            "2022-07-12",
            "2023-06-28",
            "2023-06-29",
            "2023-06-30",
            "2023-07-01",
            "2024-06-16",
            "2024-06-17",
            "2024-06-18",
            "2024-06-19",
            "2025-06-06",
            "2025-06-07",
            "2025-06-08",
            "2025-06-09",
        )
        self.assertHolidayName(name, self.full_range)

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2024-01-01", "New Year's Day"),
            ("2024-01-06", "Epiphany"),
            ("2024-01-07", "Orthodox Christmas Day"),
            ("2024-01-08", "Orthodox Christmas Day"),
            ("2024-01-14", "Orthodox New Year's Day"),
            ("2024-01-19", "Epiphany"),
            ("2024-02-08", "Isra' and Mi'raj"),
            ("2024-03-08", "International Women's Day"),
            ("2024-03-24", "Palm Sunday"),
            ("2024-03-28", "Holy Thursday"),
            ("2024-03-29", "Good Friday"),
            ("2024-03-30", "Holy Saturday"),
            ("2024-03-31", "Easter"),
            ("2024-04-01", "Easter"),
            ("2024-04-10", "Eid al-Fitr"),
            ("2024-04-11", "Eid al-Fitr"),
            ("2024-04-12", "Eid al-Fitr"),
            ("2024-04-28", "Palm Sunday"),
            ("2024-05-01", "Labor Day"),
            ("2024-05-02", "Holy Thursday"),
            ("2024-05-03", "Good Friday"),
            ("2024-05-04", "Holy Saturday"),
            ("2024-05-05", "Easter"),
            ("2024-05-06", "Easter"),
            ("2024-05-09", "Ascension Day"),
            ("2024-05-19", "Pentecost"),
            ("2024-06-13", "Ascension Day"),
            ("2024-06-16", "Eid al-Adha"),
            ("2024-06-17", "Eid al-Adha"),
            ("2024-06-18", "Eid al-Adha"),
            ("2024-06-19", "Eid al-Adha"),
            ("2024-06-23", "Pentecost"),
            ("2024-07-07", "Islamic New Year"),
            ("2024-09-15", "Prophet's Birthday"),
            ("2024-11-15", "Independence Day"),
            ("2024-12-25", "Catholic Christmas Day"),
            ("2024-12-26", "Catholic Christmas Day"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2024-01-01", "رأس السنة الميلادي"),
            ("2024-01-06", "عيد الغطاس"),
            ("2024-01-07", "عيد الميلاد المجيد الشرقي"),
            ("2024-01-08", "عيد الميلاد المجيد الشرقي"),
            ("2024-01-14", "عيد رأس السنة الشرقي"),
            ("2024-01-19", "عيد الغطاس"),
            ("2024-02-08", "ذكرى الإسراء والمعراج"),
            ("2024-03-08", "يوم المراة العالمي"),
            ("2024-03-24", "أحد الشعانين"),
            ("2024-03-28", "خميس الغسل"),
            ("2024-03-29", "الجمعة العظيمة"),
            ("2024-03-30", "سبت النور"),
            ("2024-03-31", "عيد الفصح المجيد"),
            ("2024-04-01", "عيد الفصح المجيد"),
            ("2024-04-10", "عيد الفطر السعيد"),
            ("2024-04-11", "عيد الفطر السعيد"),
            ("2024-04-12", "عيد الفطر السعيد"),
            ("2024-04-28", "أحد الشعانين"),
            ("2024-05-01", "عيد العمال"),
            ("2024-05-02", "خميس الغسل"),
            ("2024-05-03", "الجمعة العظيمة"),
            ("2024-05-04", "سبت النور"),
            ("2024-05-05", "عيد الفصح المجيد"),
            ("2024-05-06", "عيد الفصح المجيد"),
            ("2024-05-09", "خميس الصعود"),
            ("2024-05-19", "أحد العنصرة"),
            ("2024-06-13", "خميس الصعود"),
            ("2024-06-16", "عيد الأضحى المبارك"),
            ("2024-06-17", "عيد الأضحى المبارك"),
            ("2024-06-18", "عيد الأضحى المبارك"),
            ("2024-06-19", "عيد الأضحى المبارك"),
            ("2024-06-23", "أحد العنصرة"),
            ("2024-07-07", "رأس السنة الهجرية"),
            ("2024-09-15", "ذكرى المولد النبوي الشريف"),
            ("2024-11-15", "عيد الاستقلال"),
            ("2024-12-25", "عيد الميلاد المجيد الغربي"),
            ("2024-12-26", "عيد الميلاد المجيد الغربي"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2024-01-01", "نئے سال کا دن"),
            ("2024-01-06", "یسوع کے بپتسمہ کا دن"),
            ("2024-01-07", "مشرقی تقویم کے مطابق کرسمس"),
            ("2024-01-08", "مشرقی تقویم کے مطابق کرسمس"),
            ("2024-01-14", "مشرقی تقویم کے مطابق نیا سال"),
            ("2024-01-19", "یسوع کے بپتسمہ کا دن"),
            ("2024-02-08", "اسراء و معراج"),
            ("2024-03-08", "خواتین کا عالمی دن"),
            ("2024-03-24", "پام سنڈے"),
            ("2024-03-28", "مقدس جمعرات"),
            ("2024-03-29", "گڈ فرائیڈے"),
            ("2024-03-30", "مقدس ہفتہ"),
            ("2024-03-31", "ایسٹر"),
            ("2024-04-01", "ایسٹر"),
            ("2024-04-10", "عید الفطر"),
            ("2024-04-11", "عید الفطر"),
            ("2024-04-12", "عید الفطر"),
            ("2024-04-28", "پام سنڈے"),
            ("2024-05-01", "یوم مزدور"),
            ("2024-05-02", "مقدس جمعرات"),
            ("2024-05-03", "گڈ فرائیڈے"),
            ("2024-05-04", "مقدس ہفتہ"),
            ("2024-05-05", "ایسٹر"),
            ("2024-05-06", "ایسٹر"),
            ("2024-05-09", "یوم صعود"),
            ("2024-05-19", "عید پنتکست"),
            ("2024-06-13", "یوم صعود"),
            ("2024-06-16", "عید الاضحی"),
            ("2024-06-17", "عید الاضحی"),
            ("2024-06-18", "عید الاضحی"),
            ("2024-06-19", "عید الاضحی"),
            ("2024-06-23", "عید پنتکست"),
            ("2024-07-07", "اسلامی نیا سال"),
            ("2024-09-15", "عید میلاد النبی"),
            ("2024-11-15", "یوم آزادی"),
            ("2024-12-25", "مغربی تقویم کے مطابق کرسمس"),
            ("2024-12-26", "مغربی تقویم کے مطابق کرسمس"),
        )
