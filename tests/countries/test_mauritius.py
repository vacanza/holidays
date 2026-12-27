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

from holidays.countries.mauritius import Mauritius
from tests.common import CommonCountryTests


class TestMauritius(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Mauritius)

    def test_special_holidays(self):
        self.assertHolidayName("Public Holiday", "2019-07-29", "2019-09-09")

    def test_new_years_day(self):
        name = "New Year's Day"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(name, (f"{year}-01-01" for year in self.full_range))
        obs_dts = (
            "2034-01-02",
            "2040-01-02",
            "2045-01-02",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoHolidayName(name_observed, range(self.start_year, 2027))

    def test_day_after_new_years_day(self):
        name = "Day after New Year's Day"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(name, (f"{year}-01-02" for year in self.full_range))
        obs_dts = (
            "2028-01-03",
            "2039-01-03",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoHolidayName(name_observed, range(self.start_year, 2027))
        self.assertNoNonObservedHoliday(obs_dts)

    def test_abolition_of_slavery_day(self):
        name = "Abolition of Slavery"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(name, (f"{year}-02-01" for year in self.full_range))
        obs_dts = (
            "2032-02-02",
            "2037-02-02",
            "2043-02-02",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoHolidayName(name_observed, range(self.start_year, 2027))
        self.assertNoNonObservedHoliday(obs_dts)

    def test_independence_and_republic_day(self):
        name = "Independence and Republic Day"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(name, (f"{year}-03-12" for year in self.full_range))
        obs_dts = (
            "2028-03-13",
            "2034-03-13",
            "2045-03-13",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoHolidayName(name_observed, range(self.start_year, 2027))
        self.assertNoNonObservedHoliday(obs_dts)

    def test_labor_day(self):
        name = "Labour Day"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(name, (f"{year}-05-01" for year in self.full_range))
        obs_dts = (
            "2033-05-02",
            "2039-05-02",
            "2044-05-02",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoHolidayName(name_observed, range(self.start_year, 2027))
        self.assertNoNonObservedHoliday(obs_dts)

    def test_assumption_day(self):
        name = "Assumption of the Blessed Virgin Mary"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(name, (f"{year}-08-15" for year in range(2016, self.end_year, 2)))
        self.assertNoHolidayName(name, range(self.start_year, 2016), range(2017, self.end_year, 2))
        obs_dts = (
            "2032-08-16",
            "2038-08-16",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoHolidayName(name_observed, range(self.start_year, 2027))
        self.assertNoNonObservedHoliday(obs_dts)

    def test_all_saints_day(self):
        name = "All Saints' Day"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(
            name,
            (
                f"{year}-11-01"
                for year in (*range(self.start_year, 2016), *range(2017, self.end_year, 2))
            ),
        )
        self.assertNoHolidayName(name, range(2016, self.end_year, 2))
        obs_dts = (
            "2037-11-02",
            "2043-11-02",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoHolidayName(name_observed, range(self.start_year, 2026))

    def test_arrival_of_indentured_laborers_day(self):
        name = "Arrival of Indentured Labourers"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(name, (f"{year}-11-02" for year in self.full_range))
        obs_dts = (
            "2031-11-03",
            "2036-11-03",
            "2042-11-03",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoHolidayName(name_observed, range(self.start_year, 2026))
        self.assertNoNonObservedHoliday(obs_dts)

    def test_christmas_day(self):
        name = "Christmas Day"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(name, (f"{year}-12-25" for year in self.full_range))
        obs_dts = (
            "2033-12-26",
            "2039-12-26",
            "2044-12-26",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoHolidayName(name_observed, range(self.start_year, 2026))
        self.assertNoNonObservedHoliday(obs_dts)

    def test_chinese_spring_festival(self):
        name = "Chinese Spring Festival"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(
            name,
            "2021-02-12",
            "2022-02-01",
            "2023-01-22",
            "2024-02-10",
            "2025-01-29",
        )
        self.assertHolidayName(name, self.full_range)
        obs_dts = (
            "2030-02-04",
            "2034-02-20",
            "2037-02-16",
            "2040-02-13",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoHolidayName(name_observed, range(self.start_year, 2027))
        self.assertNoNonObservedHoliday(obs_dts)

    def test_eid_al_fitr(self):
        name = "Eid-ul-Fitr"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(
            name,
            "2021-05-14",
            "2022-05-03",
            "2023-04-22",
            "2024-04-11",
            "2025-04-01",
            "2026-03-21",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)
        obs_dts = (
            "2028-02-28",
            "2035-12-03",
        )
        self.assertIslamicNoEstimatedHolidayName(name_observed, obs_dts)
        self.assertNoIslamicNoEstimatedHolidayName(name_observed, range(self.start_year, 2027))
        self.assertNoNonObservedHoliday(obs_dts)

    def test_thaipusam(self):
        name = "Thaipoosam Cavadee"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(
            name,
            "2021-01-28",
            "2022-01-18",
            "2023-02-04",
            "2024-01-25",
            "2025-02-11",
            "2026-02-01",
        )
        self.assertHolidayName(name, self.full_range)
        obs_dts = (
            "2043-01-26",
            "2046-01-22",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoHolidayName(name_observed, range(self.start_year, 2027))
        self.assertNoNonObservedHoliday(obs_dts)

    def test_maha_shivaratri(self):
        name = "Maha Shivaratree"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(
            name,
            "2021-03-11",
            "2022-03-01",
            "2023-02-18",
            "2024-03-08",
            "2025-02-26",
        )
        self.assertHolidayName(name, range(2001, 2036))
        obs_dts = (
            "2029-02-12",
            "2033-02-28",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoHolidayName(name_observed, range(self.start_year, 2027))
        self.assertNoNonObservedHoliday(obs_dts)

    def test_ougadi(self):
        name = "Ougadi"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(
            name,
            "2021-04-13",
            "2022-04-02",
            "2023-03-22",
            "2024-04-09",
            "2025-03-30",
        )
        self.assertHolidayName(name, range(2001, 2036))
        obs_dts = ("2032-04-12",)
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoHolidayName(name_observed, range(self.start_year, 2027))
        self.assertNoNonObservedHoliday(obs_dts)

    def test_ganesh_chaturthi(self):
        name = "Ganesh Chaturthi"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(
            name,
            "2021-09-11",
            "2022-09-01",
            "2023-09-20",
            "2024-09-08",
            "2025-08-28",
            "2026-09-15",
            "2027-09-05",
        )
        self.assertHolidayName(name, range(2001, 2036))
        obs_dts = (
            "2027-09-06",
            "2030-09-02",
            "2033-08-29",
        )
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoHolidayName(name_observed, range(self.start_year, 2026))
        self.assertNoNonObservedHoliday(obs_dts)

    def test_diwali(self):
        name = "Divali"
        name_observed = f"{name} (observed)"
        self.assertHolidayName(
            name,
            "2021-11-04",
            "2022-10-24",
            "2023-11-12",
            "2024-10-31",
            "2025-10-20",
        )
        self.assertHolidayName(name, range(2001, 2036))
        obs_dts = ("2026-11-09",)
        self.assertHolidayName(name_observed, obs_dts)
        self.assertNoHolidayName(name_observed, range(self.start_year, 2026))
        self.assertNoNonObservedHoliday(obs_dts)

    def test_2024(self):
        self.assertHolidaysInYear(
            2024,
            ("2024-01-01", "New Year's Day"),
            ("2024-01-02", "Day after New Year's Day"),
            ("2024-01-25", "Thaipoosam Cavadee"),
            ("2024-02-01", "Abolition of Slavery"),
            ("2024-02-10", "Chinese Spring Festival"),
            ("2024-03-08", "Maha Shivaratree"),
            ("2024-03-12", "Independence and Republic Day"),
            ("2024-04-09", "Ougadi"),
            ("2024-04-11", "Eid-ul-Fitr"),
            ("2024-05-01", "Labour Day"),
            ("2024-08-15", "Assumption of the Blessed Virgin Mary"),
            ("2024-09-08", "Ganesh Chaturthi"),
            ("2024-10-31", "Divali"),
            ("2024-11-02", "Arrival of Indentured Labourers"),
            ("2024-12-25", "Christmas Day"),
        )

    def test_l10n_bn(self):
        self.assertLocalizedHolidays(
            "bn",
            ("2025-01-01", "নববর্ষের দিন"),
            ("2025-01-02", "নববর্ষের পরের দিন"),
            ("2025-01-29", "চীনা বসন্ত উৎসব"),
            ("2025-02-01", "দাসপ্রথা বিলোপ"),
            ("2025-02-11", "থাইপুসাম কাভাদি"),
            ("2025-02-26", "মহাশিবরাত্রি"),
            ("2025-03-12", "স্বাধীনতা ও প্রজাতন্ত্র দিবস"),
            ("2025-03-30", "উগাদি"),
            ("2025-04-01", "ঈদুল ফিতর"),
            ("2025-05-01", "শ্রমিক দিবস"),
            ("2025-08-28", "গণেশ চতুর্থী"),
            ("2025-10-20", "দীপাবলি"),
            ("2025-11-01", "অল সেন্টস ডে"),
            ("2025-11-02", "চুক্তিবদ্ধ শ্রমিকদের আগমন"),
            ("2025-12-25", "বড়দিন"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "New Year's Day"),
            ("2025-01-02", "Day after New Year's Day"),
            ("2025-01-29", "Chinese Spring Festival"),
            ("2025-02-01", "Abolition of Slavery"),
            ("2025-02-11", "Thaipoosam Cavadee"),
            ("2025-02-26", "Maha Shivaratree"),
            ("2025-03-12", "Independence and Republic Day"),
            ("2025-03-30", "Ougadi"),
            ("2025-04-01", "Eid-ul-Fitr"),
            ("2025-05-01", "Labour Day"),
            ("2025-08-28", "Ganesh Chaturthi"),
            ("2025-10-20", "Divali"),
            ("2025-11-01", "All Saints' Day"),
            ("2025-11-02", "Arrival of Indentured Labourers"),
            ("2025-12-25", "Christmas Day"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "New Year's Day"),
            ("2025-01-02", "Day after New Year's Day"),
            ("2025-01-29", "Chinese Spring Festival"),
            ("2025-02-01", "Abolition of Slavery"),
            ("2025-02-11", "Thaipusam"),
            ("2025-02-26", "Maha Shivaratri"),
            ("2025-03-12", "Independence and Republic Day"),
            ("2025-03-30", "Ugadi"),
            ("2025-04-01", "Eid al-Fitr"),
            ("2025-05-01", "Labor Day"),
            ("2025-08-28", "Ganesh Chaturthi"),
            ("2025-10-20", "Diwali"),
            ("2025-11-01", "All Saints' Day"),
            ("2025-11-02", "Arrival of Indentured Laborers"),
            ("2025-12-25", "Christmas Day"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2025-01-01", "नए साल का दिन"),
            ("2025-01-02", "नए साल के बाद का दिन"),
            ("2025-01-29", "चीनी वसंत उत्सव"),
            ("2025-02-01", "दास प्रथा उन्मूलन दिवस"),
            ("2025-02-11", "थाईपूसम कावड़ी"),
            ("2025-02-26", "महाशिवरात्रि"),
            ("2025-03-12", "स्वतंत्रता और गणतंत्र दिवस"),
            ("2025-03-30", "उगादि"),
            ("2025-04-01", "ईद-उल-फितर"),
            ("2025-05-01", "मजदूर दिवस"),
            ("2025-08-28", "गणेश चतुर्थी"),
            ("2025-10-20", "दिवाली"),
            ("2025-11-01", "सर्व संत दिवस"),
            ("2025-11-02", "गिरमिटिया मजदूरों का आगमन"),
            ("2025-12-25", "क्रिसमस डे"),
        )

    def test_l10n_kn(self):
        self.assertLocalizedHolidays(
            "kn",
            ("2025-01-01", "ಹೊಸ ವರ್ಷದ ದಿನ"),
            ("2025-01-02", "ಹೊಸ ವರ್ಷದ ನಂತರದ ದಿನ"),
            ("2025-01-29", "ಚೀನೀ ವಸಂತ ಹಬ್ಬ"),
            ("2025-02-01", "ಗುಲಾಮಗಿರಿಯ ನಿರ್ಮೂಲನಾ ದಿನ"),
            ("2025-02-11", "ತೈಪೂಸಂ ಕಾವಡಿ"),
            ("2025-02-26", "ಮಹಾ ಶಿವರಾತ್ರಿ"),
            ("2025-03-12", "ಸ್ವಾತಂತ್ರ್ಯ ಮತ್ತು ಗಣರಾಜ್ಯೋತ್ಸವ ದಿನ"),
            ("2025-03-30", "ಯುಗಾದಿ"),
            ("2025-04-01", "ಈದ್ ಅಲ್-ಫಿತರ್"),
            ("2025-05-01", "ಕಾರ್ಮಿಕರ ದಿನ"),
            ("2025-08-28", "ಗಣೇಶ ಚತುರ್ಥಿ"),
            ("2025-10-20", "ದೀಪಾವಳಿ"),
            ("2025-11-01", "ಸಕಲ ಸಂತರ ದಿನ"),
            ("2025-11-02", "ಒಪ್ಪಂದದಡಿ ಕರೆತರಲಾದ ಕಾರ್ಮಿಕರ ಆಗಮನ ದಿನ"),
            ("2025-12-25", "ಕ್ರಿಸ್ಮಸ್ ದಿನ"),
        )

    def test_l10n_ta(self):
        self.assertLocalizedHolidays(
            "ta",
            ("2025-01-01", "புத்தாண்டு தினம்"),
            ("2025-01-02", "புத்தாண்டுக்கு அடுத்த நாள்"),
            ("2025-01-29", "சீன வசந்த விழா"),
            ("2025-02-01", "அடிமைத்தன ஒழிப்பு தினம்"),
            ("2025-02-11", "தைப்பூசம் காவடி"),
            ("2025-02-26", "மகா சிவராத்திரி"),
            ("2025-03-12", "சுதந்திர மற்றும் குடியரசு தினம்"),
            ("2025-03-30", "உகாதி"),
            ("2025-04-01", "ஈத் உல்-பித்ர்"),
            ("2025-05-01", "தொழிலாளர் தினம்"),
            ("2025-08-28", "விநாயகர் சதுர்த்தி"),
            ("2025-10-20", "தீபாவளி"),
            ("2025-11-01", "அனைத்து புனிதர்கள் தினம்"),
            ("2025-11-02", "ஒப்பந்தத் தொழிலாளர்கள் வருகை தினம்"),
            ("2025-12-25", "கிறிஸ்துமஸ் தினம்"),
        )
