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

from holidays.countries.oman import Oman
from tests.common import CommonCountryTests


class TestOman(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Oman)

    def test_accession_day(self):
        name = "اليوم الوطني لتولي السلطان"
        self.assertHolidayName(
            name,
            (f"{year}-01-11" for year in (2024, *range(2027, self.end_year))),
        )
        self.assertHolidayName(name, "2023-01-12", "2025-01-12", "2026-01-15")
        self.assertNoHoliday("2023-01-11", "2025-01-11", "2026-01-11")
        self.assertNoHolidayName(name, range(self.start_year, 2023))

    def test_renaissance_day(self):
        name = "يوم النهضة"
        self.assertHolidayName(name, (f"{year}-07-23" for year in range(self.start_year, 2020)))
        self.assertNoHolidayName(name, range(2020, self.end_year))

    def test_national_day(self):
        name = "يوم وطني"
        self.assertHolidayName(
            name,
            "2020-11-25",
            "2020-11-26",
            "2021-11-28",
            "2021-11-29",
            "2022-11-30",
            "2022-12-01",
            "2023-11-22",
            "2023-11-23",
            "2024-11-20",
            "2024-11-21",
            "2025-11-26",
            "2025-11-27",
            "2026-11-25",
            "2026-11-26",
        )
        self.assertHolidayName(name, (f"{year}-11-20" for year in range(2027, self.end_year)))
        self.assertHolidayName(name, (f"{year}-11-21" for year in range(2027, self.end_year)))
        self.assertHolidayNameCount(name, 2, range(2020, self.end_year))
        self.assertNoHolidayName(name, range(self.start_year, 2020))

    def test_islamic_new_year(self):
        name = "رأس السنة الهجرية"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-08-23",
            "2021-08-10",
            "2022-07-31",
            "2023-07-20",
            "2024-07-07",
            "2025-06-29",
            "2026-06-18",
        )
        self.assertNoHolidayName(name, "2020-08-21", "2022-07-30")
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_mawlid(self):
        name = "مولد النبي"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-10-29",
            "2021-10-19",
            "2022-10-09",
            "2023-09-28",
            "2024-09-15",
            "2025-09-07",
            "2026-08-27",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_isra_and_miraj(self):
        name = "الإسراء والمعراج"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-03-22",
            "2021-03-11",
            "2022-03-01",
            "2023-02-19",
            "2024-02-08",
            "2025-01-30",
            "2026-01-18",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_eid_al_fitr(self):
        name = "عيد الفطر"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-05-22",
            "2020-05-23",
            "2020-05-24",
            "2020-05-25",
            "2020-05-26",
            "2021-05-12",
            "2021-05-13",
            "2021-05-14",
            "2021-05-15",
            "2022-05-01",
            "2022-05-02",
            "2022-05-03",
            "2022-05-04",
            "2022-05-05",
            "2023-04-20",
            "2023-04-21",
            "2023-04-22",
            "2023-04-23",
            "2023-04-24",
            "2024-04-09",
            "2024-04-10",
            "2024-04-11",
            "2024-04-12",
            "2025-03-29",
            "2025-03-30",
            "2025-03-31",
            "2025-04-01",
            "2025-04-02",
            "2025-04-03",
            "2026-03-19",
            "2026-03-20",
            "2026-03-21",
            "2026-03-22",
            "2026-03-23",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_eid_al_adha(self):
        name = "عيد الأضحى"
        self.assertIslamicNoEstimatedHolidayName(
            name,
            "2020-07-30",
            "2020-07-31",
            "2020-08-01",
            "2020-08-02",
            "2020-08-03",
            "2020-08-04",
            "2020-08-05",
            "2020-08-06",
            "2021-07-18",
            "2021-07-19",
            "2021-07-20",
            "2021-07-21",
            "2021-07-22",
            "2022-07-08",
            "2022-07-09",
            "2022-07-10",
            "2022-07-11",
            "2022-07-12",
            "2023-06-27",
            "2023-06-28",
            "2023-06-29",
            "2023-06-30",
            "2024-06-16",
            "2024-06-17",
            "2024-06-18",
            "2024-06-19",
            "2024-06-20",
            "2025-06-05",
            "2025-06-06",
            "2025-06-07",
            "2025-06-08",
            "2025-06-09",
            "2026-05-26",
            "2026-05-27",
            "2026-05-28",
            "2026-05-29",
        )
        self.assertIslamicNoEstimatedHolidayNameCount(
            name,
            4,
            set(self.full_range)
            - {1974, 2006, 2007, 2020, 2021, 2022, 2024, 2025, 2028, 2033, 2039, 2040},
        )
        self.assertIslamicNoEstimatedHolidayNameCount(
            name, 5, 2021, 2022, 2024, 2025, 2028, 2033, 2040
        )
        self.assertIslamicNoEstimatedHolidayNameCount(name, 6, 2006, 2007)
        self.assertIslamicNoEstimatedHolidayNameCount(name, 8, 1974, 2020, 2039)

    def test_official_mourning(self):
        name = "حداد رسمي"
        self.assertHolidayName(
            name,
            "2020-01-12",
            "2020-01-13",
            "2020-01-14",
            "2020-09-30",
            "2020-10-01",
            "2020-10-02",
            "2023-12-16",
            "2023-12-17",
            "2023-12-18",
        )
        self.assertHolidayNameCount(name, 6, 2020)
        self.assertHolidayNameCount(name, 3, 2023)

    def test_weekend(self):
        for dt in (
            "2013-04-25",  # THU.
            "2013-04-26",  # FRI.
            "2013-05-03",  # FRI.
            "2013-05-04",  # SAT.
        ):
            self.assertTrue(self.holidays.is_weekend(dt))

        for dt in (
            "2013-04-27",  # SAT.
            "2013-04-28",  # SUN.
            "2013-05-02",  # THU.
            "2013-05-05",  # SUN.
        ):
            self.assertFalse(self.holidays.is_weekend(dt))

    def test_2019(self):
        self.assertHolidaysInYear(
            2019,
            ("2019-04-03", "الإسراء والمعراج"),
            ("2019-06-03", "عيد الفطر"),
            ("2019-06-04", "عيد الفطر"),
            ("2019-06-05", "عيد الفطر"),
            ("2019-06-06", "عيد الفطر"),
            ("2019-07-23", "يوم النهضة"),
            ("2019-08-10", "عيد الأضحى"),
            ("2019-08-11", "عيد الأضحى"),
            ("2019-08-12", "عيد الأضحى"),
            ("2019-08-13", "عيد الأضحى"),
            ("2019-09-01", "رأس السنة الهجرية"),
            ("2019-11-09", "مولد النبي"),
        )

    def test_2021(self):
        self.assertHolidaysInYear(
            2021,
            ("2021-03-11", "الإسراء والمعراج"),
            ("2021-05-12", "عيد الفطر"),
            ("2021-05-13", "عيد الفطر"),
            ("2021-05-14", "عيد الفطر"),
            ("2021-05-15", "عيد الفطر"),
            ("2021-07-18", "عيد الأضحى"),
            ("2021-07-19", "عيد الأضحى"),
            ("2021-07-20", "عيد الأضحى"),
            ("2021-07-21", "عيد الأضحى"),
            ("2021-07-22", "عيد الأضحى"),
            ("2021-08-10", "رأس السنة الهجرية"),
            ("2021-10-19", "مولد النبي"),
            ("2021-11-28", "يوم وطني"),
            ("2021-11-29", "يوم وطني"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2023-01-12", "اليوم الوطني لتولي السلطان"),
            ("2023-02-19", "الإسراء والمعراج"),
            ("2023-04-20", "عيد الفطر"),
            ("2023-04-21", "عيد الفطر"),
            ("2023-04-22", "عيد الفطر"),
            ("2023-04-23", "عيد الفطر"),
            ("2023-04-24", "عيد الفطر"),
            ("2023-06-27", "عيد الأضحى"),
            ("2023-06-28", "عيد الأضحى"),
            ("2023-06-29", "عيد الأضحى"),
            ("2023-06-30", "عيد الأضحى"),
            ("2023-07-20", "رأس السنة الهجرية"),
            ("2023-09-28", "مولد النبي"),
            ("2023-11-22", "يوم وطني"),
            ("2023-11-23", "يوم وطني"),
            ("2023-12-16", "حداد رسمي"),
            ("2023-12-17", "حداد رسمي"),
            ("2023-12-18", "حداد رسمي"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2023-01-12", "Sultan's Accession Day"),
            ("2023-02-19", "Isra' and Mi'raj"),
            ("2023-04-20", "Eid al-Fitr"),
            ("2023-04-21", "Eid al-Fitr"),
            ("2023-04-22", "Eid al-Fitr"),
            ("2023-04-23", "Eid al-Fitr"),
            ("2023-04-24", "Eid al-Fitr"),
            ("2023-06-27", "Eid al-Adha"),
            ("2023-06-28", "Eid al-Adha"),
            ("2023-06-29", "Eid al-Adha"),
            ("2023-06-30", "Eid al-Adha"),
            ("2023-07-20", "Islamic New Year"),
            ("2023-09-28", "Prophet's Birthday"),
            ("2023-11-22", "National Day"),
            ("2023-11-23", "National Day"),
            ("2023-12-16", "Official Mourning"),
            ("2023-12-17", "Official Mourning"),
            ("2023-12-18", "Official Mourning"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2023-01-12", "सुल्तान का राज्यारोहण दिवस"),
            ("2023-02-19", "शब-ए-मेराज"),
            ("2023-04-20", "ईद-उल-फितर"),
            ("2023-04-21", "ईद-उल-फितर"),
            ("2023-04-22", "ईद-उल-फितर"),
            ("2023-04-23", "ईद-उल-फितर"),
            ("2023-04-24", "ईद-उल-फितर"),
            ("2023-06-27", "ईद-उल-ज़ुहा"),
            ("2023-06-28", "ईद-उल-ज़ुहा"),
            ("2023-06-29", "ईद-उल-ज़ुहा"),
            ("2023-06-30", "ईद-उल-ज़ुहा"),
            ("2023-07-20", "इस्लामी नव वर्ष"),
            ("2023-09-28", "मिलाद-उन-नबी"),
            ("2023-11-22", "राष्ट्रीय दिवस"),
            ("2023-11-23", "राष्ट्रीय दिवस"),
            ("2023-12-16", "राजकीय शोक"),
            ("2023-12-17", "राजकीय शोक"),
            ("2023-12-18", "राजकीय शोक"),
        )

    def test_l10n_kn(self):
        self.assertLocalizedHolidays(
            "kn",
            ("2023-01-12", "ಸುಲ್ತಾನರ ಸಿಂಹಾಸನಾರೋಹಣ ದಿನ"),
            ("2023-02-19", "ಇಸ್ರಾ ಮತ್ತು ಮಿರಾಜ್"),
            ("2023-04-20", "ಈದ್ ಅಲ್-ಫಿತರ್"),
            ("2023-04-21", "ಈದ್ ಅಲ್-ಫಿತರ್"),
            ("2023-04-22", "ಈದ್ ಅಲ್-ಫಿತರ್"),
            ("2023-04-23", "ಈದ್ ಅಲ್-ಫಿತರ್"),
            ("2023-04-24", "ಈದ್ ಅಲ್-ಫಿತರ್"),
            ("2023-06-27", "ಈದ್ ಅಲ್-ಅಧಾ"),
            ("2023-06-28", "ಈದ್ ಅಲ್-ಅಧಾ"),
            ("2023-06-29", "ಈದ್ ಅಲ್-ಅಧಾ"),
            ("2023-06-30", "ಈದ್ ಅಲ್-ಅಧಾ"),
            ("2023-07-20", "ಇಸ್ಲಾಮಿಕ್ ಹೊಸ ವರ್ಷ"),
            ("2023-09-28", "ಈದ್ ಮಿಲಾದ್-ಉನ್-ನಬಿ"),
            ("2023-11-22", "ರಾಷ್ಟ್ರೀಯ ದಿನ"),
            ("2023-11-23", "ರಾಷ್ಟ್ರೀಯ ದಿನ"),
            ("2023-12-16", "ಅಧಿಕೃತ ಶೋಕಾಚರಣೆ"),
            ("2023-12-17", "ಅಧಿಕೃತ ಶೋಕಾಚರಣೆ"),
            ("2023-12-18", "ಅಧಿಕೃತ ಶೋಕಾಚರಣೆ"),
        )

    def test_l10n_ml(self):
        self.assertLocalizedHolidays(
            "ml",
            ("2023-01-12", "സുൽത്താന്റെ സ്ഥാനാരോഹണ ദിനം"),
            ("2023-02-19", "ഇസ്റാഅ്, മിഅ്റാജ്"),
            ("2023-04-20", "ചെറിയ പെരുന്നാൾ"),
            ("2023-04-21", "ചെറിയ പെരുന്നാൾ"),
            ("2023-04-22", "ചെറിയ പെരുന്നാൾ"),
            ("2023-04-23", "ചെറിയ പെരുന്നാൾ"),
            ("2023-04-24", "ചെറിയ പെരുന്നാൾ"),
            ("2023-06-27", "ബലിപെരുന്നാൾ"),
            ("2023-06-28", "ബലിപെരുന്നാൾ"),
            ("2023-06-29", "ബലിപെരുന്നാൾ"),
            ("2023-06-30", "ബലിപെരുന്നാൾ"),
            ("2023-07-20", "ഇസ്‌ലാമിക പുതുവർഷം"),
            ("2023-09-28", "നബിദിനം"),
            ("2023-11-22", "ദേശീയ ദിനം"),
            ("2023-11-23", "ദേശീയ ദിനം"),
            ("2023-12-16", "ഔദ്യോഗിക ദുഃഖാചരണം"),
            ("2023-12-17", "ഔദ്യോഗിക ദുഃഖാചരണം"),
            ("2023-12-18", "ഔദ്യോഗിക ദുഃഖാചരണം"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2023-01-12", "سلطان کی تخت نشینی کا قومی دن"),
            ("2023-02-19", "اسراء و معراج"),
            ("2023-04-20", "عید الفطر"),
            ("2023-04-21", "عید الفطر"),
            ("2023-04-22", "عید الفطر"),
            ("2023-04-23", "عید الفطر"),
            ("2023-04-24", "عید الفطر"),
            ("2023-06-27", "عید الاضحی"),
            ("2023-06-28", "عید الاضحی"),
            ("2023-06-29", "عید الاضحی"),
            ("2023-06-30", "عید الاضحی"),
            ("2023-07-20", "اسلامی نیا سال"),
            ("2023-09-28", "عید میلاد النبی"),
            ("2023-11-22", "قومی دن"),
            ("2023-11-23", "قومی دن"),
            ("2023-12-16", "سرکاری سوگ"),
            ("2023-12-17", "سرکاری سوگ"),
            ("2023-12-18", "سرکاری سوگ"),
        )
