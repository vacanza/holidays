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

from holidays.financial.reserve_bank_of_india import ReserveBankOfIndia
from tests.common import CommonFinancialTests


class TestReserveBankOfIndia(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(ReserveBankOfIndia)

    def test_special_holidays(self):
        for name, dts in {
            "Half-Yearly Closing of Bank Accounts": ("2011-09-30", "2012-09-29"),
            "Maharashtra Municipal Corporation Election": (
                "2012-02-16",
                "2017-02-21",
                "2026-01-15",
            ),
            "Parliamentary General Election": ("2014-04-24", "2019-04-29", "2024-05-20"),
            "Maharashtra Assembly Election": ("2014-10-15", "2019-10-21", "2024-11-20"),
            "Day of Mourning for Lata Mangeshkar": ("2022-02-07",),
            "Ram Mandir Pran Pratishtha": ("2024-01-22",),
        }.items():
            self.assertHolidayName(name, dts)

    def test_weekend(self):
        for dt in (
            "2015-08-02",  # SUN.
            "2015-09-06",  # SUN.
            "2015-09-12",  # 2nd SAT.
            "2015-09-26",  # 4th SAT.
            "2024-06-08",  # 2nd SAT.
            "2024-06-09",  # SUN.
            "2024-06-22",  # 4th SAT.
        ):
            self.assertTrue(self.holidays.is_weekend(dt))
            self.assertFalse(self.holidays.is_working_day(dt))
            self.assertNoHoliday(dt)

        for dt in (
            "2015-08-08",  # 2nd SAT before September 2015.
            "2015-08-22",  # 4th SAT before September 2015.
            "2015-09-05",  # 1st SAT.
            "2015-09-19",  # 3rd SAT.
            "2024-06-01",  # 1st SAT.
            "2024-06-15",  # 3rd SAT.
            "2024-06-29",  # 5th SAT.
        ):
            self.assertFalse(self.holidays.is_weekend(dt))
            self.assertTrue(self.holidays.is_working_day(dt))

        # Holiday on a working Saturday.
        self.assertFalse(self.holidays.is_working_day("2026-08-15"))

    def test_republic_day(self):
        name = "Republic Day"
        years_absent = {2014, 2020, 2025, 2031, 2042, 2048}
        self.assertHolidayName(
            name, (f"{year}-01-26" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent)

    def test_chhatrapati_shivaji_maharaj_jayanti(self):
        name = "Chhatrapati Shivaji Maharaj Jayanti"
        years_absent = {2012, 2017, 2023, 2034, 2040, 2045}
        self.assertHolidayName(
            name, (f"{year}-02-19" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent)

    def test_annual_closing_of_bank_accounts(self):
        name = "Annual Closing of Bank Accounts"
        self.assertHolidayName(name, self.full_range)
        dts_observed = (
            "2012-04-02",
            "2018-04-02",
            "2029-04-02",
            "2035-04-02",
            "2040-04-02",
            "2046-04-02",
        )
        years_observed = {int(dt[:4]) for dt in dts_observed}
        self.assertHolidayName(name, dts_observed)
        self.assertHolidayName(
            name, (f"{year}-04-01" for year in self.full_range if year not in years_observed)
        )
        self.assertNoHoliday(f"{year}-04-01" for year in years_observed)

    def test_good_friday(self):
        name = "Good Friday"
        self.assertHolidayName(
            name,
            "2011-04-22",
            "2012-04-06",
            "2013-03-29",
            "2014-04-18",
            "2015-04-03",
            "2016-03-25",
            "2017-04-14",
            "2018-03-30",
            "2019-04-19",
            "2020-04-10",
            "2021-04-02",
            "2022-04-15",
            "2023-04-07",
            "2024-03-29",
            "2025-04-18",
            "2026-04-03",
            "2027-03-26",
        )
        self.assertHolidayName(name, self.full_range)

    def test_dr_baba_saheb_ambedkar_jayanti(self):
        name = "Dr. Baba Saheb Ambedkar Jayanti"
        years_absent = {2013, 2019, 2024, 2030, 2041, 2047}
        self.assertHolidayName(
            name, (f"{year}-04-14" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent)

    def test_maharashtra_day(self):
        name = "Maharashtra Day"
        years_absent = {2011, 2016, 2022, 2033, 2039, 2044}
        self.assertHolidayName(
            name, (f"{year}-05-01" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent)

    def test_annual_closing_of_rbi(self):
        name = "Annual Closing of RBI"
        self.assertHolidayName(
            name,
            "2011-07-01",
            "2012-07-02",
            "2013-07-01",
            "2014-07-01",
            "2015-07-01",
            "2016-07-01",
            "2017-07-01",
            "2018-07-02",
        )
        self.assertNoHoliday("2012-07-01", "2018-07-01")
        self.assertNoHolidayName(name, range(2019, self.end_year))

    def test_independence_day(self):
        name = "Independence Day"
        years_absent = {2021, 2027, 2032, 2038, 2049}
        self.assertHolidayName(
            name, (f"{year}-08-15" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent)

    def test_mahatma_gandhi_jayanti(self):
        name = "Mahatma Gandhi Jayanti"
        years_absent = {2011, 2016, 2022, 2033, 2039, 2044}
        self.assertHolidayName(
            name, (f"{year}-10-02" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent)

    def test_christmas(self):
        name = "Christmas"
        years_absent = {2011, 2016, 2022, 2033, 2039, 2044}
        self.assertHolidayName(
            name, (f"{year}-12-25" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent)

    def test_maha_shivaratri(self):
        name = "Maha Shivaratri"
        self.assertHolidayName(
            name,
            "2011-03-02",
            "2012-02-20",
            "2014-02-27",
            "2015-02-17",
            "2016-03-07",
            "2017-02-24",
            "2018-02-13",
            "2019-03-04",
            "2020-02-21",
            "2021-03-11",
            "2022-03-01",
            "2023-02-18",
            "2024-03-08",
            "2025-02-26",
            "2027-03-06",
        )
        self.assertNoHolidayName(name, 2013, 2026)

    def test_holi(self):
        name = "Holi"
        self.assertHolidayName(
            name,
            "2012-03-08",
            "2013-03-27",
            "2014-03-17",
            "2015-03-06",
            "2016-03-24",
            "2017-03-13",
            "2018-03-02",
            "2019-03-21",
            "2020-03-10",
            "2021-03-29",
            "2022-03-18",
            "2023-03-07",
            "2024-03-25",
            "2025-03-14",
            "2026-03-03",
            "2027-03-22",
        )
        self.assertNoHolidayName(name, 2011)

    def test_gudi_padwa(self):
        name = "Gudi Padwa"
        self.assertHolidayName(
            name,
            "2011-04-04",
            "2012-03-23",
            "2013-04-11",
            "2014-03-31",
            "2015-03-21",
            "2016-04-08",
            "2017-03-28",
            "2019-04-06",
            "2020-03-25",
            "2021-04-13",
            "2022-04-02",
            "2023-03-22",
            "2024-04-09",
            "2026-03-19",
            "2027-04-07",
        )
        self.assertNoHolidayName(name, 2018, 2025)

    def test_ram_navami(self):
        name = "Ram Navami"
        self.assertHolidayName(
            name,
            "2011-04-12",
            "2013-04-19",
            "2014-04-08",
            "2015-03-28",
            "2016-04-15",
            "2017-04-04",
            "2019-04-13",
            "2020-04-02",
            "2021-04-21",
            "2023-03-30",
            "2024-04-17",
            "2026-03-26",
            "2027-04-15",
        )
        self.assertNoHolidayName(name, 2012, 2018, 2022, 2025)

    def test_mahavir_jayanti(self):
        name = "Mahavir Jayanti"
        self.assertHolidayName(
            name,
            "2011-04-16",
            "2012-04-05",
            "2013-04-24",
            "2015-04-02",
            "2016-04-19",
            "2018-03-29",
            "2019-04-17",
            "2020-04-06",
            "2022-04-14",
            "2023-04-04",
            "2025-04-10",
            "2026-03-31",
            "2027-04-19",
        )
        self.assertNoHolidayName(name, 2014, 2017, 2021, 2024)

    def test_buddha_purnima(self):
        name = "Buddha Purnima"
        self.assertHolidayName(
            name,
            "2011-05-17",
            "2013-05-25",
            "2014-05-14",
            "2015-05-04",
            "2016-05-21",
            "2017-05-10",
            "2018-04-30",
            "2019-05-18",
            "2020-05-07",
            "2021-05-26",
            "2022-05-16",
            "2023-05-05",
            "2024-05-23",
            "2025-05-12",
            "2026-05-01",
            "2027-05-20",
        )
        self.assertNoHolidayName(name, 2012)

    def test_parsi_new_year(self):
        name = "Parsi New Year (Shahenshahi)"
        self.assertHolidayName(
            name,
            "2011-08-19",
            "2012-08-18",
            "2014-08-18",
            "2015-08-18",
            "2016-08-17",
            "2017-08-17",
            "2018-08-17",
            "2019-08-17",
            "2021-08-16",
            "2022-08-16",
            "2023-08-16",
            "2024-08-15",
            "2025-08-15",
            "2026-08-15",
        )
        self.assertNoHolidayName(name, 2013, 2020, 2027)

    def test_ganesh_chaturthi(self):
        name = "Ganesh Chaturthi"
        self.assertHolidayName(
            name,
            "2011-09-01",
            "2012-09-19",
            "2013-09-09",
            "2014-08-29",
            "2015-09-17",
            "2016-09-05",
            "2017-08-25",
            "2018-09-13",
            "2019-09-02",
            "2020-08-22",
            "2021-09-10",
            "2022-08-31",
            "2023-09-19",
            "2024-09-07",
            "2025-08-27",
            "2026-09-14",
            "2027-09-04",
        )

    def test_dussehra(self):
        name = "Dussehra"
        self.assertHolidayName(
            name,
            "2011-10-06",
            "2012-10-24",
            "2014-10-03",
            "2015-10-22",
            "2016-10-11",
            "2017-09-30",
            "2018-10-18",
            "2019-10-08",
            "2021-10-15",
            "2022-10-05",
            "2023-10-24",
            "2024-10-12",
            "2025-10-02",
            "2026-10-20",
            "2027-10-09",
        )
        self.assertNoHolidayName(name, 2013, 2020)

    def test_diwali_laxmi_pujan(self):
        name = "Diwali Laxmi Pujan"
        self.assertHolidayName(
            name,
            "2011-10-26",
            "2012-11-13",
            "2014-10-23",
            "2015-11-11",
            "2017-10-19",
            "2018-11-07",
            "2020-11-14",
            "2021-11-04",
            "2022-10-24",
            "2024-11-01",
            "2025-10-21",
            "2027-10-29",
        )
        self.assertNoHolidayName(name, 2013, 2016, 2019, 2023, 2026)

    def test_diwali_balipratipada(self):
        name = "Diwali Balipratipada"
        self.assertHolidayName(
            name,
            "2011-10-27",
            "2012-11-14",
            "2013-11-04",
            "2014-10-24",
            "2015-11-12",
            "2016-10-31",
            "2017-10-20",
            "2018-11-08",
            "2019-10-28",
            "2020-11-16",
            "2021-11-05",
            "2022-10-26",
            "2023-11-14",
            "2024-11-02",
            "2025-10-22",
            "2026-11-10",
            "2027-10-30",
        )

    def test_guru_nanak_jayanti(self):
        name = "Guru Nanak Jayanti"
        self.assertHolidayName(
            name,
            "2011-11-10",
            "2012-11-28",
            "2014-11-06",
            "2015-11-25",
            "2016-11-14",
            "2017-11-04",
            "2018-11-23",
            "2019-11-12",
            "2020-11-30",
            "2021-11-19",
            "2022-11-08",
            "2023-11-27",
            "2024-11-15",
            "2025-11-05",
            "2026-11-24",
        )
        self.assertNoHolidayName(name, 2013, 2027)

    def test_muharram(self):
        name = "Muharram"
        self.assertHolidayName(
            name,
            "2011-12-06",
            "2013-11-15",
            "2014-11-04",
            "2015-10-24",
            "2016-10-12",
            "2018-09-20",
            "2019-09-10",
            "2021-08-19",
            "2022-08-09",
            "2023-07-29",
            "2024-07-17",
            "2026-06-26",
            "2027-06-16",
        )
        self.assertNoHolidayName(name, 2012, 2017, 2020, 2025)

    def test_id_e_milad(self):
        name = "Id-E-Milad"
        self.assertHolidayName(
            name,
            "2011-02-16",
            "2013-01-25",
            "2014-01-14",
            "2015-12-24",
            "2016-12-12",
            "2017-12-01",
            "2018-11-21",
            "2020-10-30",
            "2021-10-19",
            "2023-09-29",
            "2024-09-18",
            "2025-09-08",
            "2026-08-26",
        )
        self.assertNoHolidayName(name, 2012, 2019, 2022, 2027)

    def test_id_ul_fitr(self):
        name = "Id-Ul-Fitr (Ramadan Eid)"
        self.assertHolidayName(
            name,
            "2011-08-31",
            "2012-08-20",
            "2013-08-09",
            "2014-07-29",
            "2015-07-18",
            "2016-07-06",
            "2017-06-26",
            "2018-06-16",
            "2019-06-05",
            "2020-05-25",
            "2021-05-13",
            "2022-05-03",
            "2023-04-22",
            "2024-04-11",
            "2025-03-31",
            "2026-03-21",
            "2027-03-10",
        )

    def test_bakri_id(self):
        name = "Bakri Id"
        self.assertHolidayName(
            name,
            "2011-11-07",
            "2012-10-26",
            "2013-10-16",
            "2014-10-06",
            "2015-09-25",
            "2016-09-13",
            "2017-09-02",
            "2018-08-22",
            "2019-08-12",
            "2020-08-01",
            "2021-07-21",
            "2023-06-29",
            "2024-06-17",
            "2025-06-07",
            "2026-05-28",
            "2027-05-17",
        )
        self.assertNoHolidayName(name, 2022)

    def test_islamic_estimated(self):
        self.assertHolidayName("Id-Ul-Fitr (Ramadan Eid)", "2027-03-10")
        self.assertHolidayName("Bakri Id (estimated)", "2028-05-06")
        self.assertEqual(
            "Bakri Id",
            ReserveBankOfIndia(years=2028, islamic_show_estimated=False).get("2028-05-06"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2024-01-22", "Ram Mandir Pran Pratishtha"),
            ("2024-01-26", "Republic Day"),
            ("2024-02-19", "Chhatrapati Shivaji Maharaj Jayanti"),
            ("2024-03-08", "Maha Shivaratri"),
            ("2024-03-25", "Holi"),
            ("2024-03-29", "Good Friday"),
            ("2024-04-01", "Annual Closing of Bank Accounts"),
            ("2024-04-09", "Gudi Padwa"),
            ("2024-04-11", "Id-Ul-Fitr (Ramadan Eid)"),
            ("2024-04-17", "Ram Navami"),
            ("2024-05-01", "Maharashtra Day"),
            ("2024-05-20", "Parliamentary General Election"),
            ("2024-05-23", "Buddha Purnima"),
            ("2024-06-17", "Bakri Id"),
            ("2024-07-17", "Muharram"),
            ("2024-08-15", "Independence Day; Parsi New Year (Shahenshahi)"),
            ("2024-09-07", "Ganesh Chaturthi"),
            ("2024-09-18", "Id-E-Milad"),
            ("2024-10-02", "Mahatma Gandhi Jayanti"),
            ("2024-10-12", "Dussehra"),
            ("2024-11-01", "Diwali Laxmi Pujan"),
            ("2024-11-02", "Diwali Balipratipada"),
            ("2024-11-15", "Guru Nanak Jayanti"),
            ("2024-11-20", "Maharashtra Assembly Election"),
            ("2024-12-25", "Christmas"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2024-01-22", "Ram Mandir Pran Pratishtha"),
            ("2024-01-26", "Republic Day"),
            ("2024-02-19", "Chhatrapati Shivaji Maharaj's Birthday"),
            ("2024-03-08", "Maha Shivaratri"),
            ("2024-03-25", "Holi"),
            ("2024-03-29", "Good Friday"),
            ("2024-04-01", "Annual Closing of Bank Accounts"),
            ("2024-04-09", "Gudi Padwa"),
            ("2024-04-11", "Eid al-Fitr"),
            ("2024-04-17", "Ram Navami"),
            ("2024-05-01", "Maharashtra Day"),
            ("2024-05-20", "Parliamentary General Election"),
            ("2024-05-23", "Buddha Purnima"),
            ("2024-06-17", "Eid al-Adha"),
            ("2024-07-17", "Muharram"),
            ("2024-08-15", "Independence Day; Parsi New Year (Shahenshahi)"),
            ("2024-09-07", "Ganesh Chaturthi"),
            ("2024-09-18", "Prophet's Birthday"),
            ("2024-10-02", "Mahatma Gandhi Jayanti"),
            ("2024-10-12", "Dussehra"),
            ("2024-11-01", "Diwali Laxmi Pujan"),
            ("2024-11-02", "Diwali Balipratipada"),
            ("2024-11-15", "Guru Nanak Jayanti"),
            ("2024-11-20", "Maharashtra Assembly Election"),
            ("2024-12-25", "Christmas Day"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2024-01-22", "राम मंदिर प्राण प्रतिष्ठा"),
            ("2024-01-26", "गणतंत्र दिवस"),
            ("2024-02-19", "छत्रपति शिवाजी महाराज जयंती"),
            ("2024-03-08", "महाशिवरात्रि"),
            ("2024-03-25", "होली"),
            ("2024-03-29", "गुड फ्राइडे"),
            ("2024-04-01", "बैंक खातों की वार्षिक लेखाबंदी"),
            ("2024-04-09", "गुड़ी पड़वा"),
            ("2024-04-11", "ईद-उल-फितर (रमज़ान ईद)"),
            ("2024-04-17", "राम नवमी"),
            ("2024-05-01", "महाराष्ट्र दिवस"),
            ("2024-05-20", "संसदीय आम चुनाव"),
            ("2024-05-23", "बुद्ध पूर्णिमा"),
            ("2024-06-17", "बकरीद"),
            ("2024-07-17", "मुहर्रम"),
            ("2024-08-15", "पारसी नव वर्ष (शहंशाही); स्वतंत्रता दिवस"),
            ("2024-09-07", "गणेश चतुर्थी"),
            ("2024-09-18", "ईद-ए-मिलाद"),
            ("2024-10-02", "महात्मा गांधी जयंती"),
            ("2024-10-12", "दशहरा"),
            ("2024-11-01", "दिवाली लक्ष्मी पूजन"),
            ("2024-11-02", "दिवाली बलिप्रतिपदा"),
            ("2024-11-15", "गुरु नानक जयंती"),
            ("2024-11-20", "महाराष्ट्र विधानसभा चुनाव"),
            ("2024-12-25", "क्रिसमस"),
        )
