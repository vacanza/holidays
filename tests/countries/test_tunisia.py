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

from holidays.countries.tunisia import Tunisia
from tests.common import CommonCountryTests


class TestTunisia(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Tunisia)

    def test_new_years_day(self):
        self.assertHolidayName(
            "رأس السنة الميلادية", (f"{year}-01-01" for year in self.full_range)
        )

    def test_revolution_and_youth_day(self):
        name = "عيد الثورة والشباب"
        self.assertHolidayName(name, (f"{year}-01-14" for year in range(self.start_year, 2022)))
        self.assertNoHolidayName(name, range(2022, self.end_year))

    def test_revolution_day(self):
        name = "عيد الثورة"
        self.assertHolidayName(name, (f"{year}-12-17" for year in range(2021, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2021))

    def test_independence_day(self):
        self.assertHolidayName("عيد الاستقلال", (f"{year}-03-20" for year in self.full_range))

    def test_martyrs_day(self):
        self.assertHolidayName("عيد الشهداء", (f"{year}-04-09" for year in self.full_range))

    def test_labor_day(self):
        self.assertHolidayName("عيد العمال", (f"{year}-05-01" for year in self.full_range))

    def test_republic_day(self):
        self.assertHolidayName("عيد الجمهورية", (f"{year}-07-25" for year in self.full_range))

    def test_womens_day(self):
        self.assertHolidayName("عيد المرأة", (f"{year}-08-13" for year in self.full_range))

    def test_evacuation_day(self):
        self.assertHolidayName("عيد الجلاء", (f"{year}-10-15" for year in self.full_range))

    def test_islamic_new_year(self):
        name = "رأس السنة الهجرية"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-08-20",
            "2021-08-09",
            "2022-07-30",
            "2023-07-19",
            "2024-07-07",
            "2025-06-26",
        )
        years_twice = {1976, 2008, 2041}
        self.assertIslamicNoEstimatedHolidayNameCount(name, 1, set(self.full_range) - years_twice)
        self.assertIslamicNoEstimatedHolidayNameCount(name, 2, years_twice)

    def test_prophets_birthday(self):
        name = "عيد المولد النبوي"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-10-29",
            "2021-10-18",
            "2022-10-08",
            "2023-09-27",
            "2024-09-15",
            "2025-09-04",
        )
        years_twice = {1950, 1982, 2015, 2047}
        self.assertIslamicNoEstimatedHolidayNameCount(name, 1, set(self.full_range) - years_twice)
        self.assertIslamicNoEstimatedHolidayNameCount(name, 2, years_twice)

    def test_eid_al_fitr(self):
        name = "عيد الفطر"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-05-24",
            "2021-05-13",
            "2022-05-02",
            "2023-04-21",
            "2024-04-10",
            "2025-03-30",
        )
        years_twice = {1968, 2000, 2033}
        self.assertIslamicNoEstimatedHolidayNameCount(name, 1, set(self.full_range) - years_twice)
        self.assertIslamicNoEstimatedHolidayNameCount(name, 2, years_twice)

    def test_eid_al_fitr_holiday(self):
        name = "عطلة عيد الفطر"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-05-25",
            "2020-05-26",
            "2021-05-14",
            "2021-05-15",
            "2022-05-03",
            "2022-05-04",
            "2023-04-22",
            "2023-04-23",
            "2024-04-11",
            "2024-04-12",
            "2025-03-31",
            "2025-04-01",
        )
        years_twice = {1968, 2000, 2033}
        self.assertIslamicNoEstimatedHolidayNameCount(name, 2, set(self.full_range) - years_twice)
        self.assertIslamicNoEstimatedHolidayNameCount(name, 4, years_twice)

    def test_day_of_arafah(self):
        name = "يوم عرفة"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-07-30",
            "2021-07-19",
            "2022-07-08",
            "2023-06-27",
            "2024-06-15",
            "2025-06-05",
        )
        years_twice = {1974, 2006, 2039}
        self.assertIslamicNoEstimatedHolidayNameCount(name, 1, set(self.full_range) - years_twice)
        self.assertIslamicNoEstimatedHolidayNameCount(name, 2, years_twice)

    def test_eid_al_adha(self):
        name = "عيد الأضحى"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-07-31",
            "2021-07-20",
            "2022-07-09",
            "2023-06-28",
            "2024-06-16",
            "2025-06-06",
        )
        years_twice = {1974, 2006, 2039}
        self.assertIslamicNoEstimatedHolidayNameCount(name, 1, set(self.full_range) - years_twice)
        self.assertIslamicNoEstimatedHolidayNameCount(name, 2, years_twice)

    def test_eid_al_adha_holiday(self):
        name = "عطلة عيد الأضحى"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-08-01",
            "2020-08-02",
            "2021-07-21",
            "2021-07-22",
            "2022-07-10",
            "2022-07-11",
            "2023-06-29",
            "2023-06-30",
            "2024-06-17",
            "2024-06-18",
            "2025-06-07",
            "2025-06-08",
        )
        years_twice = {1974, 2007, 2039}
        self.assertIslamicNoEstimatedHolidayNameCount(name, 2, set(self.full_range) - years_twice)
        self.assertIslamicNoEstimatedHolidayNameCount(name, 4, years_twice)

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2023-01-01", "رأس السنة الميلادية"),
            ("2023-03-20", "عيد الاستقلال"),
            ("2023-04-09", "عيد الشهداء"),
            ("2023-04-21", "عيد الفطر (تقديري)"),
            ("2023-04-22", "عطلة عيد الفطر (تقديري)"),
            ("2023-04-23", "عطلة عيد الفطر (تقديري)"),
            ("2023-05-01", "عيد العمال"),
            ("2023-06-27", "يوم عرفة (تقديري)"),
            ("2023-06-28", "عيد الأضحى (تقديري)"),
            ("2023-06-29", "عطلة عيد الأضحى (تقديري)"),
            ("2023-06-30", "عطلة عيد الأضحى (تقديري)"),
            ("2023-07-19", "رأس السنة الهجرية (تقديري)"),
            ("2023-07-25", "عيد الجمهورية"),
            ("2023-08-13", "عيد المرأة"),
            ("2023-09-27", "عيد المولد النبوي (تقديري)"),
            ("2023-10-15", "عيد الجلاء"),
            ("2023-12-17", "عيد الثورة"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2023-01-01", "New Year's Day"),
            ("2023-03-20", "Independence Day"),
            ("2023-04-09", "Martyrs' Day"),
            ("2023-04-21", "Eid al-Fitr (estimated)"),
            ("2023-04-22", "Eid al-Fitr Holiday (estimated)"),
            ("2023-04-23", "Eid al-Fitr Holiday (estimated)"),
            ("2023-05-01", "Labor Day"),
            ("2023-06-27", "Day of Arafah (estimated)"),
            ("2023-06-28", "Eid al-Adha (estimated)"),
            ("2023-06-29", "Eid al-Adha Holiday (estimated)"),
            ("2023-06-30", "Eid al-Adha Holiday (estimated)"),
            ("2023-07-19", "Islamic New Year (estimated)"),
            ("2023-07-25", "Republic Day"),
            ("2023-08-13", "Women's Day"),
            ("2023-09-27", "Prophet's Birthday (estimated)"),
            ("2023-10-15", "Evacuation Day"),
            ("2023-12-17", "Revolution Day"),
        )

    def test_l10n_fr_tn(self):
        self.assertLocalizedHolidays(
            "fr_TN",
            ("2023-01-01", "Nouvel an"),
            ("2023-03-20", "Fête de l'Indépendance"),
            ("2023-04-09", "Commémoration des Martyrs"),
            ("2023-04-21", "Aïd el-Fitr (estimé)"),
            ("2023-04-22", "Congé de l'Aïd el-Fitr (estimé)"),
            ("2023-04-23", "Congé de l'Aïd el-Fitr (estimé)"),
            ("2023-05-01", "Fête du Travail"),
            ("2023-06-27", "Jour d'Arafat (estimé)"),
            ("2023-06-28", "Aïd el-Adha (estimé)"),
            ("2023-06-29", "Congé de l'Aïd el-Adha (estimé)"),
            ("2023-06-30", "Congé de l'Aïd el-Adha (estimé)"),
            ("2023-07-19", "Nouvel an de l'Hégire (estimé)"),
            ("2023-07-25", "Fête de la République"),
            ("2023-08-13", "Fête de la Femme"),
            ("2023-09-27", "Mouled (estimé)"),
            ("2023-10-15", "Fête de l'Évacuation"),
            ("2023-12-17", "Fête de la Révolution"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2023-01-01", "नए साल का दिन"),
            ("2023-03-20", "स्वतंत्रता दिवस"),
            ("2023-04-09", "शहीद दिवस"),
            ("2023-04-21", "ईद-उल-फितर (अनुमानित)"),
            ("2023-04-22", "ईद-उल-फितर की छुट्टी (अनुमानित)"),
            ("2023-04-23", "ईद-उल-फितर की छुट्टी (अनुमानित)"),
            ("2023-05-01", "मजदूर दिवस"),
            ("2023-06-27", "अरफ़ा का दिन (अनुमानित)"),
            ("2023-06-28", "ईद-उल-ज़ुहा (अनुमानित)"),
            ("2023-06-29", "ईद-उल-ज़ुहा की छुट्टी (अनुमानित)"),
            ("2023-06-30", "ईद-उल-ज़ुहा की छुट्टी (अनुमानित)"),
            ("2023-07-19", "इस्लामी नव वर्ष (अनुमानित)"),
            ("2023-07-25", "गणतंत्र दिवस"),
            ("2023-08-13", "महिला दिवस"),
            ("2023-09-27", "मिलाद-उन-नबी (अनुमानित)"),
            ("2023-10-15", "सेना वापसी दिवस"),
            ("2023-12-17", "क्रांति दिवस"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2023-01-01", "نئے سال کا دن"),
            ("2023-03-20", "یوم آزادی"),
            ("2023-04-09", "شہداء کا دن"),
            ("2023-04-21", "عید الفطر (اندازاً)"),
            ("2023-04-22", "عید الفطر کی تعطیل (اندازاً)"),
            ("2023-04-23", "عید الفطر کی تعطیل (اندازاً)"),
            ("2023-05-01", "یوم مزدور"),
            ("2023-06-27", "یوم عرفہ (اندازاً)"),
            ("2023-06-28", "عید الاضحی (اندازاً)"),
            ("2023-06-29", "عید الاضحی کی تعطیل (اندازاً)"),
            ("2023-06-30", "عید الاضحی کی تعطیل (اندازاً)"),
            ("2023-07-19", "اسلامی نیا سال (اندازاً)"),
            ("2023-07-25", "یوم جمہوریہ"),
            ("2023-08-13", "یوم خواتین"),
            ("2023-09-27", "عید میلاد النبی (اندازاً)"),
            ("2023-10-15", "انخلا کا دن"),
            ("2023-12-17", "یوم انقلاب"),
        )
