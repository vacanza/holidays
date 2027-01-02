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

from holidays.financial.egyptian_exchange import EgyptianExchange
from tests.common import CommonFinancialTests


class TestEgyptianExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(EgyptianExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_bank_holiday(self):
        name = "عطلة البنوك"
        years_absent = {2021, 2022, 2027, 2028, 2033, 2038, 2039, 2044, 2049}
        self.assertHolidayName(
            name, (f"{year}-01-01" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent)

    def test_coptic_easter_sunday(self):
        name = "عيد القيامة المجيد"
        self.assertHolidayName(
            name,
            "2024-05-05",
            "2025-04-20",
            "2026-04-12",
        )
        self.assertHolidayName(name, self.full_range)

    def test_weekend_holidays_are_not_trading_days(self):
        self.assertNoHoliday(
            "2021-01-01",
            "2021-07-17",
            "2022-01-01",
            "2026-04-25",
            "2027-01-01",
        )

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "عطلة البنوك"),
            ("2025-01-07", "عيد الميلاد المجيد"),
            ("2025-03-30", "عيد الفطر المبارك"),
            ("2025-03-31", "عيد الفطر المبارك"),
            ("2025-04-20", "عيد القيامة المجيد"),
            ("2025-04-21", "عيد شم النسيم"),
            ("2025-05-01", "عيد العمال"),
            ("2025-06-05", "وقفة عيد الأضحى المبارك"),
            ("2025-06-08", "عيد الأضحى المبارك"),
            ("2025-06-26", "رأس السنة الهجرية"),
            ("2025-07-03", "عيد ثورة ٣٠ يونيو (يوم تعويضي)"),
            ("2025-07-24", "عيد ثورة ٢٣ يوليو (يوم تعويضي)"),
            ("2025-09-04", "المولد النبوي الشريف"),
            ("2025-10-09", "عيد القوات المسلحة (يوم تعويضي)"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "عطلة البنوك"),
            ("2026-01-07", "عيد الميلاد المجيد"),
            ("2026-01-29", "ثورة ٢٥ يناير وعيد الشرطة (يوم تعويضي)"),
            ("2026-04-12", "عيد القيامة المجيد"),
            ("2026-04-13", "عيد شم النسيم"),
            ("2026-05-26", "وقفة عيد الأضحى المبارك (تقديري)"),
            ("2026-05-27", "عيد الأضحى المبارك (تقديري)"),
            ("2026-05-28", "عيد الأضحى المبارك (تقديري)"),
            ("2026-06-18", "رأس السنة الهجرية (يوم تعويضي تقديري)"),
            ("2026-07-02", "عيد ثورة ٣٠ يونيو (يوم تعويضي)"),
            ("2026-07-23", "عيد ثورة ٢٣ يوليو"),
            ("2026-08-25", "المولد النبوي الشريف (تقديري)"),
            ("2026-10-08", "عيد القوات المسلحة (يوم تعويضي)"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "عطلة البنوك"),
            ("2025-01-07", "عيد الميلاد المجيد"),
            ("2025-03-30", "عيد الفطر المبارك"),
            ("2025-03-31", "عيد الفطر المبارك"),
            ("2025-04-20", "عيد القيامة المجيد"),
            ("2025-04-21", "عيد شم النسيم"),
            ("2025-05-01", "عيد العمال"),
            ("2025-06-05", "وقفة عيد الأضحى المبارك"),
            ("2025-06-08", "عيد الأضحى المبارك"),
            ("2025-06-26", "رأس السنة الهجرية"),
            ("2025-07-03", "عيد ثورة ٣٠ يونيو (يوم تعويضي)"),
            ("2025-07-24", "عيد ثورة ٢٣ يوليو (يوم تعويضي)"),
            ("2025-09-04", "المولد النبوي الشريف"),
            ("2025-10-09", "عيد القوات المسلحة (يوم تعويضي)"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "Bank Holiday"),
            ("2025-01-07", "Coptic Christmas Day"),
            ("2025-03-30", "Eid al-Fitr"),
            ("2025-03-31", "Eid al-Fitr"),
            ("2025-04-20", "Coptic Easter Sunday"),
            ("2025-04-21", "Spring Festival"),
            ("2025-05-01", "Labor Day"),
            ("2025-06-05", "Day of Arafah"),
            ("2025-06-08", "Eid al-Adha"),
            ("2025-06-26", "Islamic New Year"),
            ("2025-07-03", "June 30 Revolution Day (observed)"),
            ("2025-07-24", "July 23 Revolution Day (observed)"),
            ("2025-09-04", "Prophet's Birthday"),
            ("2025-10-09", "Armed Forces Day (observed)"),
        )

    def test_l10n_fr(self):
        self.assertLocalizedHolidays(
            "fr",
            ("2025-01-01", "Jour férié bancaire"),
            ("2025-01-07", "Fête de Noël"),
            ("2025-03-30", "Aïd-Al-Fitr"),
            ("2025-03-31", "Aïd-Al-Fitr"),
            ("2025-04-20", "Pâques copte"),
            ("2025-04-21", "Cham Al-Nessim"),
            ("2025-05-01", "Fête du Travail"),
            ("2025-06-05", "Le jour d'Arafat"),
            ("2025-06-08", "Aïd Al-Adha"),
            ("2025-06-26", "Fête de l'Hégire"),
            ("2025-07-03", "Fête de la Révolution du 30 Juin (observé)"),
            ("2025-07-24", "Fête de la Révolution du 23 Juillet (observé)"),
            ("2025-09-04", "Naissance du Prophète"),
            ("2025-10-09", "Fête des Forces Armées (observé)"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2025-01-01", "बैंक अवकाश"),
            ("2025-01-07", "कॉप्टिक क्रिसमस"),
            ("2025-03-30", "ईद-उल-फितर"),
            ("2025-03-31", "ईद-उल-फितर"),
            ("2025-04-20", "कॉप्टिक ईस्टर रविवार"),
            ("2025-04-21", "वसंत उत्सव"),
            ("2025-05-01", "मजदूर दिवस"),
            ("2025-06-05", "अरफ़ा का दिन"),
            ("2025-06-08", "ईद-उल-ज़ुहा"),
            ("2025-06-26", "इस्लामी नव वर्ष"),
            ("2025-07-03", "30 जून क्रांति दिवस (मनाया गया)"),
            ("2025-07-24", "23 जुलाई क्रांति दिवस (मनाया गया)"),
            ("2025-09-04", "मिलाद-उन-नबी"),
            ("2025-10-09", "सशस्त्र बल दिवस (मनाया गया)"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2025-01-01", "بینک تعطیل"),
            ("2025-01-07", "قبطی کرسمس کا دن"),
            ("2025-03-30", "عید الفطر"),
            ("2025-03-31", "عید الفطر"),
            ("2025-04-20", "قبطی ایسٹر اتوار"),
            ("2025-04-21", "شم النسیم"),
            ("2025-05-01", "یوم مزدور"),
            ("2025-06-05", "یوم عرفہ"),
            ("2025-06-08", "عید الاضحی"),
            ("2025-06-26", "اسلامی نیا سال"),
            ("2025-07-03", "30 جون کے انقلاب کا دن (منایا گیا)"),
            ("2025-07-24", "23 جولائی کے انقلاب کا دن (منایا گیا)"),
            ("2025-09-04", "عید میلاد النبی"),
            ("2025-10-09", "مسلح افواج کا دن (منایا گیا)"),
        )
