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

from holidays.countries.qatar import Qatar
from tests.common import CommonCountryTests


class TestQatar(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Qatar)

    def test_special_holidays(self):
        self.assertHoliday(
            "2025-01-02",
        )

    def test_sports_day(self):
        name = "اليوم الوطني للرياضة"
        self.assertHolidayName(
            name,
            "2012-02-14",
            "2013-02-12",
            "2014-02-11",
            "2015-02-10",
            "2016-02-09",
            "2017-02-14",
            "2018-02-13",
            "2019-02-12",
            "2020-02-11",
            "2021-02-09",
            "2022-02-08",
            "2023-02-14",
            "2024-02-13",
            "2025-02-11",
            "2026-02-10",
            "2027-02-09",
            "2028-02-08",
            "2029-02-13",
            "2030-02-12",
        )
        self.assertHolidayName(name, range(2012, self.end_year))
        self.assertNoHolidayName(name, range(self.start_year, 2012))

    def test_qatar_national_day(self):
        name = "اليوم الوطني لقطر"
        self.assertHolidayName(name, (f"{year}-12-18" for year in range(2007, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2007))
        self.assertHolidayName(
            name,
            "2013-12-19",
            "2015-12-20",
            "2017-12-17",
            "2019-12-19",
            "2020-12-17",
            "2021-12-19",
            "2023-12-17",
            "2024-12-19",
        )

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
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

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
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_new_years_day(self):
        name = "رأس السنة الميلادية"
        self.assertNoHolidayName(name)
        self.assertBankHolidayName(name, (f"{year}-01-01" for year in self.full_range))

    def test_march_bank_holiday(self):
        name = "عطلة البنك"
        self.assertNoHolidayName(name)
        self.assertBankHolidayName(
            name,
            "2020-03-01",
            "2021-03-07",
            "2022-03-06",
            "2023-03-05",
            "2024-03-03",
            "2025-03-02",
        )
        self.assertBankHolidayName(name, range(2010, self.end_year))
        self.assertNoBankHolidayName(name, range(self.start_year, 2010))

    def test_weekend(self):
        for dt in (
            "2003-07-24",  # THU.
            "2003-07-25",  # FRI.
            "2003-07-31",  # THU.
            "2003-08-01",  # FRI.
            "2003-08-02",  # SAT.
        ):
            self.assertTrue(self.holidays.is_weekend(dt))

        for dt in (
            "2003-07-26",  # SAT.
            "2003-07-27",  # SUN.
            "2003-08-03",  # SUN.
            "2003-08-07",  # THU.
        ):
            self.assertFalse(self.holidays.is_weekend(dt))

    def test_2011(self):
        self.assertHolidaysInYear(
            2011,
            ("2011-08-31", "عيد الفطر"),
            ("2011-09-01", "عيد الفطر"),
            ("2011-09-02", "عيد الفطر"),
            ("2011-11-06", "عيد الأضحى"),
            ("2011-11-07", "عيد الأضحى"),
            ("2011-11-08", "عيد الأضحى"),
            ("2011-12-18", "اليوم الوطني لقطر"),
        )

    def test_bank_2024(self):
        self.assertBankHolidaysInYear(
            2024,
            ("2024-01-01", "رأس السنة الميلادية"),
            ("2024-03-03", "عطلة البنك"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2012-01-01", "رأس السنة الميلادية"),
            ("2012-02-14", "اليوم الوطني للرياضة"),
            ("2012-03-04", "عطلة البنك"),
            ("2012-08-19", "عيد الفطر"),
            ("2012-08-20", "عيد الفطر"),
            ("2012-08-21", "عيد الفطر"),
            ("2012-10-26", "عيد الأضحى"),
            ("2012-10-27", "عيد الأضحى"),
            ("2012-10-28", "عيد الأضحى"),
            ("2012-12-18", "اليوم الوطني لقطر"),
        )

    def test_l10n_bn(self):
        self.assertLocalizedHolidays(
            "bn",
            ("2012-01-01", "নববর্ষের দিন"),
            ("2012-02-14", "জাতীয় ক্রীড়া দিবস"),
            ("2012-03-04", "মার্চ ব্যাংক ছুটি"),
            ("2012-08-19", "ঈদুল ফিতর"),
            ("2012-08-20", "ঈদুল ফিতর"),
            ("2012-08-21", "ঈদুল ফিতর"),
            ("2012-10-26", "ঈদুল আজহা"),
            ("2012-10-27", "ঈদুল আজহা"),
            ("2012-10-28", "ঈদুল আজহা"),
            ("2012-12-18", "কাতারের জাতীয় দিবস"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2012-01-01", "New Year's Day"),
            ("2012-02-14", "National Sports Day"),
            ("2012-03-04", "March Bank Holiday"),
            ("2012-08-19", "Eid al-Fitr"),
            ("2012-08-20", "Eid al-Fitr"),
            ("2012-08-21", "Eid al-Fitr"),
            ("2012-10-26", "Eid al-Adha"),
            ("2012-10-27", "Eid al-Adha"),
            ("2012-10-28", "Eid al-Adha"),
            ("2012-12-18", "Qatar National Day"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2012-01-01", "नए साल का दिन"),
            ("2012-02-14", "राष्ट्रीय खेल दिवस"),
            ("2012-03-04", "मार्च बैंक अवकाश"),
            ("2012-08-19", "ईद-उल-फितर"),
            ("2012-08-20", "ईद-उल-फितर"),
            ("2012-08-21", "ईद-उल-फितर"),
            ("2012-10-26", "ईद-उल-ज़ुहा"),
            ("2012-10-27", "ईद-उल-ज़ुहा"),
            ("2012-10-28", "ईद-उल-ज़ुहा"),
            ("2012-12-18", "क़तर राष्ट्रीय दिवस"),
        )

    def test_l10n_kn(self):
        self.assertLocalizedHolidays(
            "kn",
            ("2012-01-01", "ಹೊಸ ವರ್ಷದ ದಿನ"),
            ("2012-02-14", "ರಾಷ್ಟ್ರೀಯ ಕ್ರೀಡಾ ದಿನ"),
            ("2012-03-04", "ಮಾರ್ಚ್ ಬ್ಯಾಂಕ್ ರಜೆ"),
            ("2012-08-19", "ಈದ್ ಅಲ್-ಫಿತರ್"),
            ("2012-08-20", "ಈದ್ ಅಲ್-ಫಿತರ್"),
            ("2012-08-21", "ಈದ್ ಅಲ್-ಫಿತರ್"),
            ("2012-10-26", "ಈದ್ ಅಲ್-ಅಧಾ"),
            ("2012-10-27", "ಈದ್ ಅಲ್-ಅಧಾ"),
            ("2012-10-28", "ಈದ್ ಅಲ್-ಅಧಾ"),
            ("2012-12-18", "ಕತಾರ್ ರಾಷ್ಟ್ರೀಯ ದಿನ"),
        )

    def test_l10n_ml(self):
        self.assertLocalizedHolidays(
            "ml",
            ("2012-01-01", "പുതുവത്സര ദിനം"),
            ("2012-02-14", "ദേശീയ കായിക ദിനം"),
            ("2012-03-04", "മാർച്ച് ബാങ്ക് അവധി"),
            ("2012-08-19", "ചെറിയ പെരുന്നാൾ"),
            ("2012-08-20", "ചെറിയ പെരുന്നാൾ"),
            ("2012-08-21", "ചെറിയ പെരുന്നാൾ"),
            ("2012-10-26", "ബലിപെരുന്നാൾ"),
            ("2012-10-27", "ബലിപെരുന്നാൾ"),
            ("2012-10-28", "ബലിപെരുന്നാൾ"),
            ("2012-12-18", "ഖത്തർ ദേശീയ ദിനം"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2012-01-01", "نئے سال کا دن"),
            ("2012-02-14", "کھیلوں کا قومی دن"),
            ("2012-03-04", "بینک کی تعطیل"),
            ("2012-08-19", "عید الفطر"),
            ("2012-08-20", "عید الفطر"),
            ("2012-08-21", "عید الفطر"),
            ("2012-10-26", "عید الاضحی"),
            ("2012-10-27", "عید الاضحی"),
            ("2012-10-28", "عید الاضحی"),
            ("2012-12-18", "قطر کا قومی دن"),
        )
