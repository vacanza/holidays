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

from holidays.financial.multi_commodity_exchange_of_india import MultiCommodityExchangeOfIndia
from tests.common import CommonFinancialTests


class TestMultiCommodityExchangeOfIndia(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(MultiCommodityExchangeOfIndia)

    def test_special_holidays(self):
        dts = (
            "2024-01-22",
            "2024-05-20",
            "2024-11-01",
            "2024-11-20",
            "2026-01-15",
        )
        self.assertHalfDayHoliday(dts)
        self.assertNoHoliday(dts)

    def test_republic_day(self):
        name = "Republic Day"
        years_absent = {2025, 2030, 2031, 2036, 2041, 2042, 2047, 2048}
        self.assertHolidayName(
            name, (f"{year}-01-26" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent)

    def test_good_friday(self):
        name = "Good Friday"
        self.assertHolidayName(
            name,
            "2024-03-29",
            "2025-04-18",
            "2026-04-03",
        )
        self.assertHolidayName(name, self.full_range)

    def test_independence_day(self):
        name = "Independence Day"
        years_absent = {2026, 2027, 2032, 2037, 2038, 2043, 2048, 2049}
        self.assertHolidayName(
            name, (f"{year}-08-15" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent)

    def test_mahatma_gandhi_jayanti(self):
        name = "Mahatma Gandhi Jayanti"
        years_absent = {2027, 2032, 2033, 2038, 2039, 2044, 2049}
        self.assertHolidayName(
            name, (f"{year}-10-02" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent)

    def test_diwali_laxmi_pujan(self):
        name = "Diwali Laxmi Pujan"
        years_absent = {2026, 2030, 2033}
        self.assertHolidayName(name, "2025-10-21")
        self.assertHolidayName(
            name, (year for year in range(2025, 2036) if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent, range(self.start_year, 2025))
        self.assertHalfDayHolidayName("Diwali Laxmi Pujan (Morning Session Closed)", "2024-11-01")

    def test_christmas(self):
        name = "Christmas"
        years_absent = {2027, 2032, 2033, 2038, 2039, 2044, 2049}
        self.assertHolidayName(
            name, (f"{year}-12-25" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent)

    def test_new_years_day(self):
        name = "New Year's Day (Evening Session Closed)"
        self.assertNoHolidayName(name)
        years_absent = {2028, 2033, 2034, 2039, 2040, 2045}
        self.assertHalfDayHolidayName(
            name, (f"{year}-01-01" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHalfDayHolidayName(name, years_absent)

    def test_dr_baba_saheb_ambedkar_jayanti(self):
        name = "Dr. Baba Saheb Ambedkar Jayanti (Morning Session Closed)"
        self.assertNoHolidayName(name)
        years_absent = {2024, 2028, 2029, 2030, 2035, 2040, 2041, 2046, 2047}
        self.assertHalfDayHolidayName(
            name, (f"{year}-04-14" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHalfDayHolidayName(name, years_absent)

    def test_maharashtra_day(self):
        name = "Maharashtra Day (Morning Session Closed)"
        self.assertNoHolidayName(name)
        years_absent = {2027, 2032, 2033, 2038, 2039, 2044, 2049}
        self.assertHalfDayHolidayName(
            name, (f"{year}-05-01" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHalfDayHolidayName(name, years_absent)

    def test_maha_shivaratri(self):
        name = "Maha Shivaratri (Morning Session Closed)"
        self.assertNoHolidayName(name)
        years_absent = {2026, 2027, 2029, 2030, 2033}
        self.assertHalfDayHolidayName(
            name,
            "2024-03-08",
            "2025-02-26",
        )
        self.assertHalfDayHolidayName(
            name, (year for year in range(self.start_year, 2036) if year not in years_absent)
        )
        self.assertNoHalfDayHolidayName(name, years_absent)

    def test_holi(self):
        name = "Holi (Morning Session Closed)"
        self.assertNoHolidayName(name)
        years_absent = {2028, 2031, 2032, 2034, 2035}
        self.assertHalfDayHolidayName(
            name,
            "2024-03-25",
            "2025-03-14",
            "2026-03-03",
        )
        self.assertHalfDayHolidayName(
            name, (year for year in range(self.start_year, 2036) if year not in years_absent)
        )
        self.assertNoHalfDayHolidayName(name, years_absent)

    def test_ram_navami(self):
        name = "Ram Navami (Morning Session Closed)"
        self.assertNoHolidayName(name)
        years_absent = {2025, 2029}
        self.assertHalfDayHolidayName(
            name,
            "2024-04-17",
            "2026-03-26",
        )
        self.assertHalfDayHolidayName(
            name, (year for year in range(self.start_year, 2036) if year not in years_absent)
        )
        self.assertNoHalfDayHolidayName(name, years_absent)

    def test_mahavir_jayanti(self):
        name = "Mahavir Jayanti (Morning Session Closed)"
        self.assertNoHolidayName(name)
        years_absent = {2024, 2027, 2031, 2034}
        self.assertHalfDayHolidayName(
            name,
            "2025-04-10",
            "2026-03-31",
        )
        self.assertHalfDayHolidayName(
            name, (year for year in range(self.start_year, 2036) if year not in years_absent)
        )
        self.assertNoHalfDayHolidayName(name, years_absent)

    def test_ganesh_chaturthi(self):
        name = "Ganesh Chaturthi (Morning Session Closed)"
        self.assertNoHolidayName(name)
        years_absent = {2024, 2027, 2030, 2031, 2033, 2034}
        self.assertHalfDayHolidayName(
            name,
            "2025-08-27",
            "2026-09-14",
        )
        self.assertHalfDayHolidayName(
            name, (year for year in range(self.start_year, 2036) if year not in years_absent)
        )
        self.assertNoHalfDayHolidayName(name, years_absent)

    def test_dussehra(self):
        name = "Dussehra (Morning Session Closed)"
        self.assertNoHolidayName(name)
        self.assertHolidayName("Dussehra", "2025-10-02")
        years_absent = {2024, 2025, 2027, 2030, 2031, 2034}
        self.assertHalfDayHolidayName(name, "2026-10-20")
        self.assertHalfDayHolidayName(
            name, (year for year in range(2026, 2036) if year not in years_absent)
        )
        self.assertNoHalfDayHolidayName(name, years_absent)

    def test_diwali_balipratipada(self):
        name = "Diwali Balipratipada (Morning Session Closed)"
        self.assertNoHolidayName(name)
        years_absent = {2024, 2027, 2030, 2031, 2033, 2034}
        self.assertHalfDayHolidayName(
            name,
            "2025-10-22",
            "2026-11-10",
        )
        self.assertHalfDayHolidayName(
            name, (year for year in range(self.start_year, 2035) if year not in years_absent)
        )
        self.assertNoHalfDayHolidayName(name, years_absent)

    def test_guru_nanak_jayanti(self):
        name = "Guru Nanak Jayanti (Morning Session Closed)"
        self.assertNoHolidayName(name)
        years_absent = {2027, 2030, 2033, 2034}
        self.assertHalfDayHolidayName(
            name,
            "2024-11-15",
            "2025-11-05",
            "2026-11-24",
        )
        self.assertHalfDayHolidayName(
            name, (year for year in range(self.start_year, 2036) if year not in years_absent)
        )
        self.assertNoHalfDayHolidayName(name, years_absent)

    def test_ashura(self):
        name = "Muharram (Morning Session Closed)"
        self.assertNoHolidayName(name)
        years_absent = {2025, 2028, 2031, 2036, 2039, 2043, 2046}
        self.assertHalfDayHolidayName(
            name,
            "2024-07-17",
            "2026-06-26",
        )
        self.assertHalfDayIslamicNoEstimatedHolidayName(
            name, (year for year in self.full_range if year not in years_absent)
        )
        self.assertNoHalfDayIslamicNoEstimatedHolidayName(name, years_absent)

    def test_eid_al_fitr(self):
        name = "Id-Ul-Fitr (Ramadan Eid) (Morning Session Closed)"
        self.assertNoHolidayName(name)
        years_absent = {2026, 2028, 2031, 2035, 2038, 2043, 2045, 2046}
        self.assertHalfDayHolidayName(
            name,
            "2024-04-11",
            "2025-03-31",
        )
        self.assertHalfDayIslamicNoEstimatedHolidayName(
            name, (year for year in self.full_range if year not in years_absent)
        )
        self.assertNoHalfDayIslamicNoEstimatedHolidayName(name, years_absent)
        self.assertNoHalfDayHoliday("2045-08-15")

    def test_eid_al_adha(self):
        name = "Bakri Id (Morning Session Closed)"
        self.assertNoHolidayName(name)
        years_absent = {2025, 2028, 2030, 2033, 2038, 2040, 2045, 2048}
        self.assertHalfDayHolidayName(
            name,
            "2024-06-17",
            "2026-05-28",
        )
        self.assertHalfDayIslamicNoEstimatedHolidayName(
            name, (year for year in self.full_range if year not in years_absent)
        )
        self.assertNoHalfDayIslamicNoEstimatedHolidayName(name, years_absent)

    def test_2024(self):
        self.assertHolidaysInYear(
            2024,
            ("2024-01-26", "Republic Day"),
            ("2024-03-29", "Good Friday"),
            ("2024-08-15", "Independence Day"),
            ("2024-10-02", "Mahatma Gandhi Jayanti"),
            ("2024-12-25", "Christmas"),
        )

    def test_2024_half_day(self):
        self.assertHalfDayHolidaysInYear(
            2024,
            ("2024-01-01", "New Year's Day (Evening Session Closed)"),
            ("2024-01-22", "Ram Mandir Pran Pratishtha (Morning Session Closed)"),
            ("2024-03-08", "Maha Shivaratri (Morning Session Closed)"),
            ("2024-03-25", "Holi (Morning Session Closed)"),
            ("2024-04-11", "Id-Ul-Fitr (Ramadan Eid) (Morning Session Closed)"),
            ("2024-04-17", "Ram Navami (Morning Session Closed)"),
            ("2024-05-01", "Maharashtra Day (Morning Session Closed)"),
            ("2024-05-20", "Parliamentary General Election (Morning Session Closed)"),
            ("2024-06-17", "Bakri Id (Morning Session Closed)"),
            ("2024-07-17", "Muharram (Morning Session Closed)"),
            ("2024-11-01", "Diwali Laxmi Pujan (Morning Session Closed)"),
            ("2024-11-15", "Guru Nanak Jayanti (Morning Session Closed)"),
            ("2024-11-20", "Maharashtra Assembly Election (Morning Session Closed)"),
        )

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-04-18", "Good Friday"),
            ("2025-08-15", "Independence Day"),
            ("2025-10-02", "Dussehra; Mahatma Gandhi Jayanti"),
            ("2025-10-21", "Diwali Laxmi Pujan"),
            ("2025-12-25", "Christmas"),
        )

    def test_2025_half_day(self):
        self.assertHalfDayHolidaysInYear(
            2025,
            ("2025-01-01", "New Year's Day (Evening Session Closed)"),
            ("2025-02-26", "Maha Shivaratri (Morning Session Closed)"),
            ("2025-03-14", "Holi (Morning Session Closed)"),
            ("2025-03-31", "Id-Ul-Fitr (Ramadan Eid) (Morning Session Closed)"),
            ("2025-04-10", "Mahavir Jayanti (Morning Session Closed)"),
            ("2025-04-14", "Dr. Baba Saheb Ambedkar Jayanti (Morning Session Closed)"),
            ("2025-05-01", "Maharashtra Day (Morning Session Closed)"),
            ("2025-08-27", "Ganesh Chaturthi (Morning Session Closed)"),
            ("2025-10-22", "Diwali Balipratipada (Morning Session Closed)"),
            ("2025-11-05", "Guru Nanak Jayanti (Morning Session Closed)"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-26", "Republic Day"),
            ("2026-04-03", "Good Friday"),
            ("2026-10-02", "Mahatma Gandhi Jayanti"),
            ("2026-12-25", "Christmas"),
        )

    def test_2026_half_day(self):
        self.assertHalfDayHolidaysInYear(
            2026,
            ("2026-01-01", "New Year's Day (Evening Session Closed)"),
            ("2026-01-15", "Maharashtra Municipal Corporation Election (Morning Session Closed)"),
            ("2026-03-03", "Holi (Morning Session Closed)"),
            ("2026-03-26", "Ram Navami (Morning Session Closed)"),
            ("2026-03-31", "Mahavir Jayanti (Morning Session Closed)"),
            ("2026-04-14", "Dr. Baba Saheb Ambedkar Jayanti (Morning Session Closed)"),
            ("2026-05-01", "Maharashtra Day (Morning Session Closed)"),
            ("2026-05-28", "Bakri Id (Morning Session Closed)"),
            ("2026-06-26", "Muharram (Morning Session Closed)"),
            ("2026-09-14", "Ganesh Chaturthi (Morning Session Closed)"),
            ("2026-10-20", "Dussehra (Morning Session Closed)"),
            ("2026-11-10", "Diwali Balipratipada (Morning Session Closed)"),
            ("2026-11-24", "Guru Nanak Jayanti (Morning Session Closed)"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2026-01-01", "New Year's Day (Evening Session Closed)"),
            ("2026-01-15", "Maharashtra Municipal Corporation Election (Morning Session Closed)"),
            ("2026-01-26", "Republic Day"),
            ("2026-03-03", "Holi (Morning Session Closed)"),
            ("2026-03-26", "Ram Navami (Morning Session Closed)"),
            ("2026-03-31", "Mahavir Jayanti (Morning Session Closed)"),
            ("2026-04-03", "Good Friday"),
            ("2026-04-14", "Dr. Baba Saheb Ambedkar Jayanti (Morning Session Closed)"),
            ("2026-05-01", "Maharashtra Day (Morning Session Closed)"),
            ("2026-05-28", "Bakri Id (Morning Session Closed)"),
            ("2026-06-26", "Muharram (Morning Session Closed)"),
            ("2026-09-14", "Ganesh Chaturthi (Morning Session Closed)"),
            ("2026-10-02", "Mahatma Gandhi Jayanti"),
            ("2026-10-20", "Dussehra (Morning Session Closed)"),
            ("2026-11-10", "Diwali Balipratipada (Morning Session Closed)"),
            ("2026-11-24", "Guru Nanak Jayanti (Morning Session Closed)"),
            ("2026-12-25", "Christmas"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2026-01-01", "New Year's Day (Evening Session Closed)"),
            ("2026-01-15", "Maharashtra Municipal Corporation Election (Morning Session Closed)"),
            ("2026-01-26", "Republic Day"),
            ("2026-03-03", "Holi (Morning Session Closed)"),
            ("2026-03-26", "Ram Navami (Morning Session Closed)"),
            ("2026-03-31", "Mahavir Jayanti (Morning Session Closed)"),
            ("2026-04-03", "Good Friday"),
            ("2026-04-14", "Dr. B. R. Ambedkar Jayanti (Morning Session Closed)"),
            ("2026-05-01", "Maharashtra Day (Morning Session Closed)"),
            ("2026-05-28", "Eid al-Adha (Morning Session Closed)"),
            ("2026-06-26", "Muharram (Morning Session Closed)"),
            ("2026-09-14", "Ganesh Chaturthi (Morning Session Closed)"),
            ("2026-10-02", "Mahatma Gandhi Jayanti"),
            ("2026-10-20", "Dussehra (Morning Session Closed)"),
            ("2026-11-10", "Diwali Balipratipada (Morning Session Closed)"),
            ("2026-11-24", "Guru Nanak Jayanti (Morning Session Closed)"),
            ("2026-12-25", "Christmas Day"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2026-01-01", "नए साल का दिन (शाम का सत्र बंद)"),
            ("2026-01-15", "महाराष्ट्र नगर निगम चुनाव (सुबह का सत्र बंद)"),
            ("2026-01-26", "गणतंत्र दिवस"),
            ("2026-03-03", "होली (सुबह का सत्र बंद)"),
            ("2026-03-26", "राम नवमी (सुबह का सत्र बंद)"),
            ("2026-03-31", "महावीर जयंती (सुबह का सत्र बंद)"),
            ("2026-04-03", "गुड फ्राइडे"),
            ("2026-04-14", "डॉ. बाबा साहेब अम्बेडकर जयंती (सुबह का सत्र बंद)"),
            ("2026-05-01", "महाराष्ट्र दिवस (सुबह का सत्र बंद)"),
            ("2026-05-28", "बकरीद (सुबह का सत्र बंद)"),
            ("2026-06-26", "मुहर्रम (सुबह का सत्र बंद)"),
            ("2026-09-14", "गणेश चतुर्थी (सुबह का सत्र बंद)"),
            ("2026-10-02", "महात्मा गांधी जयंती"),
            ("2026-10-20", "दशहरा (सुबह का सत्र बंद)"),
            ("2026-11-10", "दिवाली बलिप्रतिपदा (सुबह का सत्र बंद)"),
            ("2026-11-24", "गुरु नानक जयंती (सुबह का सत्र बंद)"),
            ("2026-12-25", "क्रिसमस"),
        )

    def test_l10n_mr(self):
        self.assertLocalizedHolidays(
            "mr",
            ("2026-01-01", "नवीन वर्षाचा दिवस (संध्याकाळचे सत्र बंद)"),
            ("2026-01-15", "महाराष्ट्र महानगरपालिका निवडणूक (सकाळचे सत्र बंद)"),
            ("2026-01-26", "प्रजासत्ताक दिन"),
            ("2026-03-03", "होळी (सकाळचे सत्र बंद)"),
            ("2026-03-26", "रामनवमी (सकाळचे सत्र बंद)"),
            ("2026-03-31", "महावीर जन्म कल्याणक (सकाळचे सत्र बंद)"),
            ("2026-04-03", "गुड फ्रायडे"),
            ("2026-04-14", "डॉ. बाबासाहेब आंबेडकर जयंती (सकाळचे सत्र बंद)"),
            ("2026-05-01", "महाराष्ट्र दिन (सकाळचे सत्र बंद)"),
            ("2026-05-28", "बकरी ईद (सकाळचे सत्र बंद)"),
            ("2026-06-26", "मोहरम (सकाळचे सत्र बंद)"),
            ("2026-09-14", "गणेश चतुर्थी (सकाळचे सत्र बंद)"),
            ("2026-10-02", "महात्मा गांधी जयंती"),
            ("2026-10-20", "दसरा (सकाळचे सत्र बंद)"),
            ("2026-11-10", "दिवाळी बलिप्रतिपदा (सकाळचे सत्र बंद)"),
            ("2026-11-24", "गुरुनानक जयंती (सकाळचे सत्र बंद)"),
            ("2026-12-25", "नाताळ"),
        )

    def test_l10n_ta(self):
        self.assertLocalizedHolidays(
            "ta",
            ("2026-01-01", "புத்தாண்டு தினம் (மாலை அமர்வு மூடப்படும்)"),
            ("2026-01-15", "மகாராஷ்டிரா மாநகராட்சித் தேர்தல் (காலை அமர்வு மூடப்படும்)"),
            ("2026-01-26", "குடியரசு நாள்"),
            ("2026-03-03", "ஹோலி (காலை அமர்வு மூடப்படும்)"),
            ("2026-03-26", "ராம நவமி (காலை அமர்வு மூடப்படும்)"),
            ("2026-03-31", "மகாவீர் ஜெயந்தி (காலை அமர்வு மூடப்படும்)"),
            ("2026-04-03", "புனித வெள்ளி"),
            ("2026-04-14", "டாக்டர் பி. ஆர். அம்பேத்கர் ஜெயந்தி (காலை அமர்வு மூடப்படும்)"),
            ("2026-05-01", "மகாராஷ்டிரா நாள் (காலை அமர்வு மூடப்படும்)"),
            ("2026-05-28", "ஈதுல் ஸுஹா (பக்ரீத்) (காலை அமர்வு மூடப்படும்)"),
            ("2026-06-26", "முஹர்ரம் (காலை அமர்வு மூடப்படும்)"),
            ("2026-09-14", "விநாயகர் சதுர்த்தி (காலை அமர்வு மூடப்படும்)"),
            ("2026-10-02", "மகாத்மா காந்தி ஜெயந்தி"),
            ("2026-10-20", "விஜயதசமி (காலை அமர்வு மூடப்படும்)"),
            ("2026-11-10", "தீபாவளி (பலி பிரதிபதா) (காலை அமர்வு மூடப்படும்)"),
            ("2026-11-24", "குரு நானக் ஜெயந்தி (காலை அமர்வு மூடப்படும்)"),
            ("2026-12-25", "கிறிஸ்துமஸ்"),
        )
