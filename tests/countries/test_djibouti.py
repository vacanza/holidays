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

from holidays.countries.djibouti import Djibouti
from tests.common import CommonCountryTests


class TestDjibouti(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Djibouti)

    def test_new_years_day(self):
        self.assertHolidayName("Nouvel an", (f"{year}-01-01" for year in self.full_range))

    def test_labor_day(self):
        self.assertHolidayName("Fête du travail", (f"{year}-05-01" for year in self.full_range))

    def test_independence_day(self):
        self.assertHolidayName(
            "Fête de l'indépendance", (f"{year}-06-27" for year in self.full_range)
        )
        self.assertHolidayName(
            "Fête de l'indépendance deuxième jour", (f"{year}-06-28" for year in self.full_range)
        )

    def test_christmas_day(self):
        self.assertHolidayName("Noël", (f"{year}-12-25" for year in self.full_range))

    def test_isra_and_miraj(self):
        name = "Al Isra et Al Mirague"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-03-22",
            "2021-03-11",
            "2022-02-28",
            "2023-02-18",
            "2024-02-08",
            "2025-01-27",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_eid_al_fitr(self):
        name = "Eid al-Fitr"
        name_day2 = "Eid al-Fitr deuxième jour"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-05-24",
            "2021-05-13",
            "2022-05-02",
            "2023-04-21",
            "2024-04-10",
            "2025-03-30",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)
        self.assertIslamicNoEstimatedHolidayName(name_day2, self.full_range)

    def test_arafat_day(self):
        name = "Arafat"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-07-30",
            "2021-07-19",
            "2022-07-08",
            "2023-06-27",
            "2024-06-15",
            "2025-06-05",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_eid_al_adha(self):
        name = "Eid al-Adha"
        name_day2 = "Eid al-Adha deuxième jour"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-07-31",
            "2021-07-20",
            "2022-07-09",
            "2023-06-28",
            "2024-06-16",
            "2025-06-06",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)
        self.assertIslamicNoEstimatedHolidayName(name_day2, self.full_range)

    def test_islamic_new_year(self):
        name = "Nouvel an musulman"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-08-20",
            "2021-08-09",
            "2022-07-30",
            "2023-07-19",
            "2024-07-07",
            "2025-06-26",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_prophet_muhammads_birthday(self):
        name = "Anniversaire du prophète Muhammad"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-10-29",
            "2021-10-18",
            "2022-10-08",
            "2023-09-27",
            "2024-09-15",
            "2025-09-04",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_2019(self):
        self.assertHolidaysInYear(
            2019,
            ("2019-01-01", "Nouvel an"),
            ("2019-04-03", "Al Isra et Al Mirague (estimé)"),
            ("2019-05-01", "Fête du travail"),
            ("2019-06-04", "Eid al-Fitr (estimé)"),
            ("2019-06-05", "Eid al-Fitr deuxième jour (estimé)"),
            ("2019-06-27", "Fête de l'indépendance"),
            ("2019-06-28", "Fête de l'indépendance deuxième jour"),
            ("2019-08-10", "Arafat (estimé)"),
            ("2019-08-11", "Eid al-Adha (estimé)"),
            ("2019-08-12", "Eid al-Adha deuxième jour (estimé)"),
            ("2019-08-31", "Nouvel an musulman (estimé)"),
            ("2019-11-09", "Anniversaire du prophète Muhammad (estimé)"),
            ("2019-12-25", "Noël"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2022-01-01", "Nouvel an"),
            ("2022-02-28", "Al Isra et Al Mirague (estimé)"),
            ("2022-05-01", "Fête du travail"),
            ("2022-05-02", "Eid al-Fitr (estimé)"),
            ("2022-05-03", "Eid al-Fitr deuxième jour (estimé)"),
            ("2022-06-27", "Fête de l'indépendance"),
            ("2022-06-28", "Fête de l'indépendance deuxième jour"),
            ("2022-07-08", "Arafat (estimé)"),
            ("2022-07-09", "Eid al-Adha (estimé)"),
            ("2022-07-10", "Eid al-Adha deuxième jour (estimé)"),
            ("2022-07-30", "Nouvel an musulman (estimé)"),
            ("2022-10-08", "Anniversaire du prophète Muhammad (estimé)"),
            ("2022-12-25", "Noël"),
        )

    def test_l10n_ar(self):
        self.assertLocalizedHolidays(
            "ar",
            ("2022-01-01", "رأس السنة الميلادية"),
            ("2022-02-28", "الإسراء والمعراج (تقديري)"),
            ("2022-05-01", "عيد العمال"),
            ("2022-05-02", "عيد الفطر (تقديري)"),
            ("2022-05-03", "عطلة عيد الفطر (تقديري)"),
            ("2022-06-27", "عيد الاستقلال"),
            ("2022-06-28", "عطلة عيد الاستقلال"),
            ("2022-07-08", "يوم عرفة (تقديري)"),
            ("2022-07-09", "عيد الأضحى (تقديري)"),
            ("2022-07-10", "عطلة عيد الأضحى (تقديري)"),
            ("2022-07-30", "رأس السنة الهجرية (تقديري)"),
            ("2022-10-08", "عيد المولد النبوي (تقديري)"),
            ("2022-12-25", "عيد الميلاد المجيد"),
        )

    def test_l10n_bn(self):
        self.assertLocalizedHolidays(
            "bn",
            ("2022-01-01", "নববর্ষের দিন"),
            ("2022-02-28", "শবে মেরাজ (আনুমানিক)"),
            ("2022-05-01", "শ্রমিক দিবস"),
            ("2022-05-02", "ঈদুল ফিতর (আনুমানিক)"),
            ("2022-05-03", "ঈদুল ফিতরের ছুটি (আনুমানিক)"),
            ("2022-06-27", "স্বাধীনতা দিবস"),
            ("2022-06-28", "স্বাধীনতা দিবসের ছুটি"),
            ("2022-07-08", "আরাফাত দিবস (আনুমানিক)"),
            ("2022-07-09", "ঈদুল আজহা (আনুমানিক)"),
            ("2022-07-10", "ঈদুল আজহার ছুটি (আনুমানিক)"),
            ("2022-07-30", "ইসলামি নববর্ষ (আনুমানিক)"),
            ("2022-10-08", "মিলাদ-উন-নবী (আনুমানিক)"),
            ("2022-12-25", "বড়দিন"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2022-01-01", "New Year's Day"),
            ("2022-02-28", "Isra' and Mi'raj (estimated)"),
            ("2022-05-01", "Labor Day"),
            ("2022-05-02", "Eid al-Fitr (estimated)"),
            ("2022-05-03", "Eid al-Fitr Holiday (estimated)"),
            ("2022-06-27", "Independence Day"),
            ("2022-06-28", "Independence Day Holiday"),
            ("2022-07-08", "Day of Arafah (estimated)"),
            ("2022-07-09", "Eid al-Adha (estimated)"),
            ("2022-07-10", "Eid al-Adha Holiday (estimated)"),
            ("2022-07-30", "Islamic New Year (estimated)"),
            ("2022-10-08", "Prophet Muhammad's Birthday (estimated)"),
            ("2022-12-25", "Christmas Day"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2022-01-01", "नए साल का दिन"),
            ("2022-02-28", "शब-ए-मेराज (अनुमानित)"),
            ("2022-05-01", "मजदूर दिवस"),
            ("2022-05-02", "ईद-उल-फितर (अनुमानित)"),
            ("2022-05-03", "ईद-उल-फितर की छुट्टी (अनुमानित)"),
            ("2022-06-27", "स्वतंत्रता दिवस"),
            ("2022-06-28", "स्वतंत्रता दिवस की छुट्टी"),
            ("2022-07-08", "अरफ़ा का दिन (अनुमानित)"),
            ("2022-07-09", "ईद-उल-ज़ुहा (अनुमानित)"),
            ("2022-07-10", "ईद-उल-ज़ुहा की छुट्टी (अनुमानित)"),
            ("2022-07-30", "इस्लामी नव वर्ष (अनुमानित)"),
            ("2022-10-08", "मिलाद-उन-नबी (अनुमानित)"),
            ("2022-12-25", "क्रिसमस"),
        )

    def test_l10n_so(self):
        self.assertLocalizedHolidays(
            "so",
            ("2022-01-01", "Maalinta Sannadka Cusub"),
            ("2022-02-28", "Isra iyo Micraaj (la qiyaasay)"),
            ("2022-05-01", "Maalinta Shaqaalaha"),
            ("2022-05-02", "Ciidul Fitri (la qiyaasay)"),
            ("2022-05-03", "Fasaxa Ciidul Fitriga (la qiyaasay)"),
            ("2022-06-27", "Maalinta Xorriyadda"),
            ("2022-06-28", "Fasaxa Maalinta Xorriyadda"),
            ("2022-07-08", "Maalinta Carafada (la qiyaasay)"),
            ("2022-07-09", "Ciidul Adxa (la qiyaasay)"),
            ("2022-07-10", "Fasaxa Ciidul Adxa (la qiyaasay)"),
            ("2022-07-30", "Sannadka Cusub ee Hijriga (la qiyaasay)"),
            ("2022-10-08", "Mowliidka Nebiga (la qiyaasay)"),
            ("2022-12-25", "Maalinta Kirismaska"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2022-01-01", "نئے سال کا دن"),
            ("2022-02-28", "اسراء و معراج (اندازاً)"),
            ("2022-05-01", "یوم مزدور"),
            ("2022-05-02", "عید الفطر (اندازاً)"),
            ("2022-05-03", "عید الفطر کی تعطیل (اندازاً)"),
            ("2022-06-27", "یوم آزادی"),
            ("2022-06-28", "یوم آزادی کی تعطیل"),
            ("2022-07-08", "یوم عرفہ (اندازاً)"),
            ("2022-07-09", "عید الاضحی (اندازاً)"),
            ("2022-07-10", "عید الاضحی کی تعطیل (اندازاً)"),
            ("2022-07-30", "اسلامی نیا سال (اندازاً)"),
            ("2022-10-08", "عید میلاد النبی (اندازاً)"),
            ("2022-12-25", "کرسمس کا دن"),
        )
