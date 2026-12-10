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

from holidays.countries.morocco import Morocco
from tests.common import CommonCountryTests


class TestMorocco(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Morocco)

    def test_new_years_day(self):
        name = "رأس السنة الميلادية"
        self.assertNoHolidayName(name)
        self.assertGovernmentHolidayName(name, (f"{year}-01-01" for year in self.full_range))

    def test_proclamation_of_independence_day(self):
        self.assertHolidayName(
            "ذكرى تقديم وثيقة الاستقلال", (f"{year}-01-11" for year in self.full_range)
        )

    def test_amazigh_new_year(self):
        name = "رأس السنة الأمازيغية"
        self.assertHolidayName(name, (f"{year}-01-14" for year in range(2024, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2024))

    def test_labor_day(self):
        self.assertHolidayName("عيد العمال", (f"{year}-05-01" for year in self.full_range))

    def test_throne_day(self):
        name = "عيد العرش"
        self.assertHolidayName(name, (f"{year}-03-03" for year in range(self.start_year, 2000)))
        self.assertHolidayName(name, (f"{year}-07-30" for year in range(2000, self.end_year)))

    def test_oued_ed_dahab_day(self):
        name = "ذكرى استرجاع إقليم وادي الذهب"
        self.assertHolidayName(name, (f"{year}-08-14" for year in range(1980, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1980))

    def test_revolution_day(self):
        self.assertHolidayName(
            "ذكرى ثورة الملك والشعب", (f"{year}-08-20" for year in self.full_range)
        )

    def test_youth_day(self):
        name = "عيد الشباب"
        self.assertHolidayName(name, (f"{year}-07-09" for year in range(self.start_year, 2000)))
        self.assertHolidayName(name, (f"{year}-08-21" for year in range(2000, self.end_year)))

    def test_unity_day(self):
        name = "عيد الوحدة"
        self.assertHolidayName(name, (f"{year}-10-31" for year in range(2026, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2026))

    def test_green_march(self):
        self.assertHolidayName(
            "ذكرى المسيرة الخضراء", (f"{year}-11-06" for year in self.full_range)
        )

    def test_independence_day(self):
        self.assertHolidayName("عيد الاستقلال", (f"{year}-11-18" for year in self.full_range))

    def test_eid_al_fitr(self):
        name = "عيد الفطر"
        self.assertHolidayName(
            name,
            "2020-05-24",
            "2021-05-13",
            "2022-05-02",
            "2023-04-22",
            "2024-04-10",
            "2025-03-31",
            "2026-03-20",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)
        self.assertGovernmentHolidayName(
            name,
            "2020-05-25",
            "2021-05-14",
            "2022-05-03",
            "2023-04-23",
            "2024-04-11",
            "2025-04-01",
            "2026-03-21",
        )
        self.assertGovernmentIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_eid_al_adha(self):
        name = "عيد الأضحى"
        self.assertHolidayName(
            name,
            "2006-01-11",
            "2006-12-31",
            "2020-07-31",
            "2021-07-21",
            "2022-07-10",
            "2023-06-29",
            "2024-06-17",
            "2025-06-07",
            "2026-05-27",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)
        self.assertGovernmentHolidayName(
            name,
            "2006-01-12",
            "2007-01-01",
            "2020-08-01",
            "2021-07-22",
            "2022-07-11",
            "2023-06-30",
            "2024-06-18",
            "2025-06-08",
            "2026-05-28",
        )
        self.assertGovernmentIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_islamic_new_year(self):
        name = "رأس السنة الهجرية"
        self.assertHolidayName(
            name,
            "2008-01-10",
            "2008-12-29",
            "2020-08-21",
            "2021-08-10",
            "2022-07-30",
            "2023-07-19",
            "2024-07-07",
            "2025-06-27",
            "2026-06-17",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_prophets_birthday(self):
        name = "عيد المولد النبوي"
        self.assertHolidayName(
            name,
            "2015-01-04",
            "2015-12-24",
            "2020-10-29",
            "2021-10-19",
            "2022-10-09",
            "2023-09-28",
            "2024-09-16",
            "2025-09-05",
            "2026-08-25",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)
        self.assertGovernmentHolidayName(
            name,
            "2015-01-05",
            "2015-12-25",
            "2020-10-30",
            "2021-10-20",
            "2022-10-10",
            "2023-09-29",
            "2024-09-17",
            "2025-09-06",
            "2026-08-26",
        )
        self.assertGovernmentIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_2023_public(self):
        self.assertHolidaysInYear(
            2023,
            ("2023-01-11", "ذكرى تقديم وثيقة الاستقلال"),
            ("2023-04-22", "عيد الفطر"),
            ("2023-05-01", "عيد العمال"),
            ("2023-06-29", "عيد الأضحى"),
            ("2023-07-19", "رأس السنة الهجرية"),
            ("2023-07-30", "عيد العرش"),
            ("2023-08-14", "ذكرى استرجاع إقليم وادي الذهب"),
            ("2023-08-20", "ذكرى ثورة الملك والشعب"),
            ("2023-08-21", "عيد الشباب"),
            ("2023-09-28", "عيد المولد النبوي"),
            ("2023-11-06", "ذكرى المسيرة الخضراء"),
            ("2023-11-18", "عيد الاستقلال"),
        )

    def test_2023_government(self):
        self.assertGovernmentHolidaysInYear(
            2023,
            ("2023-01-01", "رأس السنة الميلادية"),
            ("2023-04-23", "عيد الفطر"),
            ("2023-06-30", "عيد الأضحى"),
            ("2023-09-29", "عيد المولد النبوي"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2026-01-01", "رأس السنة الميلادية"),
            ("2026-01-11", "ذكرى تقديم وثيقة الاستقلال"),
            ("2026-01-14", "رأس السنة الأمازيغية"),
            ("2026-03-20", "عيد الفطر"),
            ("2026-03-21", "عيد الفطر"),
            ("2026-05-01", "عيد العمال"),
            ("2026-05-27", "عيد الأضحى"),
            ("2026-05-28", "عيد الأضحى"),
            ("2026-06-17", "رأس السنة الهجرية"),
            ("2026-07-30", "عيد العرش"),
            ("2026-08-14", "ذكرى استرجاع إقليم وادي الذهب"),
            ("2026-08-20", "ذكرى ثورة الملك والشعب"),
            ("2026-08-21", "عيد الشباب"),
            ("2026-08-25", "عيد المولد النبوي"),
            ("2026-08-26", "عيد المولد النبوي"),
            ("2026-10-31", "عيد الوحدة"),
            ("2026-11-06", "ذكرى المسيرة الخضراء"),
            ("2026-11-18", "عيد الاستقلال"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2026-01-01", "New Year's Day"),
            ("2026-01-11", "Proclamation of Independence Day"),
            ("2026-01-14", "Amazigh New Year"),
            ("2026-03-20", "Eid al-Fitr"),
            ("2026-03-21", "Eid al-Fitr"),
            ("2026-05-01", "Labor Day"),
            ("2026-05-27", "Eid al-Adha"),
            ("2026-05-28", "Eid al-Adha"),
            ("2026-06-17", "Islamic New Year"),
            ("2026-07-30", "Throne Day"),
            ("2026-08-14", "Oued Ed-Dahab Day"),
            ("2026-08-20", "Revolution Day"),
            ("2026-08-21", "Youth Day"),
            ("2026-08-25", "Prophet's Birthday"),
            ("2026-08-26", "Prophet's Birthday"),
            ("2026-10-31", "Unity Day"),
            ("2026-11-06", "Green March"),
            ("2026-11-18", "Independence Day"),
        )

    def test_l10n_es(self):
        self.assertLocalizedHolidays(
            "es",
            ("2026-01-01", "Año Nuevo"),
            ("2026-01-11", "Aniversario del Manifiesto de la Independencia"),
            ("2026-01-14", "Año Nuevo amazigh"),
            ("2026-03-20", "Eid al-Fitr"),
            ("2026-03-21", "Eid al-Fitr"),
            ("2026-05-01", "Fiesta del Trabajo"),
            ("2026-05-27", "Eid al-Adha"),
            ("2026-05-28", "Eid al-Adha"),
            ("2026-06-17", "Año Nuevo de la Hégira"),
            ("2026-07-30", "Fiesta del Trono"),
            ("2026-08-14", "Aniversario de la Recuperación de la Provincia de Oued Eddahab"),
            ("2026-08-20", "Fiesta de la Revolución del Rey y del Pueblo"),
            ("2026-08-21", "Fiesta de la Juventud"),
            ("2026-08-25", "Aïd Al-Mawlid Annabawi"),
            ("2026-08-26", "Aïd Al-Mawlid Annabawi"),
            ("2026-10-31", "Fiesta de la Unidad"),
            ("2026-11-06", "Fiesta de la Marcha Verde"),
            ("2026-11-18", "Fiesta de la Independencia"),
        )

    def test_l10n_fr(self):
        self.assertLocalizedHolidays(
            "fr",
            ("2026-01-01", "Nouvel An"),
            ("2026-01-11", "Anniversaire du Manifeste de l'Indépendance"),
            ("2026-01-14", "Nouvel An amazigh"),
            ("2026-03-20", "Aïd al-Fitr"),
            ("2026-03-21", "Aïd al-Fitr"),
            ("2026-05-01", "Fête du Travail"),
            ("2026-05-27", "Aïd al-Adha"),
            ("2026-05-28", "Aïd al-Adha"),
            ("2026-06-17", "Jour de l'An hégire"),
            ("2026-07-30", "Fête du Trône"),
            ("2026-08-14", "Anniversaire de la récupération d'Oued Eddahab"),
            ("2026-08-20", "Anniversaire de la Révolution du Roi et du Peuple"),
            ("2026-08-21", "Fête de la Jeunesse"),
            ("2026-08-25", "Aïd Al-Mawlid Annabawi"),
            ("2026-08-26", "Aïd Al-Mawlid Annabawi"),
            ("2026-10-31", "Fête de l'Unité"),
            ("2026-11-06", "Anniversaire de la Marche Verte"),
            ("2026-11-18", "Fête de l'Indépendance"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2026-01-01", "नए साल का दिन"),
            ("2026-01-11", "स्वतंत्रता घोषणापत्र प्रस्तुत करने की वर्षगाँठ"),
            ("2026-01-14", "अमाज़ीग नव वर्ष"),
            ("2026-03-20", "ईद-उल-फितर"),
            ("2026-03-21", "ईद-उल-फितर"),
            ("2026-05-01", "मजदूर दिवस"),
            ("2026-05-27", "ईद-उल-ज़ुहा"),
            ("2026-05-28", "ईद-उल-ज़ुहा"),
            ("2026-06-17", "इस्लामी नव वर्ष"),
            ("2026-07-30", "सिंहासन दिवस"),
            ("2026-08-14", "ओएद एड-दहब प्रांत की पुनर्प्राप्ति की वर्षगाँठ"),
            ("2026-08-20", "राजा और जनता की क्रांति की वर्षगाँठ"),
            ("2026-08-21", "युवा दिवस"),
            ("2026-08-25", "मिलाद-उन-नबी"),
            ("2026-08-26", "मिलाद-उन-नबी"),
            ("2026-10-31", "एकता दिवस"),
            ("2026-11-06", "हरित मार्च"),
            ("2026-11-18", "स्वतंत्रता दिवस"),
        )

    def test_l10n_zgh(self):
        self.assertLocalizedHolidays(
            "zgh",
            ("2026-01-01", "ⴰⵙⴳⴳⴰⵙ ⴰⵎⴰⵢⵏⵓ"),
            ("2026-01-11", "ⴰⵙⵎⵏⵉⴷ ⵏ ⵡⴰⵔⵔⴰ ⵏ ⵜⵙⵉⵎⴰⵏⵜ"),
            ("2026-01-14", "ⴰⵙⴳⴳⴰⵙ ⴰⵎⴰⵢⵏⵓ ⴰⵎⴰⵣⵉⵖ"),
            ("2026-03-20", "ⴰⵎⵓⴷ ⵏ ⵜⵉⵙⵙⵉ"),
            ("2026-03-21", "ⴰⵎⵓⴷ ⵏ ⵜⵉⵙⵙⵉ"),
            ("2026-05-01", "ⵜⴰⴼⵓⴳⵍⴰ ⵏ ⵉⵏⵉⴹⵉ"),
            ("2026-05-27", "ⴰⵎⵓⴷ ⵏ ⵜⴼⴰⵙⴽⴰ"),
            ("2026-05-28", "ⴰⵎⵓⴷ ⵏ ⵜⴼⴰⵙⴽⴰ"),
            ("2026-06-17", "ⴰⵢⵢⵓⵔ ⵏ ⵜⵄⵛⵓⵕⵜ"),
            ("2026-07-30", "ⵜⴰⴼⵓⴳⵍⴰ ⵏ ⵓⴷⴰⴱⵓ"),
            ("2026-08-14", "ⴰⵙⵙ ⵏ ⵉⵎⵏⵖⵉ ⵏ ⵡⴰⴷ ⴷⴷⴰⵀⴰⴱ"),
            ("2026-08-20", "ⴰⴽⵜⵜⴰⵢ ⵏ ⵜⴳⵔⴰⵡⵍⴰ ⵏ ⵓⴳⵍⵍⵉⴷ ⴷ ⵓⵎⴰⴷⴰⵏ"),
            ("2026-08-21", "ⵜⴰⴼⵓⴳⵍⴰ ⵏ ⵜⵄⵓⵔⵔⵎⴰ"),
            ("2026-08-25", "ⴰⵎⵓⴷ ⵏ ⵜⵔⵡⴰⵢⵉⵏ"),
            ("2026-08-26", "ⴰⵎⵓⴷ ⵏ ⵜⵔⵡⴰⵢⵉⵏ"),
            ("2026-10-31", "ⵜⴰⴼⵓⴳⵍⴰ ⵏ ⵜⴰⵎⵓⵏⵜ"),
            ("2026-11-06", "ⴰⴽⵜⵜⴰⵢ ⵏ ⵜⵡⴰⴷⴰ ⵜⴰⵣⴳⵣⴰⵡⵜ"),
            ("2026-11-18", "ⵜⴰⴼⵓⴳⵍⴰ ⵏ ⵜⵙⵉⵎⴰⵏⵜ"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2026-01-01", "نئے سال کا دن"),
            ("2026-01-11", "آزادی کی دستاویز پیش کرنے کی یاد"),
            ("2026-01-14", "امازیغی نیا سال"),
            ("2026-03-20", "عید الفطر"),
            ("2026-03-21", "عید الفطر"),
            ("2026-05-01", "یوم مزدور"),
            ("2026-05-27", "عید الاضحی"),
            ("2026-05-28", "عید الاضحی"),
            ("2026-06-17", "اسلامی نیا سال"),
            ("2026-07-30", "یوم تخت"),
            ("2026-08-14", "وادی الذہب کی بازیابی کی یاد"),
            ("2026-08-20", "بادشاہ اور عوام کے انقلاب کی یاد"),
            ("2026-08-21", "یوم نوجوانان"),
            ("2026-08-25", "عید میلاد النبی"),
            ("2026-08-26", "عید میلاد النبی"),
            ("2026-10-31", "یوم اتحاد"),
            ("2026-11-06", "سبز مارچ کی یاد"),
            ("2026-11-18", "یوم آزادی"),
        )
