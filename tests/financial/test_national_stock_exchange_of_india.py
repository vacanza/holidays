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

from holidays.financial.national_stock_exchange_of_india import NationalStockExchangeOfIndia
from tests.common import CommonFinancialTests


class TestNationalStockExchangeOfIndia(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(NationalStockExchangeOfIndia)

    def test_special_holidays(self):
        self.assertHoliday(
            "2010-01-01",
            "2014-04-24",
            "2014-10-15",
            "2019-04-29",
            "2019-10-21",
            "2024-01-22",
            "2024-05-20",
            "2024-11-20",
            "2026-01-15",
        )
        self.assertNoHolidayName(
            "New Year", range(self.start_year, 2010), range(2011, self.end_year)
        )

        self.assertHolidayName(
            "Parliamentary General Election", "2014-04-24", "2019-04-29", "2024-05-20"
        )
        self.assertHolidayName(
            "Maharashtra Assembly Election", "2014-10-15", "2019-10-21", "2024-11-20"
        )
        self.assertHolidayName("Ram Mandir Pran Pratishtha", "2024-01-22")

    def test_republic_day(self):
        self.assertNonObservedHolidayName(
            "Republic Day", (f"{year}-01-26" for year in self.full_range)
        )
        self.assertNoHoliday(
            "2013-01-26",
            "2014-01-26",
            "2019-01-26",
            "2020-01-26",
            "2025-01-26",
        )

    def test_good_friday(self):
        name = "Good Friday"
        self.assertHolidayName(
            name,
            "2020-04-10",
            "2021-04-02",
            "2022-04-15",
            "2023-04-07",
            "2024-03-29",
            "2025-04-18",
        )
        self.assertHolidayName(name, self.full_range)

    def test_dr_baba_saheb_ambedkar_jayanti(self):
        self.assertNonObservedHolidayName(
            "Dr. Baba Saheb Ambedkar Jayanti", (f"{year}-04-14" for year in self.full_range)
        )
        self.assertNoHoliday(
            "2012-04-14",
            "2013-04-14",
            "2018-04-14",
            "2019-04-14",
            "2024-04-14",
        )

    def test_maharashtra_day(self):
        name_2001 = "Maharashtra Day"
        name_2010 = "May Day"
        self.assertNonObservedHolidayName(
            name_2001,
            (
                f"{year}-05-01"
                for year in (*range(self.start_year, 2010), *range(2015, self.end_year))
            ),
        )
        self.assertNonObservedHolidayName(
            name_2010, (f"{year}-05-01" for year in range(2010, 2015))
        )
        self.assertNoNonObservedHolidayName(name_2001, range(2010, 2015))
        self.assertNoNonObservedHolidayName(
            name_2010, range(self.start_year, 2010), range(2015, self.end_year)
        )
        self.assertNoHoliday(
            "2004-05-01",
            "2010-05-01",
            "2011-05-01",
            "2016-05-01",
            "2021-05-01",
            "2022-05-01",
        )

    def test_independence_day(self):
        self.assertNonObservedHolidayName(
            "Independence Day", (f"{year}-08-15" for year in self.full_range)
        )
        self.assertNoHoliday(
            "2015-08-15",
            "2020-08-15",
            "2021-08-15",
        )

    def test_mahatma_gandhi_jayanti(self):
        self.assertNonObservedHolidayName(
            "Mahatma Gandhi Jayanti", (f"{year}-10-02" for year in self.full_range)
        )
        self.assertNoHoliday(
            "2010-10-02",
            "2011-10-02",
            "2016-10-02",
            "2021-10-02",
            "2022-10-02",
        )

    def test_christmas_day(self):
        self.assertNonObservedHolidayName(
            "Christmas Day", (f"{year}-12-25" for year in self.full_range)
        )
        self.assertNoHoliday(
            "2010-12-25",
            "2011-12-25",
            "2016-12-25",
            "2021-12-25",
            "2022-12-25",
        )

    def test_maha_shivaratri(self):
        name = "Maha Shivaratri"
        self.assertNonObservedHolidayName(
            name,
            "2020-02-21",
            "2021-03-11",
            "2022-03-01",
            "2023-02-18",
            "2024-03-08",
            "2025-02-26",
        )
        self.assertNonObservedHolidayName(name, range(2007, 2036))
        self.assertNoNonObservedHolidayName(name, range(self.start_year, 2007))
        self.assertNoHoliday(
            "2013-03-10",
            "2023-02-18",
        )

    def test_holi(self):
        name = "Holi"
        self.assertNonObservedHolidayName(
            name,
            "2020-03-10",
            "2021-03-29",
            "2022-03-18",
            "2023-03-07",
            "2024-03-25",
            "2025-03-14",
            "2026-03-03",
        )
        self.assertNonObservedHolidayName(name, range(self.start_year, 2036))
        self.assertNoHoliday(
            "2008-03-22",
            "2011-03-20",
        )

    def test_ram_navami(self):
        name = "Ram Navami"
        self.assertNonObservedHolidayName(
            name,
            "2020-04-02",
            "2021-04-21",
            "2022-04-10",
            "2023-03-30",
            "2024-04-17",
            "2025-04-06",
        )
        self.assertNonObservedHolidayName(name, range(2006, 2036))
        self.assertNoNonObservedHolidayName(name, range(self.start_year, 2006))
        self.assertNoHoliday(
            "2012-04-01",
            "2015-03-28",
            "2018-03-25",
            "2019-04-13",
            "2022-04-10",
            "2025-04-06",
        )

    def test_mahavir_jayanti(self):
        name = "Mahavir Jayanti"
        self.assertNonObservedHolidayName(
            name,
            "2020-04-06",
            "2021-04-25",
            "2022-04-14",
            "2023-04-04",
            "2024-04-21",
            "2025-04-10",
            "2026-03-31",
            "2027-04-19",
        )
        self.assertNonObservedHolidayName(name, range(2006, 2036))
        self.assertNoNonObservedHolidayName(name, range(self.start_year, 2006))
        self.assertNoHoliday(
            "2010-03-28",
            "2011-04-16",
            "2014-04-13",
            "2017-04-09",
            "2021-04-25",
            "2024-04-21",
        )

    def test_ganesh_chaturthi(self):
        name = "Ganesh Chaturthi"
        self.assertNonObservedHolidayName(
            name,
            "2020-08-22",
            "2021-09-10",
            "2022-08-31",
            "2023-09-19",
            "2024-09-07",
            "2025-08-27",
        )
        self.assertNonObservedHolidayName(name, range(self.start_year, 2036))
        self.assertNoHoliday(
            "2010-09-11",
            "2020-08-22",
            "2024-09-07",
        )

    def test_dussehra(self):
        name = "Dussehra"
        self.assertNonObservedHolidayName(
            name,
            "2020-10-25",
            "2021-10-15",
            "2022-10-05",
            "2023-10-24",
            "2024-10-12",
            "2025-10-02",
        )
        self.assertNonObservedHolidayName(name, range(self.start_year, 2036))
        self.assertNoHoliday(
            "2010-10-17",
            "2013-10-13",
            "2017-09-30",
            "2020-10-25",
            "2024-10-12",
        )

    def test_diwali_laxmi_pujan(self):
        name = "Diwali Laxmi Pujan"
        self.assertNonObservedHolidayName(
            name,
            "2020-11-14",
            "2021-11-04",
            "2022-10-24",
            "2023-11-12",
            "2024-11-01",
            "2025-10-21",
        )
        self.assertNonObservedHolidayName(name, range(self.start_year, 2036))
        self.assertNoHoliday(
            "2013-11-03",
            "2016-10-30",
            "2019-10-27",
            "2020-11-14",
            "2023-11-12",
        )

    def test_diwali_balipratipada(self):
        name = "Diwali Balipratipada"
        self.assertNonObservedHolidayName(
            name,
            "2020-11-16",
            "2021-11-05",
            "2022-10-26",
            "2023-11-14",
            "2024-11-02",
            "2025-10-22",
        )
        self.assertNonObservedHolidayName(name, range(self.start_year, 2003), range(2011, 2035))
        self.assertNoNonObservedHolidayName(name, range(2003, 2011))
        self.assertNoHoliday(
            "2024-11-02",
        )

    def test_guru_nanak_jayanti(self):
        name = "Guru Nanak Jayanti"
        self.assertNonObservedHolidayName(
            name,
            "2020-11-30",
            "2021-11-19",
            "2022-11-08",
            "2023-11-27",
            "2024-11-15",
            "2025-11-05",
        )
        self.assertNonObservedHolidayName(name, range(self.start_year, 2036))
        self.assertNoHoliday(
            "2010-11-21",
            "2013-11-17",
            "2017-11-04",
        )

    def test_bhai_dooj(self):
        name = "Bhau Bhij"
        self.assertNonObservedHolidayName(
            name,
            "2003-10-26",
            "2004-11-14",
            "2005-11-03",
            "2006-10-24",
            "2007-11-11",
            "2008-10-30",
            "2009-10-19",
            "2010-11-07",
        )
        self.assertNoNonObservedHolidayName(
            name, range(self.start_year, 2003), range(2011, self.end_year)
        )
        self.assertNoHoliday(
            "2003-10-26",
            "2004-11-14",
            "2007-11-11",
            "2010-11-07",
        )

    def test_buddha_purnima(self):
        name = "Buddha Purnima"
        self.assertNonObservedHolidayName(
            name,
            "2006-05-13",
            "2007-05-02",
            "2008-05-19",
            "2009-05-09",
        )
        self.assertNoNonObservedHolidayName(
            name, range(self.start_year, 2006), range(2010, self.end_year)
        )
        self.assertNoHoliday(
            "2006-05-13",
            "2009-05-09",
        )

    def test_ashura(self):
        name = "Muharram"
        self.assertNonObservedHolidayName(
            name,
            "2003-03-14",
            "2013-11-15",
            "2015-10-24",
            "2020-08-30",
            "2021-08-19",
            "2022-08-09",
            "2023-07-29",
            "2024-07-17",
            "2025-07-06",
            "2026-06-26",
            "2027-06-16",
        )
        self.assertIslamicNoEstimatedNonObservedHolidayName(name, self.full_range)
        self.assertNoHoliday(
            "2012-11-25",
            "2015-10-24",
            "2017-10-01",
            "2020-08-30",
            "2023-07-29",
            "2025-07-06",
        )

    def test_prophets_birthday(self):
        name = "Id-E-Milad-Un-Nabi"
        self.assertNonObservedHolidayName(
            name,
            "2006-04-11",
            "2007-04-01",
            "2008-03-20",
            "2009-03-10",
        )
        self.assertNoIslamicNoEstimatedNonObservedHolidayName(
            name, range(self.start_year, 2006), range(2010, self.end_year)
        )
        self.assertNoHoliday(
            "2007-04-01",
        )

    def test_eid_al_fitr(self):
        name = "Id-Ul-Fitr (Ramadan Eid)"
        self.assertNonObservedHolidayName(
            name,
            "2005-11-04",
            "2020-05-25",
            "2021-05-13",
            "2022-05-03",
            "2023-04-22",
            "2024-04-11",
            "2025-03-31",
            "2026-03-21",
            "2027-03-10",
        )
        self.assertIslamicNoEstimatedNonObservedHolidayName(name, self.full_range)
        self.assertNoHoliday(
            "2015-07-18",
            "2018-06-16",
            "2023-04-22",
            "2026-03-21",
        )

    def test_eid_al_adha(self):
        name = "Bakri Id"
        self.assertNonObservedHolidayName(
            name,
            "2009-11-28",
            "2020-08-01",
            "2021-07-21",
            "2022-07-10",
            "2023-06-29",
            "2024-06-17",
            "2025-06-07",
            "2026-05-28",
            "2027-05-17",
        )
        self.assertIslamicNoEstimatedNonObservedHolidayName(name, self.full_range)
        self.assertNoHoliday(
            "2009-11-28",
            "2012-10-27",
            "2017-09-02",
            "2020-08-01",
            "2022-07-10",
            "2025-06-07",
        )

    def test_2024(self):
        self.assertHolidays(
            NationalStockExchangeOfIndia(years=2024),
            ("2024-01-22", "Ram Mandir Pran Pratishtha"),
            ("2024-01-26", "Republic Day"),
            ("2024-03-08", "Maha Shivaratri"),
            ("2024-03-25", "Holi"),
            ("2024-03-29", "Good Friday"),
            ("2024-04-11", "Id-Ul-Fitr (Ramadan Eid)"),
            ("2024-04-17", "Ram Navami"),
            ("2024-05-01", "Maharashtra Day"),
            ("2024-05-20", "Parliamentary General Election"),
            ("2024-06-17", "Bakri Id"),
            ("2024-07-17", "Muharram"),
            ("2024-08-15", "Independence Day"),
            ("2024-10-02", "Mahatma Gandhi Jayanti"),
            ("2024-11-01", "Diwali Laxmi Pujan"),
            ("2024-11-15", "Guru Nanak Jayanti"),
            ("2024-11-20", "Maharashtra Assembly Election"),
            ("2024-12-25", "Christmas Day"),
        )

    def test_2025(self):
        self.assertHolidays(
            NationalStockExchangeOfIndia(years=2025),
            ("2025-02-26", "Maha Shivaratri"),
            ("2025-03-14", "Holi"),
            ("2025-03-31", "Id-Ul-Fitr (Ramadan Eid)"),
            ("2025-04-10", "Mahavir Jayanti"),
            ("2025-04-14", "Dr. Baba Saheb Ambedkar Jayanti"),
            ("2025-04-18", "Good Friday"),
            ("2025-05-01", "Maharashtra Day"),
            ("2025-08-15", "Independence Day"),
            ("2025-08-27", "Ganesh Chaturthi"),
            ("2025-10-02", "Dussehra; Mahatma Gandhi Jayanti"),
            ("2025-10-21", "Diwali Laxmi Pujan"),
            ("2025-10-22", "Diwali Balipratipada"),
            ("2025-11-05", "Guru Nanak Jayanti"),
            ("2025-12-25", "Christmas Day"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2023-01-26", "Republic Day"),
            ("2023-03-07", "Holi"),
            ("2023-03-30", "Ram Navami"),
            ("2023-04-04", "Mahavir Jayanti"),
            ("2023-04-07", "Good Friday"),
            ("2023-04-14", "Dr. Baba Saheb Ambedkar Jayanti"),
            ("2023-05-01", "Maharashtra Day"),
            ("2023-06-29", "Bakri Id"),
            ("2023-08-15", "Independence Day"),
            ("2023-09-19", "Ganesh Chaturthi"),
            ("2023-10-02", "Mahatma Gandhi Jayanti"),
            ("2023-10-24", "Dussehra"),
            ("2023-11-14", "Diwali Balipratipada"),
            ("2023-11-27", "Guru Nanak Jayanti"),
            ("2023-12-25", "Christmas Day"),
        )

    def test_l10n_bn(self):
        self.assertLocalizedHolidays(
            "bn",
            ("2023-01-26", "প্রজাতন্ত্র দিবস"),
            ("2023-03-07", "হোলি"),
            ("2023-03-30", "রাম নবমী"),
            ("2023-04-04", "মহাবীর জয়ন্তী"),
            ("2023-04-07", "গুড ফ্রাইডে"),
            ("2023-04-14", "ড. বাবাসাহেব আম্বেদকর জয়ন্তী"),
            ("2023-05-01", "মহারাষ্ট্র দিবস"),
            ("2023-06-29", "বকরিদ"),
            ("2023-08-15", "স্বাধীনতা দিবস"),
            ("2023-09-19", "গণেশ চতুর্থী"),
            ("2023-10-02", "মহাত্মা গান্ধী জয়ন্তী"),
            ("2023-10-24", "বিজয়া দশমী"),
            ("2023-11-14", "দীপাবলি বলি প্রতিপদা"),
            ("2023-11-27", "গুরু নানক জয়ন্তী"),
            ("2023-12-25", "বড়দিন"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2023-01-26", "Republic Day"),
            ("2023-03-07", "Holi"),
            ("2023-03-30", "Ram Navami"),
            ("2023-04-04", "Mahavir Jayanti"),
            ("2023-04-07", "Good Friday"),
            ("2023-04-14", "Dr. B. R. Ambedkar Jayanti"),
            ("2023-05-01", "Maharashtra Day"),
            ("2023-06-29", "Eid al-Adha"),
            ("2023-08-15", "Independence Day"),
            ("2023-09-19", "Ganesh Chaturthi"),
            ("2023-10-02", "Gandhi Jayanti"),
            ("2023-10-24", "Dussehra"),
            ("2023-11-14", "Diwali Balipratipada"),
            ("2023-11-27", "Guru Nanak Jayanti"),
            ("2023-12-25", "Christmas Day"),
        )

    def test_l10n_gu(self):
        self.assertLocalizedHolidays(
            "gu",
            ("2023-01-26", "પ્રજાસત્તાક દિવસ"),
            ("2023-03-07", "હોળી"),
            ("2023-03-30", "રામ નવમી"),
            ("2023-04-04", "મહાવીર જયંતિ"),
            ("2023-04-07", "ગુડ ફ્રાઇડે"),
            ("2023-04-14", "ડૉ. બાબાસાહેબ આંબેડકર જયંતિ"),
            ("2023-05-01", "મહારાષ્ટ્ર દિવસ"),
            ("2023-06-29", "બકરી ઈદ"),
            ("2023-08-15", "સ્વતંત્રતા દિવસ"),
            ("2023-09-19", "ગણેશ ચતુર્થી"),
            ("2023-10-02", "મહાત્મા ગાંધી જયંતિ"),
            ("2023-10-24", "દશેરા"),
            ("2023-11-14", "દિવાળી બલિપ્રતિપદા"),
            ("2023-11-27", "ગુરુ નાનક જયંતિ"),
            ("2023-12-25", "નાતાલનો દિવસ"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2023-01-26", "गणतंत्र दिवस"),
            ("2023-03-07", "होली"),
            ("2023-03-30", "राम नवमी"),
            ("2023-04-04", "महावीर जयंती"),
            ("2023-04-07", "गुड फ्राइडे"),
            ("2023-04-14", "डॉ. बाबा साहेब अम्बेडकर जयंती"),
            ("2023-05-01", "महाराष्ट्र दिवस"),
            ("2023-06-29", "बकरीद"),
            ("2023-08-15", "स्वतंत्रता दिवस"),
            ("2023-09-19", "गणेश चतुर्थी"),
            ("2023-10-02", "महात्मा गांधी जयंती"),
            ("2023-10-24", "दशहरा"),
            ("2023-11-14", "दिवाली बलिप्रतिपदा"),
            ("2023-11-27", "गुरु नानक जयंती"),
            ("2023-12-25", "क्रिसमस डे"),
        )

    def test_l10n_kn(self):
        self.assertLocalizedHolidays(
            "kn",
            ("2023-01-26", "ಗಣರಾಜ್ಯೋತ್ಸವ"),
            ("2023-03-07", "ಹೋಳಿ ಹಬ್ಬ"),
            ("2023-03-30", "ಶ್ರೀ ರಾಮನವಮಿ"),
            ("2023-04-04", "ಮಹಾವೀರ ಜಯಂತಿ"),
            ("2023-04-07", "ಗುಡ್ ಫ್ರೈಡೆ"),
            ("2023-04-14", "ಡಾ. ಬಾಬಾಸಾಹೇಬ್ ಅಂಬೇಡ್ಕರ್ ಜಯಂತಿ"),
            ("2023-05-01", "ಮಹಾರಾಷ್ಟ್ರ ದಿನೋತ್ಸವ"),
            ("2023-06-29", "ಬಕ್ರೀದ್"),
            ("2023-08-15", "ಸ್ವಾತಂತ್ರ್ಯ ದಿನಾಚರಣೆ"),
            ("2023-09-19", "ಗಣೇಶ ಚತುರ್ಥಿ"),
            ("2023-10-02", "ಮಹಾತ್ಮ ಗಾಂಧಿ ಜಯಂತಿ"),
            ("2023-10-24", "ವಿಜಯದಶಮಿ"),
            ("2023-11-14", "ದೀಪಾವಳಿ ಬಲಿ ಪಾಡ್ಯಮಿ"),
            ("2023-11-27", "ಗುರುನಾನಕ್ ಜಯಂತಿ"),
            ("2023-12-25", "ಕ್ರಿಸ್ಮಸ್ ದಿನ"),
        )

    def test_l10n_ml(self):
        self.assertLocalizedHolidays(
            "ml",
            ("2023-01-26", "റിപ്പബ്ലിക് ദിനം"),
            ("2023-03-07", "ഹോളി"),
            ("2023-03-30", "രാമ നവമി"),
            ("2023-04-04", "മഹാവീർ ജയന്തി"),
            ("2023-04-07", "ദുഃഖവെള്ളി"),
            ("2023-04-14", "ഡോ. ബാബാസാഹെബ് അംബേദ്കർ ജയന്തി"),
            ("2023-05-01", "മഹാരാഷ്ട്ര ദിനം"),
            ("2023-06-29", "ബക്രീദ്"),
            ("2023-08-15", "സ്വാതന്ത്ര്യദിനം"),
            ("2023-09-19", "ഗണേശ ചതുർത്ഥി"),
            ("2023-10-02", "മഹാത്മാ ഗാന്ധി ജയന്തി"),
            ("2023-10-24", "വിജയദശമി"),
            ("2023-11-14", "ദീപാവലി ബലിപ്രതിപദ"),
            ("2023-11-27", "ഗുരു നാനക് ജയന്തി"),
            ("2023-12-25", "ക്രിസ്മസ് ദിനം"),
        )

    def test_l10n_mr(self):
        self.assertLocalizedHolidays(
            "mr",
            ("2023-01-26", "प्रजासत्ताक दिन"),
            ("2023-03-07", "होळी"),
            ("2023-03-30", "रामनवमी"),
            ("2023-04-04", "महावीर जन्म कल्याणक"),
            ("2023-04-07", "गुड फ्रायडे"),
            ("2023-04-14", "डॉ. बाबासाहेब आंबेडकर जयंती"),
            ("2023-05-01", "महाराष्ट्र दिन"),
            ("2023-06-29", "बकरी ईद"),
            ("2023-08-15", "स्वातंत्र्य दिन"),
            ("2023-09-19", "गणेश चतुर्थी"),
            ("2023-10-02", "महात्मा गांधी जयंती"),
            ("2023-10-24", "दसरा"),
            ("2023-11-14", "दिवाळी बलिप्रतिपदा"),
            ("2023-11-27", "गुरुनानक जयंती"),
            ("2023-12-25", "नाताळ"),
        )

    def test_l10n_or(self):
        self.assertLocalizedHolidays(
            "or",
            ("2023-01-26", "ଗଣତନ୍ତ୍ର ଦିବସ"),
            ("2023-03-07", "ହୋଲି"),
            ("2023-03-30", "ରାମ ନବମୀ"),
            ("2023-04-04", "ମହାବୀର ଜୟନ୍ତୀ"),
            ("2023-04-07", "ଗୁଡ୍ ଫ୍ରାଇଡେ"),
            ("2023-04-14", "ଡକ୍ଟର ବି. ଆର. ଆମ୍ବେଦକରଙ୍କ ଜୟନ୍ତୀ"),
            ("2023-05-01", "ମହାରାଷ୍ଟ୍ର ଦିବସ"),
            ("2023-06-29", "ଈଦ୍-ଉଲ୍-ଜୁହା (ବକ୍ରିଦ୍)"),
            ("2023-08-15", "ସ୍ୱାଧୀନତା ଦିବସ"),
            ("2023-09-19", "ଗଣେଶ ଚତୁର୍ଥୀ"),
            ("2023-10-02", "ମହାତ୍ମା ଗାନ୍ଧୀଙ୍କ ଜୟନ୍ତୀ"),
            ("2023-10-24", "ଦଶହରା"),
            ("2023-11-14", "ଦୀପାବଳି (ବଳି ପ୍ରତିପଦା)"),
            ("2023-11-27", "ଗୁରୁ ନାନକଙ୍କ ଜୟନ୍ତୀ"),
            ("2023-12-25", "ବଡ଼ଦିନ"),
        )

    def test_l10n_pa(self):
        self.assertLocalizedHolidays(
            "pa",
            ("2023-01-26", "ਗਣਤੰਤਰ ਦਿਵਸ"),
            ("2023-03-07", "ਹੋਲੀ"),
            ("2023-03-30", "ਰਾਮ ਨੌਮੀ"),
            ("2023-04-04", "ਮਹਾਵੀਰ ਜੈਯੰਤੀ"),
            ("2023-04-07", "ਗੁੱਡ ਫਰਾਈਡੇ"),
            ("2023-04-14", "ਡਾ. ਬਾਬਾਸਾਹਿਬ ਅੰਬੇਡਕਰ ਜਯੰਤੀ"),
            ("2023-05-01", "ਮਹਾਰਾਸ਼ਟਰ ਦਿਵਸ"),
            ("2023-06-29", "ਬਕਰੀਦ"),
            ("2023-08-15", "ਸੁਤੰਤਰਤਾ ਦਿਵਸ"),
            ("2023-09-19", "ਗਣੇਸ਼ ਚਤੁਰਥੀ"),
            ("2023-10-02", "ਜਨਮ ਦਿਵਸ ਮਹਾਤਮਾ ਗਾਂਧੀ ਜੀ"),
            ("2023-10-24", "ਦੁਸਹਿਰਾ"),
            ("2023-11-14", "ਦੀਵਾਲੀ ਬਲੀ ਪ੍ਰਤਿਪਦਾ"),
            ("2023-11-27", "ਗੁਰਪੁਰਬ ਸਾਹਿਬ ਸ੍ਰੀ ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ"),
            ("2023-12-25", "ਕ੍ਰਿਸਮਿਸ ਦਿਵਸ"),
        )

    def test_l10n_ta(self):
        self.assertLocalizedHolidays(
            "ta",
            ("2023-01-26", "குடியரசு நாள்"),
            ("2023-03-07", "ஹோலி"),
            ("2023-03-30", "ராம நவமி"),
            ("2023-04-04", "மகாவீர் ஜெயந்தி"),
            ("2023-04-07", "புனித வெள்ளி"),
            ("2023-04-14", "டாக்டர் பி. ஆர். அம்பேத்கர் ஜெயந்தி"),
            ("2023-05-01", "மகாராஷ்டிரா நாள்"),
            ("2023-06-29", "ஈதுல் ஸுஹா (பக்ரீத்)"),
            ("2023-08-15", "சுதந்திர தினம்"),
            ("2023-09-19", "விநாயகர் சதுர்த்தி"),
            ("2023-10-02", "மகாத்மா காந்தி ஜெயந்தி"),
            ("2023-10-24", "விஜயதசமி"),
            ("2023-11-14", "தீபாவளி (பலி பிரதிபதா)"),
            ("2023-11-27", "குரு நானக் ஜெயந்தி"),
            ("2023-12-25", "கிறிஸ்துமஸ்"),
        )

    def test_l10n_te(self):
        self.assertLocalizedHolidays(
            "te",
            ("2023-01-26", "గణతంత్ర దినోత్సవం"),
            ("2023-03-07", "హోలీ"),
            ("2023-03-30", "శ్రీరామనవమి"),
            ("2023-04-04", "మహావీర్ జయంతి"),
            ("2023-04-07", "గుడ్ ఫ్రైడే"),
            ("2023-04-14", "డా. బాబాసాహెబ్ అంబేద్కర్ జయంతి"),
            ("2023-05-01", "మహారాష్ట్ర దినోత్సవం"),
            ("2023-06-29", "బక్రీద్"),
            ("2023-08-15", "స్వాతంత్ర్య దినోత్సవం"),
            ("2023-09-19", "గణేశ చవితి"),
            ("2023-10-02", "మహాత్మా గాంధీ జయంతి"),
            ("2023-10-24", "విజయదశమి"),
            ("2023-11-14", "దీపావళి బలి పాడ్యమి"),
            ("2023-11-27", "గురునానక్ జయంతి"),
            ("2023-12-25", "క్రిస్మస్ దినం"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2023-01-26", "یوم جمہوریہ"),
            ("2023-03-07", "ہولی"),
            ("2023-03-30", "رام نومی"),
            ("2023-04-04", "مہاویر جینتی"),
            ("2023-04-07", "گڈ فرائیڈے"),
            ("2023-04-14", "ڈاکٹر بابا صاحب امبیڈکر جینتی"),
            ("2023-05-01", "یوم مہاراشٹر"),
            ("2023-06-29", "عید الاضحی"),
            ("2023-08-15", "یوم آزادی"),
            ("2023-09-19", "گنیش چتورتھی"),
            ("2023-10-02", "مہاتما گاندھی جینتی"),
            ("2023-10-24", "دسہرہ"),
            ("2023-11-14", "دیوالی بلی پرتیپدا"),
            ("2023-11-27", "گرو نانک جینتی"),
            ("2023-12-25", "کرسمس کا دن"),
        )
