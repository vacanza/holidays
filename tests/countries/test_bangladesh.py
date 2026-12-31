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

from holidays.countries.bangladesh import Bangladesh
from tests.common import CommonCountryTests, WorkingDayTests


class TestBangladesh(CommonCountryTests, WorkingDayTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Bangladesh)

    def test_special_holidays(self):
        self.assertHolidayName(
            "সাধারণ ছুটি",
            "2024-01-07",
            "2024-08-05",
            "2024-08-06",
            "2024-08-07",
        )
        self.assertHolidayName("দুর্গাপূজা", "2024-10-10")
        self.assertNoHoliday("2023-10-10", "2025-10-10")

    def test_substituted_holidays(self):
        self.assertHolidayName(
            "ছুটির দিন (17/10/2026 থেকে প্রতিস্থাপিত)",
            "2026-10-22",
        )
        for language, expected in (
            ("ar", "يوم عطلة (استبدل من 17/10/2026)"),
            ("en_BD", "Day off (substituted from 17/10/2026)"),
            ("en_US", "Day off (substituted from 10/17/2026)"),
            ("hi", "अवकाश (17/10/2026 से प्रतिस्थापित)"),
            ("kn", "ರಜೆ ದಿನ (17/10/2026 ರಿಂದ ಬದಲಾಯಿಸಲಾಗಿದೆ)"),
            ("ur_PK", "تعطیل (17/10/2026 سے تبدیل شدہ)"),
        ):
            self.assertHolidayName(
                expected, Bangladesh(language=language, years=2026), "2026-10-22"
            )

    def test_workdays(self):
        self.assertWorkingDay("2026-10-17")
        self.assertNoHoliday("2026-10-17")
        self.assertFalse(self.holidays.is_working_day("2026-10-22"))

    def test_martyrs_day_and_international_mother_language_day(self):
        self.assertHolidayName(
            "শহীদ দিবস ও আন্তর্জাতিক মাতৃভাষা দিবস", (f"{year}-02-21" for year in self.full_range)
        )

    def test_sheikh_mujibur_rahmans_birthday(self):
        name = "জাতির পিতা বঙ্গবন্ধু শেখ মুজিবুর রহমান এর জন্মদিবস"
        self.assertHolidayName(name, (f"{year}-03-17" for year in range(self.start_year, 2025)))
        self.assertNoHolidayName(name, range(2025, self.end_year))

    def test_independence_day(self):
        self.assertHolidayName("স্বাধীনতা দিবস", (f"{year}-03-26" for year in self.full_range))

    def test_bengali_new_years_day(self):
        self.assertHolidayName("পহেলা বৈশাখ", (f"{year}-04-14" for year in self.full_range))

    def test_may_day(self):
        self.assertHolidayName("মে দিবস", (f"{year}-05-01" for year in self.full_range))

    def test_july_mass_uprising_day(self):
        name = "জুলাই গণ-অভ্যুত্থান দিবস"
        self.assertHolidayName(name, (f"{year}-08-05" for year in range(2025, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2025))

    def test_national_mourning_day(self):
        name = "জাতীয় শোক দিবস"
        self.assertHolidayName(name, (f"{year}-08-15" for year in range(self.start_year, 2025)))
        self.assertNoHolidayName(name, range(2025, self.end_year))

    def test_national_revolution_and_solidarity_day(self):
        name = "জাতীয় বিপ্লব ও সংহতি দিবস"
        self.assertHolidayName(name, (f"{year}-11-07" for year in range(2026, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2026))

    def test_victory_day(self):
        self.assertHolidayName("বিজয় দিবস", (f"{year}-12-16" for year in self.full_range))

    def test_christmas_day(self):
        self.assertHolidayName("বড়দিন", (f"{year}-12-25" for year in self.full_range))

    def test_ashura_day(self):
        name = "আশুরা"
        self.assertHolidayName(
            name,
            "2022-08-09",
            "2023-07-29",
            "2024-07-17",
            "2025-07-06",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_prophets_birthday(self):
        name = "ঈদে মিলাদুন্নবী"
        self.assertHolidayName(
            name,
            "2022-10-09",
            "2023-09-28",
            "2024-09-16",
            "2025-09-06",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_mid_shaban(self):
        name = "শবে বরাত"
        self.assertHolidayName(
            name,
            "2022-03-19",
            "2023-03-08",
            "2024-02-26",
            "2025-02-15",
            "2026-02-04",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_laylat_al_qadr(self):
        name = "শবে কদর"
        self.assertHolidayName(
            name,
            "2022-04-29",
            "2023-04-19",
            "2024-04-07",
            "2025-03-28",
            "2026-03-17",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_jumuatul_wida(self):
        name = "জুমাতুল বিদা"
        self.assertHolidayName(
            name,
            "2022-04-29",
            "2023-04-21",
            "2024-04-05",
            "2025-03-28",
            "2026-03-20",
        )

    def test_eid_al_fitr(self):
        name = "ঈদুল ফিতর"
        self.assertHolidayName(
            name,
            "2023-04-22",
            "2023-04-23",
            "2023-04-24",
            "2022-05-03",
            "2022-05-04",
            "2022-05-05",
            "2024-04-11",
            "2024-04-12",
            "2024-04-10",
            "2025-03-31",
            "2025-04-01",
            "2025-04-02",
            "2026-03-21",
            "2026-03-22",
            "2026-03-23",
        )
        exception_years = {1968, 2000, 2033}
        self.assertIslamicNoEstimatedHolidayNameCount(
            name, 3, (year for year in self.full_range if year not in exception_years)
        )
        self.assertIslamicNoEstimatedHolidayNameCount(name, 6, exception_years)

    def test_eid_al_adha(self):
        name = "ঈদুল আজহা"
        self.assertHolidayName(
            name,
            "2022-07-11",
            "2022-07-12",
            "2022-07-10",
            "2023-06-29",
            "2023-06-30",
            "2023-07-01",
            "2024-06-17",
            "2024-06-18",
            "2024-06-19",
            "2025-06-07",
            "2025-06-08",
            "2025-06-09",
            "2026-05-28",
            "2026-05-29",
            "2026-05-30",
        )
        exception_years = {1974, 2007, 2039}
        self.assertIslamicNoEstimatedHolidayNameCount(
            name, 3, (year for year in self.full_range if year not in exception_years)
        )
        self.assertIslamicNoEstimatedHolidayNameCount(name, 6, exception_years)

    def test_buddha_purnima(self):
        name = "বুদ্ধ পূর্ণিমা (বৈশাখী পূর্ণিমা)"
        self.assertHolidayName(
            name,
            "2001-05-07",
            "2002-05-25",
            "2003-05-16",
            "2004-05-04",
            "2005-05-22",
            "2006-05-11",
            "2007-05-02",
            "2008-05-19",
            "2009-05-09",
            "2010-05-27",
            "2011-05-17",
            "2012-05-06",
            "2013-05-23",
            "2014-05-13",
            "2015-05-03",
            "2016-05-21",
            "2017-05-10",
            "2018-04-29",
            "2019-05-18",
            "2020-05-06",
            "2021-05-26",
            "2022-05-15",
            "2023-05-04",
            "2024-05-22",
            "2025-05-11",
            "2026-05-01",
            "2027-05-20",
        )
        self.assertHolidayNameCount(name, 1, range(2001, 2036))
        self.assertNoHolidayName(name, range(self.start_year, 2001))
        self.assertNoHolidayName(name, range(2036, self.end_year))
        self.assertNoHoliday("2008-05-20", "2012-06-04")
        self.assertEqual("মে দিবস", self.holidays["2007-05-01"])
        self.assertHolidayName("মে দিবস", "2026-05-01")

    def test_janmashtami(self):
        name = "জন্মাষ্টমী"
        self.assertHolidayName(
            name,
            "2001-08-12",
            "2002-08-31",
            "2003-08-20",
            "2004-09-07",
            "2005-08-26",
            "2006-08-16",
            "2007-09-04",
            "2008-08-24",
            "2009-08-13",
            "2010-09-01",
            "2011-08-22",
            "2012-08-09",
            "2013-08-28",
            "2014-08-17",
            "2015-09-05",
            "2016-08-25",
            "2017-08-14",
            "2018-09-02",
            "2019-08-23",
            "2020-08-11",
            "2021-08-30",
            "2022-08-18",
            "2023-09-06",
            "2024-08-26",
            "2025-08-16",
            "2026-09-04",
            "2027-08-25",
        )
        self.assertHolidayNameCount(name, 1, range(2001, 2036))
        self.assertNoHolidayName(name, range(self.start_year, 2001))
        self.assertNoHolidayName(name, range(2036, self.end_year))
        self.assertNoHoliday("2010-09-02")
        self.assertEqual("জাতীয় শোক দিবস", self.holidays["2010-08-15"])

    def test_durga_puja_nabami(self):
        name = "দুর্গাপূজা (নবমী)"
        self.assertHolidayName(
            name,
            "2025-10-01",
            "2026-10-20",
            "2027-10-09",
        )
        self.assertHolidayNameCount(name, 1, range(2025, 2036))
        self.assertNoHolidayName(name, range(self.start_year, 2025))
        self.assertNoHolidayName(name, range(2036, self.end_year))
        self.assertNoHoliday("2026-10-19")
        for language, expected in (
            ("ar", "دورغا بوجا (نابامي)"),
            ("en_BD", "Durga Puja (Nabami)"),
            ("en_US", "Durga Puja (Nabami)"),
            ("hi", "दुर्गा पूजा (नवमी)"),
            ("kn", "ದುರ್ಗಾ ಪೂಜೆ (ನವಮಿ)"),
            ("ur_PK", "درگا پوجا (نومی)"),
        ):
            self.assertHolidayName(
                expected, Bangladesh(language=language, years=2025), "2025-10-01"
            )

    def test_durga_puja_bijoya_dashami(self):
        name = "দুর্গাপূজা (বিজয়া দশমী)"
        self.assertHolidayName(
            name,
            "2001-10-26",
            "2002-10-15",
            "2003-10-05",
            "2004-10-22",
            "2005-10-13",
            "2006-10-02",
            "2007-10-21",
            "2008-10-09",
            "2009-09-28",
            "2010-10-17",
            "2011-10-06",
            "2012-10-24",
            "2013-10-14",
            "2014-10-04",
            "2015-10-22",
            "2016-10-11",
            "2017-09-30",
            "2018-10-19",
            "2019-10-08",
            "2020-10-26",
            "2021-10-15",
            "2022-10-05",
            "2023-10-24",
            "2024-10-13",
            "2025-10-02",
            "2026-10-21",
            "2027-10-10",
        )
        self.assertHolidayNameCount(name, 1, range(2001, 2036))
        self.assertNoHolidayName(name, range(self.start_year, 2001))
        self.assertNoHolidayName(name, range(2036, self.end_year))
        self.assertNoHoliday("2015-10-23")

    def test_hindu_holidays_not_estimated(self):
        bd_no_est = Bangladesh(years=range(2001, 2036), islamic_show_estimated=False)
        for name in (
            "বুদ্ধ পূর্ণিমা (বৈশাখী পূর্ণিমা)",
            "জন্মাষ্টমী",
            "দুর্গাপূজা (বিজয়া দশমী)",
        ):
            self.assertHolidayNameCount(name, 1, bd_no_est, range(2001, 2036))
        self.assertHolidayNameCount("দুর্গাপূজা (নবমী)", 1, bd_no_est, range(2025, 2036))

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2024-01-07", "সাধারণ ছুটি"),
            ("2024-02-21", "শহীদ দিবস ও আন্তর্জাতিক মাতৃভাষা দিবস"),
            ("2024-02-26", "শবে বরাত"),
            ("2024-03-17", "জাতির পিতা বঙ্গবন্ধু শেখ মুজিবুর রহমান এর জন্মদিবস"),
            ("2024-03-26", "স্বাধীনতা দিবস"),
            ("2024-04-05", "জুমাতুল বিদা"),
            ("2024-04-07", "শবে কদর"),
            ("2024-04-10", "ঈদুল ফিতর"),
            ("2024-04-11", "ঈদুল ফিতর"),
            ("2024-04-12", "ঈদুল ফিতর"),
            ("2024-04-14", "পহেলা বৈশাখ"),
            ("2024-05-01", "মে দিবস"),
            ("2024-05-22", "বুদ্ধ পূর্ণিমা (বৈশাখী পূর্ণিমা)"),
            ("2024-06-17", "ঈদুল আজহা"),
            ("2024-06-18", "ঈদুল আজহা"),
            ("2024-06-19", "ঈদুল আজহা"),
            ("2024-07-17", "আশুরা"),
            ("2024-08-05", "সাধারণ ছুটি"),
            ("2024-08-06", "সাধারণ ছুটি"),
            ("2024-08-07", "সাধারণ ছুটি"),
            ("2024-08-15", "জাতীয় শোক দিবস"),
            ("2024-08-26", "জন্মাষ্টমী"),
            ("2024-09-16", "ঈদে মিলাদুন্নবী"),
            ("2024-10-10", "দুর্গাপূজা"),
            ("2024-10-13", "দুর্গাপূজা (বিজয়া দশমী)"),
            ("2024-12-16", "বিজয় দিবস"),
            ("2024-12-25", "বড়দিন"),
        )

    def test_l10n_ar(self):
        self.assertLocalizedHolidays(
            "ar",
            ("2024-01-07", "عطلة رسمية"),
            ("2024-02-21", "يوم الشهداء واليوم الدولي للغة الأم"),
            ("2024-02-26", "ليلة النصف من شعبان"),
            ("2024-03-17", "عيد ميلاد الشيخ مجيب الرحمن"),
            ("2024-03-26", "عيد الاستقلال"),
            ("2024-04-05", "جمعة الوداع"),
            ("2024-04-07", "ليلة القدر"),
            ("2024-04-10", "عيد الفطر"),
            ("2024-04-11", "عيد الفطر"),
            ("2024-04-12", "عيد الفطر"),
            ("2024-04-14", "رأس السنة البنغالية"),
            ("2024-05-01", "الأول من مايو"),
            ("2024-05-22", "بوذا بورنيما (بويساخي بورنيما)"),
            ("2024-06-17", "عيد الأضحى"),
            ("2024-06-18", "عيد الأضحى"),
            ("2024-06-19", "عيد الأضحى"),
            ("2024-07-17", "عاشوراء"),
            ("2024-08-05", "عطلة رسمية"),
            ("2024-08-06", "عطلة رسمية"),
            ("2024-08-07", "عطلة رسمية"),
            ("2024-08-15", "اليوم الوطني للحداد"),
            ("2024-08-26", "جانماشتامي"),
            ("2024-09-16", "المولد النبوي الشريف"),
            ("2024-10-10", "دورغا بوجا"),
            ("2024-10-13", "دورغا بوجا (بيجويا داشامي)"),
            ("2024-12-16", "عيد النصر"),
            ("2024-12-25", "عيد الميلاد"),
        )

    def test_l10n_en_bd(self):
        self.assertLocalizedHolidays(
            "en_BD",
            ("2024-01-07", "Public Holiday"),
            ("2024-02-21", "Shaheed Day and International Mother Language Day"),
            ("2024-02-26", "Shab-e-Barat"),
            ("2024-03-17", "Father of the Nation Bangabandhu Sheikh Mujibur Rahman's Birthday"),
            ("2024-03-26", "Independence Day"),
            ("2024-04-05", "Jumu'atul-Wida"),
            ("2024-04-07", "Shab-e-Qadr"),
            ("2024-04-10", "Eid-ul-Fitr"),
            ("2024-04-11", "Eid-ul-Fitr"),
            ("2024-04-12", "Eid-ul-Fitr"),
            ("2024-04-14", "Pohela Boishakh"),
            ("2024-05-01", "May Day"),
            ("2024-05-22", "Buddha Purnima (Boishakhi Purnima)"),
            ("2024-06-17", "Eid-ul-Adha"),
            ("2024-06-18", "Eid-ul-Adha"),
            ("2024-06-19", "Eid-ul-Adha"),
            ("2024-07-17", "Ashura"),
            ("2024-08-05", "Public Holiday"),
            ("2024-08-06", "Public Holiday"),
            ("2024-08-07", "Public Holiday"),
            ("2024-08-15", "National Mourning Day"),
            ("2024-08-26", "Janmashtami"),
            ("2024-09-16", "Eid-e-Miladunnabi"),
            ("2024-10-10", "Durga Puja"),
            ("2024-10-13", "Durga Puja (Bijoya Dashami)"),
            ("2024-12-16", "Victory Day"),
            ("2024-12-25", "Christmas Day"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2024-01-07", "Public Holiday"),
            ("2024-02-21", "Martyrs' Day and International Mother Language Day"),
            ("2024-02-26", "Mid-Sha'ban"),
            ("2024-03-17", "Sheikh Mujibur Rahman's Birthday"),
            ("2024-03-26", "Independence Day"),
            ("2024-04-05", "Jumu'atul-Wida"),
            ("2024-04-07", "Laylat al-Qadr"),
            ("2024-04-10", "Eid al-Fitr"),
            ("2024-04-11", "Eid al-Fitr"),
            ("2024-04-12", "Eid al-Fitr"),
            ("2024-04-14", "Bengali New Year's Day"),
            ("2024-05-01", "May Day"),
            ("2024-05-22", "Buddha Purnima (Boishakhi Purnima)"),
            ("2024-06-17", "Eid al-Adha"),
            ("2024-06-18", "Eid al-Adha"),
            ("2024-06-19", "Eid al-Adha"),
            ("2024-07-17", "Ashura"),
            ("2024-08-05", "Public Holiday"),
            ("2024-08-06", "Public Holiday"),
            ("2024-08-07", "Public Holiday"),
            ("2024-08-15", "National Mourning Day"),
            ("2024-08-26", "Janmashtami"),
            ("2024-09-16", "Prophet's Birthday"),
            ("2024-10-10", "Durga Puja"),
            ("2024-10-13", "Durga Puja (Bijoya Dashami)"),
            ("2024-12-16", "Victory Day"),
            ("2024-12-25", "Christmas Day"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2024-01-07", "सार्वजनिक अवकाश"),
            ("2024-02-21", "शहीद दिवस और अंतर्राष्ट्रीय मातृभाषा दिवस"),
            ("2024-02-26", "शब-ए-बारात"),
            ("2024-03-17", "शेख मुजीबुर रहमान का जन्मदिन"),
            ("2024-03-26", "स्वतंत्रता दिवस"),
            ("2024-04-05", "जमात-उल-विदा"),
            ("2024-04-07", "शब-ए-कद्र"),
            ("2024-04-10", "ईद-उल-फितर"),
            ("2024-04-11", "ईद-उल-फितर"),
            ("2024-04-12", "ईद-उल-फितर"),
            ("2024-04-14", "पोहेला बोइशाख"),
            ("2024-05-01", "मई दिवस"),
            ("2024-05-22", "बुद्ध पूर्णिमा (बैसाखी पूर्णिमा)"),
            ("2024-06-17", "ईद-उल-ज़ुहा"),
            ("2024-06-18", "ईद-उल-ज़ुहा"),
            ("2024-06-19", "ईद-उल-ज़ुहा"),
            ("2024-07-17", "मुहर्रम"),
            ("2024-08-05", "सार्वजनिक अवकाश"),
            ("2024-08-06", "सार्वजनिक अवकाश"),
            ("2024-08-07", "सार्वजनिक अवकाश"),
            ("2024-08-15", "राष्ट्रीय शोक दिवस"),
            ("2024-08-26", "जन्माष्टमी"),
            ("2024-09-16", "मिलाद-उन-नबी"),
            ("2024-10-10", "दुर्गा पूजा"),
            ("2024-10-13", "दुर्गा पूजा (विजयादशमी)"),
            ("2024-12-16", "विजय दिवस"),
            ("2024-12-25", "क्रिसमस"),
        )

    def test_l10n_kn(self):
        self.assertLocalizedHolidays(
            "kn",
            ("2024-01-07", "ಸಾರ್ವಜನಿಕ ರಜೆ"),
            ("2024-02-21", "ಹುತಾತ್ಮರ ದಿನ ಮತ್ತು ಅಂತರರಾಷ್ಟ್ರೀಯ ಮಾತೃಭಾಷಾ ದಿನ"),
            ("2024-02-26", "ಶಬ್-ಎ-ಬರಾತ್"),
            ("2024-03-17", "ರಾಷ್ಟ್ರಪಿತ ಬಂಗಬಂಧು ಶೇಖ್ ಮುಜಿಬುರ್ ರಹಮಾನ್ ಅವರ ಜನ್ಮದಿನ"),
            ("2024-03-26", "ಸ್ವಾತಂತ್ರ್ಯ ದಿನಾಚರಣೆ"),
            ("2024-04-05", "ಜಮಾತ್-ಉಲ್-ವಿದಾ"),
            ("2024-04-07", "ಶಬ್-ಎ-ಕದರ್"),
            ("2024-04-10", "ಈದ್ ಅಲ್-ಫಿತರ್"),
            ("2024-04-11", "ಈದ್ ಅಲ್-ಫಿತರ್"),
            ("2024-04-12", "ಈದ್ ಅಲ್-ಫಿತರ್"),
            ("2024-04-14", "ಪೊಹೆಲಾ ಬೊಯಿಶಾಖ್"),
            ("2024-05-01", "ಕಾರ್ಮಿಕರ ದಿನ"),
            ("2024-05-22", "ಬುದ್ಧ ಪೂರ್ಣಿಮೆ (ಬೈಶಾಖಿ ಪೂರ್ಣಿಮೆ)"),
            ("2024-06-17", "ಈದ್ ಅಲ್-ಅಧಾ"),
            ("2024-06-18", "ಈದ್ ಅಲ್-ಅಧಾ"),
            ("2024-06-19", "ಈದ್ ಅಲ್-ಅಧಾ"),
            ("2024-07-17", "ಆಶೂರಾ"),
            ("2024-08-05", "ಸಾರ್ವಜನಿಕ ರಜೆ"),
            ("2024-08-06", "ಸಾರ್ವಜನಿಕ ರಜೆ"),
            ("2024-08-07", "ಸಾರ್ವಜನಿಕ ರಜೆ"),
            ("2024-08-15", "ರಾಷ್ಟ್ರೀಯ ಶೋಕ ದಿನ"),
            ("2024-08-26", "ಜನ್ಮಾಷ್ಟಮಿ"),
            ("2024-09-16", "ಈದ್ ಮಿಲಾದ್-ಉನ್-ನಬಿ"),
            ("2024-10-10", "ದುರ್ಗಾ ಪೂಜೆ"),
            ("2024-10-13", "ದುರ್ಗಾ ಪೂಜೆ (ವಿಜಯದಶಮಿ)"),
            ("2024-12-16", "ವಿಜಯ ದಿನ"),
            ("2024-12-25", "ಕ್ರಿಸ್ಮಸ್ ದಿನ"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2024-01-07", "عام تعطیل"),
            ("2024-02-21", "شہداء کا دن اور مادری زبانوں کا عالمی دن"),
            ("2024-02-26", "شب برات"),
            ("2024-03-17", "شیخ مجیب الرحمن کا یوم پیدائش"),
            ("2024-03-26", "یوم آزادی"),
            ("2024-04-05", "جمعۃ الوداع"),
            ("2024-04-07", "شب قدر"),
            ("2024-04-10", "عید الفطر"),
            ("2024-04-11", "عید الفطر"),
            ("2024-04-12", "عید الفطر"),
            ("2024-04-14", "بنگالی نئے سال کا دن"),
            ("2024-05-01", "یوم مئی"),
            ("2024-05-22", "بدھ پورنیما (بیساکھی پورنیما)"),
            ("2024-06-17", "عید الاضحی"),
            ("2024-06-18", "عید الاضحی"),
            ("2024-06-19", "عید الاضحی"),
            ("2024-07-17", "عاشورہ"),
            ("2024-08-05", "عام تعطیل"),
            ("2024-08-06", "عام تعطیل"),
            ("2024-08-07", "عام تعطیل"),
            ("2024-08-15", "قومی یوم سوگ"),
            ("2024-08-26", "جنم اشٹمی"),
            ("2024-09-16", "عید میلاد النبی"),
            ("2024-10-10", "درگا پوجا"),
            ("2024-10-13", "درگا پوجا (وجیا دشمی)"),
            ("2024-12-16", "یوم فتح"),
            ("2024-12-25", "کرسمس کا دن"),
        )
