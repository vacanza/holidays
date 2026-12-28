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

from holidays.countries.bahrain import Bahrain
from tests.common import CommonCountryTests


class TestBahrain(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Bahrain)

    def test_new_years_day(self):
        name = "رأس السنة الميلادية"
        self.assertHolidayName(name, (f"{year}-01-01" for year in self.full_range))

    def test_labor_day(self):
        name = "عيد العمال"
        self.assertHolidayName(name, (f"{year}-05-01" for year in self.full_range))

    def test_day_of_pledge_and_loyalty(self):
        name = "يوم العهد والولاء"
        self.assertHolidayName(name, (f"{year}-06-01" for year in range(2027, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2027))

    def test_islamic_new_year(self):
        name = "رأس السنة الهجرية"
        self.assertHolidayName(
            name,
            "2020-08-20",
            "2021-08-09",
            "2022-07-30",
            "2023-07-19",
            "2024-07-07",
            "2025-06-26",
            "2026-06-16",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_ashura(self):
        name = "عاشوراء"
        self.assertHolidayName(
            name,
            "2020-08-29",
            "2020-08-30",
            "2021-08-18",
            "2021-08-19",
            "2022-08-08",
            "2022-08-09",
            "2023-07-28",
            "2023-07-29",
            "2024-07-16",
            "2024-07-17",
            "2025-07-05",
            "2025-07-06",
            "2026-06-25",
            "2026-06-26",
        )
        years_ashura_twice_all = {1976, 2009, 2042}
        self.assertIslamicNoEstimatedHolidayNameCount(
            name, 2, set(self.full_range) - years_ashura_twice_all
        )
        self.assertIslamicNoEstimatedHolidayNameCount(name, 4, years_ashura_twice_all)

    def test_prophets_birthday(self):
        name = "المولد النبوي الشريف"
        self.assertHolidayName(
            name,
            "2020-10-29",
            "2021-10-18",
            "2022-10-08",
            "2023-09-27",
            "2024-09-15",
            "2025-09-04",
            "2026-08-25",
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
            "2025-03-30",
            "2025-03-31",
            "2025-04-01",
            "2026-03-20",
            "2026-03-21",
            "2026-03-22",
        )
        years_eid_al_fitr_twice_all = {2000, 2033}
        self.assertIslamicNoEstimatedHolidayNameCount(
            name, 3, set(self.full_range) - years_eid_al_fitr_twice_all
        )
        self.assertIslamicNoEstimatedHolidayNameCount(name, 6, years_eid_al_fitr_twice_all)

    def test_eid_al_adha(self):
        name = "عيد الأضحى"
        self.assertHolidayName(
            name,
            "2020-07-31",
            "2020-08-01",
            "2020-08-02",
            "2021-07-20",
            "2021-07-21",
            "2021-07-22",
            "2022-07-09",
            "2022-07-10",
            "2022-07-11",
            "2023-06-28",
            "2023-06-29",
            "2023-06-30",
            "2024-06-16",
            "2024-06-17",
            "2024-06-18",
            "2025-06-06",
            "2025-06-07",
            "2025-06-08",
            "2026-05-27",
            "2026-05-28",
            "2026-05-29",
        )
        years_eid_al_adha_twice_all = {1974, 2039}
        self.assertIslamicNoEstimatedHolidayNameCount(
            name, 3, set(self.full_range) - years_eid_al_adha_twice_all - {2006, 2007}
        )
        self.assertIslamicNoEstimatedHolidayNameCount(name, 4, 2006)
        self.assertIslamicNoEstimatedHolidayNameCount(name, 5, 2007)
        self.assertIslamicNoEstimatedHolidayNameCount(name, 6, years_eid_al_adha_twice_all)

    def test_2022(self):
        self.assertHolidaysInYear(
            2022,
            ("2022-01-01", "رأس السنة الميلادية"),
            ("2022-05-01", "عيد العمال"),
            ("2022-05-02", "عيد الفطر"),
            ("2022-05-03", "عيد الفطر"),
            ("2022-05-04", "عيد الفطر"),
            ("2022-07-09", "عيد الأضحى"),
            ("2022-07-10", "عيد الأضحى"),
            ("2022-07-11", "عيد الأضحى"),
            ("2022-07-30", "رأس السنة الهجرية"),
            ("2022-08-08", "عاشوراء"),
            ("2022-08-09", "عاشوراء"),
            ("2022-10-08", "المولد النبوي الشريف"),
            ("2022-12-16", "العيد الوطني"),
            ("2022-12-17", "العيد الوطني"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2027-01-01", "رأس السنة الميلادية"),
            ("2027-03-09", "عيد الفطر (تقديري)"),
            ("2027-03-10", "عيد الفطر (تقديري)"),
            ("2027-03-11", "عيد الفطر (تقديري)"),
            ("2027-05-01", "عيد العمال"),
            ("2027-05-16", "عيد الأضحى (تقديري)"),
            ("2027-05-17", "عيد الأضحى (تقديري)"),
            ("2027-05-18", "عيد الأضحى (تقديري)"),
            ("2027-06-01", "يوم العهد والولاء"),
            ("2027-06-06", "رأس السنة الهجرية (تقديري)"),
            ("2027-06-14", "عاشوراء (تقديري)"),
            ("2027-06-15", "عاشوراء (تقديري)"),
            ("2027-08-14", "المولد النبوي الشريف (تقديري)"),
            ("2027-12-16", "العيد الوطني"),
            ("2027-12-17", "العيد الوطني"),
        )

    def test_l10n_bn(self):
        self.assertLocalizedHolidays(
            "bn",
            ("2027-01-01", "নববর্ষের দিন"),
            ("2027-03-09", "ঈদুল ফিতর (আনুমানিক)"),
            ("2027-03-10", "ঈদুল ফিতর (আনুমানিক)"),
            ("2027-03-11", "ঈদুল ফিতর (আনুমানিক)"),
            ("2027-05-01", "শ্রমিক দিবস"),
            ("2027-05-16", "ঈদুল আজহা (আনুমানিক)"),
            ("2027-05-17", "ঈদুল আজহা (আনুমানিক)"),
            ("2027-05-18", "ঈদুল আজহা (আনুমানিক)"),
            ("2027-06-01", "অঙ্গীকার ও আনুগত্য দিবস"),
            ("2027-06-06", "ইসলামি নববর্ষ (আনুমানিক)"),
            ("2027-06-14", "আশুরা (আনুমানিক)"),
            ("2027-06-15", "আশুরা (আনুমানিক)"),
            ("2027-08-14", "মিলাদ-উন-নবী (আনুমানিক)"),
            ("2027-12-16", "জাতীয় দিবস"),
            ("2027-12-17", "জাতীয় দিবস"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2027-01-01", "New Year's Day"),
            ("2027-03-09", "Eid al-Fitr (estimated)"),
            ("2027-03-10", "Eid al-Fitr (estimated)"),
            ("2027-03-11", "Eid al-Fitr (estimated)"),
            ("2027-05-01", "Labor Day"),
            ("2027-05-16", "Eid al-Adha (estimated)"),
            ("2027-05-17", "Eid al-Adha (estimated)"),
            ("2027-05-18", "Eid al-Adha (estimated)"),
            ("2027-06-01", "Day of Pledge and Loyalty"),
            ("2027-06-06", "Islamic New Year (estimated)"),
            ("2027-06-14", "Ashura (estimated)"),
            ("2027-06-15", "Ashura (estimated)"),
            ("2027-08-14", "Prophet's Birthday (estimated)"),
            ("2027-12-16", "National Day"),
            ("2027-12-17", "National Day"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2027-01-01", "नए साल का दिन"),
            ("2027-03-09", "ईद-उल-फितर (अनुमानित)"),
            ("2027-03-10", "ईद-उल-फितर (अनुमानित)"),
            ("2027-03-11", "ईद-उल-फितर (अनुमानित)"),
            ("2027-05-01", "मजदूर दिवस"),
            ("2027-05-16", "ईद-उल-ज़ुहा (अनुमानित)"),
            ("2027-05-17", "ईद-उल-ज़ुहा (अनुमानित)"),
            ("2027-05-18", "ईद-उल-ज़ुहा (अनुमानित)"),
            ("2027-06-01", "प्रतिज्ञा और निष्ठा दिवस"),
            ("2027-06-06", "इस्लामी नव वर्ष (अनुमानित)"),
            ("2027-06-14", "मुहर्रम (अनुमानित)"),
            ("2027-06-15", "मुहर्रम (अनुमानित)"),
            ("2027-08-14", "मिलाद-उन-नबी (अनुमानित)"),
            ("2027-12-16", "राष्ट्रीय दिवस"),
            ("2027-12-17", "राष्ट्रीय दिवस"),
        )

    def test_l10n_kn(self):
        self.assertLocalizedHolidays(
            "kn",
            ("2027-01-01", "ಹೊಸ ವರ್ಷದ ದಿನ"),
            ("2027-03-09", "ಈದ್ ಅಲ್-ಫಿತರ್ (ಅಂದಾಜು)"),
            ("2027-03-10", "ಈದ್ ಅಲ್-ಫಿತರ್ (ಅಂದಾಜು)"),
            ("2027-03-11", "ಈದ್ ಅಲ್-ಫಿತರ್ (ಅಂದಾಜು)"),
            ("2027-05-01", "ಕಾರ್ಮಿಕರ ದಿನ"),
            ("2027-05-16", "ಈದ್ ಅಲ್-ಅಧಾ (ಅಂದಾಜು)"),
            ("2027-05-17", "ಈದ್ ಅಲ್-ಅಧಾ (ಅಂದಾಜು)"),
            ("2027-05-18", "ಈದ್ ಅಲ್-ಅಧಾ (ಅಂದಾಜು)"),
            ("2027-06-01", "ಪ್ರತಿಜ್ಞೆ ಮತ್ತು ನಿಷ್ಠೆಯ ದಿನ"),
            ("2027-06-06", "ಇಸ್ಲಾಮಿಕ್ ಹೊಸ ವರ್ಷ (ಅಂದಾಜು)"),
            ("2027-06-14", "ಆಶೂರಾ (ಅಂದಾಜು)"),
            ("2027-06-15", "ಆಶೂರಾ (ಅಂದಾಜು)"),
            ("2027-08-14", "ಈದ್ ಮಿಲಾದ್-ಉನ್-ನಬಿ (ಅಂದಾಜು)"),
            ("2027-12-16", "ರಾಷ್ಟ್ರೀಯ ದಿನ"),
            ("2027-12-17", "ರಾಷ್ಟ್ರೀಯ ದಿನ"),
        )

    def test_l10n_ml(self):
        self.assertLocalizedHolidays(
            "ml",
            ("2027-01-01", "പുതുവത്സര ദിനം"),
            ("2027-03-09", "ചെറിയ പെരുന്നാൾ (ഏകദേശം)"),
            ("2027-03-10", "ചെറിയ പെരുന്നാൾ (ഏകദേശം)"),
            ("2027-03-11", "ചെറിയ പെരുന്നാൾ (ഏകദേശം)"),
            ("2027-05-01", "തൊഴിലാളി ദിനം"),
            ("2027-05-16", "ബലിപെരുന്നാൾ (ഏകദേശം)"),
            ("2027-05-17", "ബലിപെരുന്നാൾ (ഏകദേശം)"),
            ("2027-05-18", "ബലിപെരുന്നാൾ (ഏകദേശം)"),
            ("2027-06-01", "പ്രതിജ്ഞയുടെയും വിശ്വസ്തതയുടെയും ദിനം"),
            ("2027-06-06", "ഇസ്‌ലാമിക പുതുവർഷം (ഏകദേശം)"),
            ("2027-06-14", "ആശൂറാഅ് (ഏകദേശം)"),
            ("2027-06-15", "ആശൂറാഅ് (ഏകദേശം)"),
            ("2027-08-14", "നബിദിനം (ഏകദേശം)"),
            ("2027-12-16", "ദേശീയ ദിനം"),
            ("2027-12-17", "ദേശീയ ദിനം"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2027-01-01", "نئے سال کا دن"),
            ("2027-03-09", "عید الفطر (اندازاً)"),
            ("2027-03-10", "عید الفطر (اندازاً)"),
            ("2027-03-11", "عید الفطر (اندازاً)"),
            ("2027-05-01", "یوم مزدور"),
            ("2027-05-16", "عید الاضحی (اندازاً)"),
            ("2027-05-17", "عید الاضحی (اندازاً)"),
            ("2027-05-18", "عید الاضحی (اندازاً)"),
            ("2027-06-01", "یوم عہد و وفاداری"),
            ("2027-06-06", "اسلامی نیا سال (اندازاً)"),
            ("2027-06-14", "عاشورہ (اندازاً)"),
            ("2027-06-15", "عاشورہ (اندازاً)"),
            ("2027-08-14", "عید میلاد النبی (اندازاً)"),
            ("2027-12-16", "قومی دن"),
            ("2027-12-17", "قومی دن"),
        )
