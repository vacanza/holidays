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

from holidays.countries.nepal import Nepal
from tests.common import CommonCountryTests


class TestNepal(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Nepal)
        cls.no_estimated_holidays = Nepal(islamic_show_estimated=False, years=cls.full_range)

    def test_special_holidays(self):
        name_day_of_national_mourning = "राष्ट्रिय शोक दिवस"
        name_tihar_holiday = "तिहार बिदा"

        for dt, name in (
            ("2011-03-06", name_day_of_national_mourning),
            ("2016-02-10", name_day_of_national_mourning),
            ("2021-11-07", name_tihar_holiday),
            ("2022-10-28", name_tihar_holiday),
            ("2023-01-16", name_day_of_national_mourning),
            ("2023-02-13", "जनयुद्ध दिवस"),
            ("2023-09-14", name_day_of_national_mourning),
            ("2023-11-16", name_tihar_holiday),
            ("2024-11-04", name_tihar_holiday),
            ("2025-10-24", name_tihar_holiday),
        ):
            self.assertHolidayName(name, dt)

    def test_prithvi_jayanti(self):
        name = "पृथ्वी जयन्ती"
        self.assertHolidayName(name, (f"{year}-01-11" for year in range(2023, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2023))

    def test_martyrs_day(self):
        name = "शहीद दिवस"
        dt = (
            "2021-01-29",
            "2022-01-30",
            "2023-01-30",
            "2024-01-30",
            "2025-01-29",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2019), range(2021, 2034))
        self.assertNoHolidayName(name, range(2019, 2021), range(2034, self.end_year))
        dt = (
            "2019-01-30",
            "2020-01-30",
        )
        self.assertWorkdayHolidayName(name, dt)
        self.assertNoWorkdayHolidayName(
            name, range(self.start_year, 2019), range(2021, self.end_year)
        )

    def test_national_democracy_day(self):
        name = "राष्ट्रिय प्रजातन्त्र दिवस"
        dt = (
            "2021-02-19",
            "2022-02-19",
            "2023-02-19",
            "2024-02-19",
            "2025-02-19",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2019), range(2021, 2034))
        self.assertNoHolidayName(name, range(2019, 2021), range(2034, self.end_year))
        dt = (
            "2019-02-19",
            "2020-02-19",
        )
        self.assertWorkdayHolidayName(name, dt)
        self.assertNoWorkdayHolidayName(
            name, range(self.start_year, 2019), range(2021, self.end_year)
        )

    def test_womens_day(self):
        self.assertHolidayName(
            "अन्तर्राष्ट्रिय महिला दिवस", (f"{year}-03-08" for year in self.full_range)
        )

    def test_nepali_new_year(self):
        name = "नेपाली नयाँ वर्ष"
        dt = (
            "2019-04-14",
            "2020-04-13",
            "2021-04-14",
            "2022-04-14",
            "2023-04-14",
            "2024-04-13",
            "2025-04-14",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_labor_day(self):
        self.assertHolidayName(
            "अन्तर्राष्ट्रिय श्रम दिवस", (f"{year}-05-01" for year in self.full_range)
        )

    def test_republic_day(self):
        name = "गणतन्त्र दिवस"
        dt = (
            "2021-05-29",
            "2022-05-29",
            "2023-05-29",
            "2024-05-28",
            "2025-05-28",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2019), range(2021, 2033))
        self.assertNoHolidayName(name, range(2019, 2021), range(2033, self.end_year))
        dt = (
            "2019-05-29",
            "2020-05-28",
        )
        self.assertWorkdayHolidayName(name, dt)
        self.assertNoWorkdayHolidayName(
            name, range(self.start_year, 2019), range(2021, self.end_year)
        )

    def test_constitution_day(self):
        name = "संविधान दिवस"
        dt = (
            "2019-09-20",
            "2020-09-19",
            "2021-09-19",
            "2022-09-19",
            "2023-09-20",
            "2024-09-19",
            "2025-09-19",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(2016, 2033))

    def test_christmas_day(self):
        self.assertHolidayName("क्रिसमसको दिन", (f"{year}-12-25" for year in self.full_range))

    def test_maghe_sankranti(self):
        name = "माघे संक्रान्ति"
        dt = (
            "2019-01-15",
            "2020-01-15",
            "2021-01-14",
            "2022-01-15",
            "2023-01-15",
            "2024-01-15",
            "2025-01-14",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_sonam_lhochhar(self):
        name = "सोनम ल्होछार"
        dt = (
            "2019-02-05",
            "2020-01-25",
            "2021-02-12",
            "2022-02-02",
            "2023-01-22",
            "2024-02-10",
            "2025-01-30",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_gyalpo_lhosar(self):
        name = "ग्याल्पो ल्होसार"
        dt = (
            "2019-03-07",
            "2020-02-24",
            "2021-03-14",
            "2022-03-03",
            "2023-02-21",
            "2024-03-11",
            "2025-02-28",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_maha_shivaratri(self):
        name = "महाशिवरात्रि"
        dt = (
            "2019-03-04",
            "2020-02-21",
            "2021-03-11",
            "2022-03-01",
            "2023-02-18",
            "2024-03-08",
            "2025-02-26",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_holi_hilly(self):
        name = "फागुपूर्णिमा"
        dt = (
            "2019-03-20",
            "2020-03-09",
            "2021-03-28",
            "2022-03-17",
            "2023-03-06",
            "2024-03-24",
            "2025-03-13",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_holi_terai(self):
        name = "फागुपूर्णिमा (तराई)"
        dt = (
            "2019-03-21",
            "2020-03-10",
            "2021-03-29",
            "2022-03-18",
            "2023-03-07",
            "2024-03-25",
            "2025-03-14",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_ram_navami(self):
        name = "राम नवमी"
        dt = (
            "2021-04-21",
            "2022-04-10",
            "2023-03-30",
            "2024-04-17",
            "2025-04-06",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2019), range(2021, 2036))
        self.assertNoHolidayName(name, range(2019, 2021))
        dt = (
            "2019-04-13",
            "2020-04-02",
        )
        self.assertWorkdayHolidayName(name, dt)
        self.assertNoWorkdayHolidayName(
            name, range(self.start_year, 2019), range(2021, self.end_year)
        )

    def test_buddha_jayanti(self):
        name = "बुद्ध जयन्ती"
        dt = (
            "2019-05-18",
            "2020-05-07",
            "2021-05-26",
            "2022-05-16",
            "2023-05-05",
            "2024-05-23",
            "2025-05-12",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_janai_poornima(self):
        name = "जनै पूर्णिमा"
        dt = (
            "2021-08-22",
            "2022-08-12",
            "2023-08-31",
            "2024-08-19",
            "2025-08-09",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2019), range(2021, 2036))
        self.assertNoHolidayName(name, range(2019, 2021))
        dt = (
            "2019-08-15",
            "2020-08-03",
        )
        self.assertWorkdayHolidayName(name, dt)
        self.assertNoWorkdayHolidayName(
            name, range(self.start_year, 2019), range(2021, self.end_year)
        )

    def test_janmashtami(self):
        name = "श्रीकृष्ण जन्माष्टमी"
        dt = (
            "2021-08-30",
            "2022-08-19",
            "2023-09-06",
            "2024-08-26",
            "2025-08-16",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2019), range(2021, 2036))
        self.assertNoHolidayName(name, range(2019, 2021))
        dt = (
            "2019-08-24",
            "2020-08-12",
        )
        self.assertWorkdayHolidayName(name, dt)
        self.assertNoWorkdayHolidayName(
            name, range(self.start_year, 2019), range(2021, self.end_year)
        )

    def test_ghatasthapana(self):
        name = "घटस्थापना"
        dt = (
            "2021-10-07",
            "2022-09-26",
            "2023-10-15",
            "2024-10-03",
            "2025-09-22",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2019), range(2021, 2036))
        self.assertNoHolidayName(name, range(2019, 2021))
        dt = (
            "2019-09-29",
            "2020-10-17",
        )
        self.assertWorkdayHolidayName(name, dt)
        self.assertNoWorkdayHolidayName(
            name, range(self.start_year, 2019), range(2021, self.end_year)
        )

    def test_fulpati(self):
        name = "फुलपाती"
        dt = (
            "2019-10-05",
            "2020-10-23",
            "2021-10-12",
            "2022-10-02",
            "2023-10-21",
            "2024-10-10",
            "2025-09-29",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_maha_ashtami(self):
        name = "महा अष्टमी"
        dt = (
            "2019-10-06",
            "2020-10-24",
            "2021-10-13",
            "2022-10-03",
            "2023-10-22",
            "2024-10-11",
            "2025-09-30",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_maha_navami(self):
        name = "महा नवमी"
        dt = (
            "2019-10-06",
            "2020-10-25",
            "2021-10-14",
            "2022-10-04",
            "2023-10-23",
            "2024-10-11",
            "2025-10-01",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_vijayadashami(self):
        name = "विजया दशमी"
        dt = (
            "2019-10-08",
            "2020-10-26",
            "2021-10-15",
            "2022-10-05",
            "2023-10-24",
            "2024-10-12",
            "2025-10-02",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_ekadashi(self):
        name = "एकादशी (दशैं)"
        dt = (
            "2019-10-09",
            "2020-10-27",
            "2021-10-16",
            "2022-10-06",
            "2023-10-25",
            "2024-10-13",
            "2025-10-03",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_duwadashi(self):
        name = "दुवादशी (दशैं)"
        dt = (
            "2021-10-17",
            "2022-10-07",
            "2023-10-26",
            "2024-10-14",
            "2025-10-04",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2019), range(2021, 2036))
        self.assertNoHolidayName(name, range(2019, 2021))
        dt = (
            "2019-10-10",
            "2020-10-28",
        )
        self.assertWorkdayHolidayName(name, dt)
        self.assertNoWorkdayHolidayName(
            name, range(self.start_year, 2019), range(2021, self.end_year)
        )

    def test_laxmi_pooja(self):
        name = "लक्ष्मीपूजा"
        dt = (
            "2019-10-27",
            "2020-11-14",
            "2021-11-04",
            "2022-10-24",
            "2023-11-12",
            "2024-10-31",
            "2025-10-20",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_gai_tihar(self):
        name = "गाई तिहार"
        dt = (
            "2019-10-27",
            "2020-11-15",
            "2021-11-04",
            "2022-10-25",
            "2023-11-13",
            "2024-11-01",
            "2025-10-21",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_gobardhan_pooja(self):
        name = "गोवर्धन पूजा"
        dt = (
            "2019-10-28",
            "2020-11-16",
            "2021-11-05",
            "2022-10-26",
            "2023-11-14",
            "2024-11-02",
            "2025-10-22",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_mha_pooja(self):
        name = "म्ह पूजा"
        dt = (
            "2019-10-28",
            "2020-11-16",
            "2021-11-05",
            "2022-10-26",
            "2023-11-14",
            "2024-11-02",
            "2025-10-22",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_bhai_tika(self):
        name = "भाइटीका"
        dt = (
            "2019-10-29",
            "2020-11-17",
            "2021-11-06",
            "2022-10-27",
            "2023-11-15",
            "2024-11-03",
            "2025-10-23",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_chhath_parwa(self):
        name = "छठ पर्व"
        dt = (
            "2019-11-02",
            "2020-11-20",
            "2021-11-10",
            "2022-10-30",
            "2023-11-19",
            "2024-11-07",
            "2025-10-27",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2036))

    def test_tamu_lhochhar(self):
        name = "तमु ल्हाेसार"
        dt = (
            "2019-12-31",
            "2020-12-30",
            "2021-12-30",
            "2022-12-30",
            "2023-12-31",
            "2024-12-30",
            "2025-12-30",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, range(self.start_year, 2033))

    def test_eid_al_fitr(self):
        name = "ईद (ईद उल फित्र)"
        dt = (
            "2019-06-05",
            "2020-05-25",
            "2021-05-14",
            "2022-05-03",
            "2023-04-22",
            "2024-04-11",
            "2025-03-31",
            "2026-03-21",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, self.no_estimated_holidays, self.full_range)

    def test_eid_al_adha(self):
        name = "बकर ईद (ईद उल अजहा)"
        dt = (
            "2019-08-12",
            "2020-08-01",
            "2021-07-21",
            "2022-07-10",
            "2023-06-29",
            "2024-06-17",
            "2025-06-07",
            "2026-05-28",
        )
        self.assertHolidayName(name, dt)
        self.assertHolidayName(name, self.no_estimated_holidays, self.full_range)

    def test_weekend(self):
        for dt in (
            "2022-05-14",  # SAT.
            "2022-05-15",  # SUN.
            "2022-05-21",  # SAT.
            "2022-05-22",  # SUN.
            "2022-05-28",  # SAT.
            "2022-05-29",  # SUN.
            "2022-06-04",  # SAT.
            "2022-06-05",  # SUN.
            "2022-06-11",  # SAT.
            "2022-06-12",  # SUN.
            "2022-06-18",  # SAT.
            "2026-04-11",  # SAT.
            "2026-04-12",  # SUN.
        ):
            self.assertTrue(self.holidays.is_weekend(dt))

        for dt in (
            "2022-05-08",  # SUN.
            "2022-06-19",  # SUN.
            "2025-06-01",  # SUN.
            "2026-04-05",  # SUN.
        ):
            self.assertFalse(self.holidays.is_weekend(dt))

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-11", "पृथ्वी जयन्ती"),
            ("2025-01-14", "माघे संक्रान्ति"),
            ("2025-01-29", "शहीद दिवस"),
            ("2025-01-30", "सोनम ल्होछार"),
            ("2025-02-19", "राष्ट्रिय प्रजातन्त्र दिवस"),
            ("2025-02-26", "महाशिवरात्रि"),
            ("2025-02-28", "ग्याल्पो ल्होसार"),
            ("2025-03-08", "अन्तर्राष्ट्रिय महिला दिवस"),
            ("2025-03-13", "फागुपूर्णिमा"),
            ("2025-03-14", "फागुपूर्णिमा (तराई)"),
            ("2025-03-31", "ईद (ईद उल फित्र)"),
            ("2025-04-06", "राम नवमी"),
            ("2025-04-14", "नेपाली नयाँ वर्ष"),
            ("2025-05-01", "अन्तर्राष्ट्रिय श्रम दिवस"),
            ("2025-05-12", "बुद्ध जयन्ती"),
            ("2025-05-28", "गणतन्त्र दिवस"),
            ("2025-06-07", "बकर ईद (ईद उल अजहा)"),
            ("2025-08-09", "जनै पूर्णिमा"),
            ("2025-08-16", "श्रीकृष्ण जन्माष्टमी"),
            ("2025-09-19", "संविधान दिवस"),
            ("2025-09-22", "घटस्थापना"),
            ("2025-09-29", "फुलपाती"),
            ("2025-09-30", "महा अष्टमी"),
            ("2025-10-01", "महा नवमी"),
            ("2025-10-02", "विजया दशमी"),
            ("2025-10-03", "एकादशी (दशैं)"),
            ("2025-10-04", "दुवादशी (दशैं)"),
            ("2025-10-20", "लक्ष्मीपूजा"),
            ("2025-10-21", "गाई तिहार"),
            ("2025-10-22", "गोवर्धन पूजा; म्ह पूजा"),
            ("2025-10-23", "भाइटीका"),
            ("2025-10-24", "तिहार बिदा"),
            ("2025-10-27", "छठ पर्व"),
            ("2025-12-25", "क्रिसमसको दिन"),
            ("2025-12-30", "तमु ल्हाेसार"),
        )

    def test_l10n_bn(self):
        self.assertLocalizedHolidays(
            "bn",
            ("2024-01-11", "পৃথ্বী জয়ন্তী"),
            ("2024-01-15", "মাঘে সংক্রান্তি"),
            ("2024-01-30", "শহীদ দিবস"),
            ("2024-02-10", "সোনম লহোছার"),
            ("2024-02-19", "জাতীয় গণতন্ত্র দিবস"),
            ("2024-03-08", "আন্তর্জাতিক নারী দিবস; মহাশিবরাত্রি"),
            ("2024-03-11", "গ্যাল্পো লহোসার"),
            ("2024-03-24", "ফাগু পূর্ণিমা"),
            ("2024-03-25", "ফাগু পূর্ণিমা (তরাই)"),
            ("2024-04-11", "ঈদ (ঈদুল ফিতর)"),
            ("2024-04-13", "নেপালি নববর্ষ"),
            ("2024-04-17", "রাম নবমী"),
            ("2024-05-01", "আন্তর্জাতিক শ্রমিক দিবস"),
            ("2024-05-23", "বুদ্ধ জয়ন্তী"),
            ("2024-05-28", "প্রজাতন্ত্র দিবস"),
            ("2024-06-17", "বকরি ঈদ (ঈদুল আজহা)"),
            ("2024-08-19", "জনাই পূর্ণিমা"),
            ("2024-08-26", "শ্রীকৃষ্ণ জন্মাষ্টমী"),
            ("2024-09-19", "সংবিধান দিবস"),
            ("2024-10-03", "ঘটস্থাপনা"),
            ("2024-10-10", "ফুলপাতি"),
            ("2024-10-11", "মহানবমী; মহাষ্টমী"),
            ("2024-10-12", "বিজয়া দশমী"),
            ("2024-10-13", "একাদশী (দশৈঁ)"),
            ("2024-10-14", "দ্বাদশী (দশৈঁ)"),
            ("2024-10-31", "লক্ষ্মীপূজা"),
            ("2024-11-01", "গাই তিহার"),
            ("2024-11-02", "গোবর্ধন পূজা; মহ পূজা"),
            ("2024-11-03", "ভাইটিকা"),
            ("2024-11-04", "তিহার ছুটি"),
            ("2024-11-07", "ছট পর্ব"),
            ("2024-12-25", "বড়দিন"),
            ("2024-12-30", "তমু লহোসার"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2024-01-11", "पृथ्वी जयन्ती"),
            ("2024-01-15", "माघे संक्रान्ति"),
            ("2024-01-30", "शहीद दिवस"),
            ("2024-02-10", "सोनम ल्होछार"),
            ("2024-02-19", "राष्ट्रिय प्रजातन्त्र दिवस"),
            ("2024-03-08", "अन्तर्राष्ट्रिय महिला दिवस; महाशिवरात्रि"),
            ("2024-03-11", "ग्याल्पो ल्होसार"),
            ("2024-03-24", "फागुपूर्णिमा"),
            ("2024-03-25", "फागुपूर्णिमा (तराई)"),
            ("2024-04-11", "ईद (ईद उल फित्र)"),
            ("2024-04-13", "नेपाली नयाँ वर्ष"),
            ("2024-04-17", "राम नवमी"),
            ("2024-05-01", "अन्तर्राष्ट्रिय श्रम दिवस"),
            ("2024-05-23", "बुद्ध जयन्ती"),
            ("2024-05-28", "गणतन्त्र दिवस"),
            ("2024-06-17", "बकर ईद (ईद उल अजहा)"),
            ("2024-08-19", "जनै पूर्णिमा"),
            ("2024-08-26", "श्रीकृष्ण जन्माष्टमी"),
            ("2024-09-19", "संविधान दिवस"),
            ("2024-10-03", "घटस्थापना"),
            ("2024-10-10", "फुलपाती"),
            ("2024-10-11", "महा अष्टमी; महा नवमी"),
            ("2024-10-12", "विजया दशमी"),
            ("2024-10-13", "एकादशी (दशैं)"),
            ("2024-10-14", "दुवादशी (दशैं)"),
            ("2024-10-31", "लक्ष्मीपूजा"),
            ("2024-11-01", "गाई तिहार"),
            ("2024-11-02", "गोवर्धन पूजा; म्ह पूजा"),
            ("2024-11-03", "भाइटीका"),
            ("2024-11-04", "तिहार बिदा"),
            ("2024-11-07", "छठ पर्व"),
            ("2024-12-25", "क्रिसमसको दिन"),
            ("2024-12-30", "तमु ल्हाेसार"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2024-01-11", "Prithvi Jayanti"),
            ("2024-01-15", "Maghe Sankranti"),
            ("2024-01-30", "Martyr's Day"),
            ("2024-02-10", "Sonam Lhochhar"),
            ("2024-02-19", "National Democracy Day"),
            ("2024-03-08", "International Women's Day; Maha Shivaratri"),
            ("2024-03-11", "Gyalpo Lhosar"),
            ("2024-03-24", "Fagu Poornima"),
            ("2024-03-25", "Fagu Poornima (Terai)"),
            ("2024-04-11", "Eid al-Fitr"),
            ("2024-04-13", "Nepali New Year"),
            ("2024-04-17", "Ram Navami"),
            ("2024-05-01", "International Labor Day"),
            ("2024-05-23", "Buddha Jayanti"),
            ("2024-05-28", "Republic Day"),
            ("2024-06-17", "Eid al-Adha"),
            ("2024-08-19", "Janai Poornima"),
            ("2024-08-26", "Shree Krishna Janmashtami"),
            ("2024-09-19", "Constitution Day"),
            ("2024-10-03", "Ghatasthapana"),
            ("2024-10-10", "Fulpati"),
            ("2024-10-11", "Maha Ashtami; Maha Navami"),
            ("2024-10-12", "Bijaya Dashami"),
            ("2024-10-13", "Ekadashi (Dashain)"),
            ("2024-10-14", "Duwadashi (Dashain)"),
            ("2024-10-31", "Laxmi Pooja"),
            ("2024-11-01", "Gai Tihar"),
            ("2024-11-02", "Gobardhan Pooja; Mha Pooja"),
            ("2024-11-03", "Bhai Tika"),
            ("2024-11-04", "Tihar Holiday"),
            ("2024-11-07", "Chhath Parva"),
            ("2024-12-25", "Christmas Day"),
            ("2024-12-30", "Tamu Lhochhar"),
        )

    def test_l10n_gu(self):
        self.assertLocalizedHolidays(
            "gu",
            ("2024-01-11", "પૃથ્વી જયંતી"),
            ("2024-01-15", "માઘે સંક્રાંતિ"),
            ("2024-01-30", "શહીદ દિવસ"),
            ("2024-02-10", "સોનમ લ્હોસાર"),
            ("2024-02-19", "રાષ્ટ્રીય લોકશાહી દિવસ"),
            ("2024-03-08", "આંતરરાષ્ટ્રીય મહિલા દિવસ; મહાશિવરાત્રી"),
            ("2024-03-11", "ગ્યાલ્પો લ્હોસાર"),
            ("2024-03-24", "ફાગુ પૂર્ણિમા"),
            ("2024-03-25", "ફાગુ પૂર્ણિમા (તરાઈ)"),
            ("2024-04-11", "ઈદ (ઈદ-ઉલ-ફિત્ર)"),
            ("2024-04-13", "નેપાળી નવું વર્ષ"),
            ("2024-04-17", "રામ નવમી"),
            ("2024-05-01", "આંતરરાષ્ટ્રીય શ્રમ દિવસ"),
            ("2024-05-23", "બુદ્ધ જયંતી"),
            ("2024-05-28", "પ્રજાસત્તાક દિવસ"),
            ("2024-06-17", "બકરી ઈદ (ઈદ-ઉલ-અઝહા)"),
            ("2024-08-19", "જનાઈ પૂર્ણિમા"),
            ("2024-08-26", "શ્રીકૃષ્ણ જન્માષ્ટમી"),
            ("2024-09-19", "બંધારણ દિવસ"),
            ("2024-10-03", "ઘટસ્થાપના"),
            ("2024-10-10", "ફૂલપાતી"),
            ("2024-10-11", "મહા અષ્ટમી; મહા નવમી"),
            ("2024-10-12", "વિજયા દશમી"),
            ("2024-10-13", "એકાદશી (દશૈં)"),
            ("2024-10-14", "દ્વાદશી (દશૈં)"),
            ("2024-10-31", "લક્ષ્મી પૂજા"),
            ("2024-11-01", "ગાઈ તિહાર"),
            ("2024-11-02", "ગોવર્ધન પૂજા; મ્હા પૂજા"),
            ("2024-11-03", "ભાઈ ટીકા"),
            ("2024-11-04", "તિહાર રજા"),
            ("2024-11-07", "છઠ પર્વ"),
            ("2024-12-25", "નાતાલ"),
            ("2024-12-30", "તામુ લ્હોસાર"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2024-01-11", "पृथ्वी जयंती"),
            ("2024-01-15", "माघे संक्रांति"),
            ("2024-01-30", "शहीद दिवस"),
            ("2024-02-10", "सोनम ल्होछार"),
            ("2024-02-19", "राष्ट्रीय प्रजातंत्र दिवस"),
            ("2024-03-08", "अंतर्राष्ट्रीय महिला दिवस; महाशिवरात्रि"),
            ("2024-03-11", "ग्याल्पो ल्होसार"),
            ("2024-03-24", "फागु पूर्णिमा"),
            ("2024-03-25", "फागु पूर्णिमा (तराई)"),
            ("2024-04-11", "ईद (ईद-उल-फितर)"),
            ("2024-04-13", "नेपाली नव वर्ष"),
            ("2024-04-17", "रामनवमी"),
            ("2024-05-01", "अंतर्राष्ट्रीय श्रम दिवस"),
            ("2024-05-23", "बुद्ध जयंती"),
            ("2024-05-28", "गणतंत्र दिवस"),
            ("2024-06-17", "बकरीद (ईद-उल-अज़हा)"),
            ("2024-08-19", "जनै पूर्णिमा"),
            ("2024-08-26", "श्रीकृष्ण जन्माष्टमी"),
            ("2024-09-19", "संविधान दिवस"),
            ("2024-10-03", "घटस्थापना"),
            ("2024-10-10", "फूलपाती"),
            ("2024-10-11", "महानवमी; महाष्टमी"),
            ("2024-10-12", "विजयादशमी"),
            ("2024-10-13", "एकादशी (दशैं)"),
            ("2024-10-14", "द्वादशी (दशैं)"),
            ("2024-10-31", "लक्ष्मी पूजा"),
            ("2024-11-01", "गाई तिहार"),
            ("2024-11-02", "गोवर्धन पूजा; म्ह पूजा"),
            ("2024-11-03", "भाई टीका"),
            ("2024-11-04", "तिहार अवकाश"),
            ("2024-11-07", "छठ पर्व"),
            ("2024-12-25", "क्रिसमस"),
            ("2024-12-30", "तमु ल्होसार"),
        )

    def test_l10n_kn(self):
        self.assertLocalizedHolidays(
            "kn",
            ("2024-01-11", "ಪೃಥ್ವಿ ಜಯಂತಿ"),
            ("2024-01-15", "ಮಾಘ ಸಂಕ್ರಾಂತಿ"),
            ("2024-01-30", "ಹುತಾತ್ಮರ ದಿನ"),
            ("2024-02-10", "ಸೋನಮ್ ಲ್ಹೋಛಾರ್"),
            ("2024-02-19", "ರಾಷ್ಟ್ರೀಯ ಪ್ರಜಾಪ್ರಭುತ್ವ ದಿನ"),
            ("2024-03-08", "ಅಂತರರಾಷ್ಟ್ರೀಯ ಮಹಿಳಾ ದಿನ; ಮಹಾಶಿವರಾತ್ರಿ"),
            ("2024-03-11", "ಗ್ಯಾಲ್ಪೊ ಲ್ಹೋಸಾರ್"),
            ("2024-03-24", "ಫಾಗು ಹುಣ್ಣಿಮೆ"),
            ("2024-03-25", "ಫಾಗು ಹುಣ್ಣಿಮೆ (ತರಾಯಿ)"),
            ("2024-04-11", "ಈದ್ ಅಲ್-ಫಿತರ್"),
            ("2024-04-13", "ನೇಪಾಳಿ ಹೊಸ ವರ್ಷ"),
            ("2024-04-17", "ರಾಮ ನವಮಿ"),
            ("2024-05-01", "ಅಂತರರಾಷ್ಟ್ರೀಯ ಕಾರ್ಮಿಕರ ದಿನ"),
            ("2024-05-23", "ಬುದ್ಧ ಜಯಂತಿ"),
            ("2024-05-28", "ಗಣರಾಜ್ಯ ದಿನ"),
            ("2024-06-17", "ಈದ್ ಅಲ್-ಅಧಾ"),
            ("2024-08-19", "ಜನೈ ಪೂರ್ಣಿಮಾ"),
            ("2024-08-26", "ಶ್ರೀಕೃಷ್ಣ ಜನ್ಮಾಷ್ಟಮಿ"),
            ("2024-09-19", "ಸಂವಿಧಾನ ದಿನ"),
            ("2024-10-03", "ಘಟಸ್ಥಾಪನಾ"),
            ("2024-10-10", "ಫುಲ್ಪಾತಿ"),
            ("2024-10-11", "ಮಹಾ ಅಷ್ಟಮಿ; ಮಹಾ ನವಮಿ"),
            ("2024-10-12", "ವಿಜಯ ದಶಮಿ"),
            ("2024-10-13", "ಏಕಾದಶಿ (ದಸರಾ)"),
            ("2024-10-14", "ದ್ವಾದಶಿ (ದಸರಾ)"),
            ("2024-10-31", "ಲಕ್ಷ್ಮಿ ಪೂಜೆ"),
            ("2024-11-01", "ಗೋ ತಿಹಾರ್"),
            ("2024-11-02", "ಗೋವರ್ಧನ ಪೂಜೆ; ಮ್ಹಾ ಪೂಜೆ"),
            ("2024-11-03", "ಭಾಯಿ ತಿಕಾ"),
            ("2024-11-04", "ತಿಹಾರ್ ರಜೆ"),
            ("2024-11-07", "ಛತ್ ಹಬ್ಬ"),
            ("2024-12-25", "ಕ್ರಿಸ್ಮಸ್ ದಿನ"),
            ("2024-12-30", "ತಾಮು ಲ್ಹೋಸಾರ್"),
        )

    def test_l10n_mr(self):
        self.assertLocalizedHolidays(
            "mr",
            ("2024-01-11", "पृथ्वी जयंती"),
            ("2024-01-15", "माघे संक्रांत"),
            ("2024-01-30", "शहीद दिन"),
            ("2024-02-10", "सोनम लोछार"),
            ("2024-02-19", "राष्ट्रीय लोकशाही दिन"),
            ("2024-03-08", "आंतरराष्ट्रीय महिला दिन; महाशिवरात्री"),
            ("2024-03-11", "ग्याल्पो ल्होसार"),
            ("2024-03-24", "फागु पौर्णिमा"),
            ("2024-03-25", "फागु पौर्णिमा (तराई)"),
            ("2024-04-11", "ईद (ईद-उल-फितर)"),
            ("2024-04-13", "नेपाळी नवीन वर्ष"),
            ("2024-04-17", "रामनवमी"),
            ("2024-05-01", "आंतरराष्ट्रीय कामगार दिन"),
            ("2024-05-23", "बुद्ध जयंती"),
            ("2024-05-28", "प्रजासत्ताक दिन"),
            ("2024-06-17", "बकरीद (ईद-उल-अज़हा)"),
            ("2024-08-19", "जनै पौर्णिमा"),
            ("2024-08-26", "श्रीकृष्ण जन्माष्टमी"),
            ("2024-09-19", "संविधान दिन"),
            ("2024-10-03", "घटस्थापना"),
            ("2024-10-10", "फूलपाती"),
            ("2024-10-11", "महानवमी; महाष्टमी"),
            ("2024-10-12", "विजयादशमी"),
            ("2024-10-13", "एकादशी (दशैं)"),
            ("2024-10-14", "द्वादशी (दशैं)"),
            ("2024-10-31", "लक्ष्मी पूजा"),
            ("2024-11-01", "गाई तिहार"),
            ("2024-11-02", "गोवर्धन पूजा; म्ह पूजा"),
            ("2024-11-03", "भाऊ टीका"),
            ("2024-11-04", "तिहार सुट्टी"),
            ("2024-11-07", "छठ पर्व"),
            ("2024-12-25", "ख्रिसमस"),
            ("2024-12-30", "तामु लोछार"),
        )
