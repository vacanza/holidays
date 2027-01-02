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

from holidays.countries.mauritania import Mauritania
from tests.common import CommonCountryTests


class TestMauritania(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Mauritania)

    def test_new_years_day(self):
        self.assertHolidayName(
            "رأس السنة الميلادية", (f"{year}-01-01" for year in self.full_range)
        )

    def test_labor_day(self):
        self.assertHolidayName("عيد العمال", (f"{year}-05-01" for year in self.full_range))

    def test_africa_day(self):
        self.assertHolidayName("يوم أفريقيا", (f"{year}-05-25" for year in self.full_range))

    def test_independence_day(self):
        name = "عيد الاستقلال"
        self.assertHolidayName(name, (f"{year}-11-28" for year in range(1960, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1960))

    def test_2023(self):
        self.assertHolidaysInYear(
            2023,
            ("2023-01-01", "رأس السنة الميلادية"),
            ("2023-04-21", "عيد الفطر (تقديري)"),
            ("2023-04-22", "عيد الفطر (تقديري)"),
            ("2023-05-01", "عيد العمال"),
            ("2023-05-25", "يوم أفريقيا"),
            ("2023-06-28", "عيد الأضحى (تقديري)"),
            ("2023-06-29", "عيد الأضحى (تقديري)"),
            ("2023-07-19", "رأس السنة الهجرية (تقديري)"),
            ("2023-09-27", "المولد النبوي الشريف (تقديري)"),
            ("2023-11-28", "عيد الاستقلال"),
        )

    def test_weekend(self):
        for dt in (
            "2014-09-26",  # FRI.
            "2014-09-27",  # SAT.
            "2014-10-04",  # SAT.
            "2014-10-05",  # SUN.
        ):
            self.assertTrue(self.holidays.is_weekend(dt))

        for dt in (
            "2014-09-28",  # SUN.
            "2014-10-03",  # FRI.
        ):
            self.assertFalse(self.holidays.is_weekend(dt))

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2024-01-01", "رأس السنة الميلادية"),
            ("2024-04-10", "عيد الفطر (تقديري)"),
            ("2024-04-11", "عيد الفطر (تقديري)"),
            ("2024-05-01", "عيد العمال"),
            ("2024-05-25", "يوم أفريقيا"),
            ("2024-06-16", "عيد الأضحى (تقديري)"),
            ("2024-06-17", "عيد الأضحى (تقديري)"),
            ("2024-07-07", "رأس السنة الهجرية (تقديري)"),
            ("2024-09-15", "المولد النبوي الشريف (تقديري)"),
            ("2024-11-28", "عيد الاستقلال"),
        )

    def test_l10n_bn(self):
        self.assertLocalizedHolidays(
            "bn",
            ("2024-01-01", "নববর্ষের দিন"),
            ("2024-04-10", "ঈদুল ফিতর (আনুমানিক)"),
            ("2024-04-11", "ঈদুল ফিতর (আনুমানিক)"),
            ("2024-05-01", "শ্রমিক দিবস"),
            ("2024-05-25", "আফ্রিকা দিবস"),
            ("2024-06-16", "ঈদুল আজহা (আনুমানিক)"),
            ("2024-06-17", "ঈদুল আজহা (আনুমানিক)"),
            ("2024-07-07", "ইসলামি নববর্ষ (আনুমানিক)"),
            ("2024-09-15", "মিলাদ-উন-নবী (আনুমানিক)"),
            ("2024-11-28", "স্বাধীনতা দিবস"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2024-01-01", "New Year's Day"),
            ("2024-04-10", "Eid al-Fitr (estimated)"),
            ("2024-04-11", "Eid al-Fitr (estimated)"),
            ("2024-05-01", "Labor Day"),
            ("2024-05-25", "Africa Day"),
            ("2024-06-16", "Eid al-Adha (estimated)"),
            ("2024-06-17", "Eid al-Adha (estimated)"),
            ("2024-07-07", "Islamic New Year (estimated)"),
            ("2024-09-15", "Prophet's Birthday (estimated)"),
            ("2024-11-28", "Independence Day"),
        )

    def test_l10n_fr(self):
        self.assertLocalizedHolidays(
            "fr",
            ("2024-01-01", "Jour de l'an"),
            ("2024-04-10", "Aïd el-Fitr (estimé)"),
            ("2024-04-11", "Aïd el-Fitr (estimé)"),
            ("2024-05-01", "Fête du Travail"),
            ("2024-05-25", "Journée de l'Afrique"),
            ("2024-06-16", "Aïd el-Adha (estimé)"),
            ("2024-06-17", "Aïd el-Adha (estimé)"),
            ("2024-07-07", "Nouvel an musulman (estimé)"),
            ("2024-09-15", "Naissance du Prophète (estimé)"),
            ("2024-11-28", "Fête de l'Indépendance"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2024-01-01", "नए साल का दिन"),
            ("2024-04-10", "ईद-उल-फितर (अनुमानित)"),
            ("2024-04-11", "ईद-उल-फितर (अनुमानित)"),
            ("2024-05-01", "मजदूर दिवस"),
            ("2024-05-25", "अफ्रीका दिवस"),
            ("2024-06-16", "ईद-उल-ज़ुहा (अनुमानित)"),
            ("2024-06-17", "ईद-उल-ज़ुहा (अनुमानित)"),
            ("2024-07-07", "इस्लामी नव वर्ष (अनुमानित)"),
            ("2024-09-15", "मिलाद-उन-नबी (अनुमानित)"),
            ("2024-11-28", "स्वतंत्रता दिवस"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2024-01-01", "نئے سال کا دن"),
            ("2024-04-10", "عید الفطر (اندازاً)"),
            ("2024-04-11", "عید الفطر (اندازاً)"),
            ("2024-05-01", "یوم مزدور"),
            ("2024-05-25", "یوم افریقہ"),
            ("2024-06-16", "عید الاضحی (اندازاً)"),
            ("2024-06-17", "عید الاضحی (اندازاً)"),
            ("2024-07-07", "اسلامی نیا سال (اندازاً)"),
            ("2024-09-15", "عید میلاد النبی (اندازاً)"),
            ("2024-11-28", "یوم آزادی"),
        )
