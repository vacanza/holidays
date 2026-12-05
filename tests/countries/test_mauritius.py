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
        years = range(1988, 2050)
        super().setUpClass(Mauritius, years=years)
        cls.no_estimated_holidays = Mauritius(years=years, islamic_show_estimated=False)

    def test_special_holidays(self):
        self.assertHolidayName("Public Holiday", "2019-07-29", "2019-09-09")

    def test_new_years_day(self):
        self.assertHolidayName("New Year's Day", (f"{year}-01-01" for year in range(1988, 2050)))

    def test_day_after_new_years_day(self):
        self.assertHolidayName(
            "Day after New Year's Day", (f"{year}-01-02" for year in range(1988, 2050))
        )

    def test_abolition_of_slavery_day(self):
        self.assertHolidayName(
            "Abolition of Slavery", (f"{year}-02-01" for year in range(1988, 2050))
        )

    def test_independence_and_republic_day(self):
        self.assertHolidayName(
            "Independence and Republic Day", (f"{year}-03-12" for year in range(1988, 2050))
        )

    def test_labour_day(self):
        self.assertHolidayName("Labour Day", (f"{year}-05-01" for year in range(1988, 2050)))

    def test_assumption_day(self):
        name = "Assumption of the Blessed Virgin Mary"
        self.assertHolidayName(name, (f"{year}-08-15" for year in range(2016, 2050, 2)))
        self.assertNoHolidayName(name, range(1988, 2016), range(2017, 2050, 2))

    def test_all_saints_day(self):
        name = "All Saints' Day"
        self.assertHolidayName(
            name, (f"{year}-11-01" for year in (*range(1988, 2016), *range(2017, 2050, 2)))
        )
        self.assertNoHolidayName(name, range(2016, 2050, 2))

    def test_arrival_of_indentured_labourers_day(self):
        self.assertHolidayName(
            "Arrival of Indentured Labourers", (f"{year}-11-02" for year in range(1988, 2050))
        )

    def test_christmas_day(self):
        self.assertHolidayName("Christmas Day", (f"{year}-12-25" for year in range(1988, 2050)))

    def test_chinese_spring_festival(self):
        name = "Chinese Spring Festival"
        self.assertHolidayName(
            name,
            "2021-02-12",
            "2022-02-01",
            "2023-01-22",
            "2024-02-10",
            "2025-01-29",
        )
        self.assertHolidayName(name, range(1988, 2050))

    def test_eid_al_fitr(self):
        name = "Eid-ul-Fitr"
        self.assertHolidayName(
            name,
            "2021-05-14",
            "2022-05-03",
            "2023-04-22",
            "2024-04-11",
            "2025-04-01",
        )
        self.assertHolidayName(name, self.no_estimated_holidays, range(1988, 2050))

    def test_thaipusam(self):
        name = "Thaipoosam Cavadee"
        self.assertHolidayName(
            name,
            "2021-01-28",
            "2022-01-18",
            "2023-02-04",
            "2024-01-25",
            "2025-02-11",
        )
        self.assertHolidayName(name, range(1988, 2050))

    def test_maha_shivaratri(self):
        name = "Maha Shivaratree"
        self.assertHolidayName(
            name,
            "2021-03-11",
            "2022-03-01",
            "2023-02-18",
            "2024-03-08",
            "2025-02-26",
        )
        self.assertHolidayName(name, range(2001, 2036))

    def test_ougadi(self):
        name = "Ougadi"
        self.assertHolidayName(
            name,
            "2021-04-13",
            "2022-04-02",
            "2023-03-22",
            "2024-04-09",
            "2025-03-30",
        )
        self.assertHolidayName(name, range(2001, 2036))

    def test_ganesh_chaturthi(self):
        name = "Ganesh Chaturthi"
        self.assertHolidayName(
            name,
            "2021-09-11",
            "2022-09-01",
            "2023-09-20",
            "2024-09-08",
            "2025-08-28",
        )
        self.assertHolidayName(name, range(2001, 2036))

    def test_diwali(self):
        name = "Divali"
        self.assertHolidayName(
            name,
            "2021-11-04",
            "2022-10-24",
            "2023-11-12",
            "2024-10-31",
            "2025-10-20",
        )
        self.assertHolidayName(name, range(2001, 2036))

    def test_observed(self):
        obs_dts = (
            "2026-11-09",
            "2028-01-03",
            "2028-02-28",
            "2028-03-13",
            "2029-02-12",
            "2030-02-04",
            "2030-09-02",
            "2031-11-03",
            "2032-02-02",
            "2032-04-12",
            "2032-08-16",
            "2033-05-02",
            "2033-12-26",
            "2043-01-26",
        )
        self.assertHoliday(obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)
        self.assertHolidayName("Divali (observed)", "2026-11-09")
        # Observed on a day that is already a public holiday.
        self.assertHolidayName("New Year's Day (observed)", "2034-01-02")
        self.assertHolidayName("All Saints' Day (observed)", "2037-11-02")
        self.assertHolidayName("Eid-ul-Fitr (observed, estimated)", "2028-02-28")
        # Sunday holidays before the 2026 amendment came into force are not observed.
        self.assertNoHoliday("2023-11-13", "2025-03-31", "2026-02-16")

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

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2028-01-01", "New Year's Day"),
            ("2028-01-02", "Day after New Year's Day"),
            ("2028-01-03", "Day after New Year's Day (observed)"),
            ("2028-01-26", "Chinese Spring Festival"),
            ("2028-02-01", "Abolition of Slavery"),
            ("2028-02-09", "Thaipoosam Cavadee"),
            ("2028-02-23", "Maha Shivaratree"),
            ("2028-02-27", "Eid-ul-Fitr (estimated)"),
            ("2028-02-28", "Eid-ul-Fitr (observed, estimated)"),
            ("2028-03-12", "Independence and Republic Day"),
            ("2028-03-13", "Independence and Republic Day (observed)"),
            ("2028-03-27", "Ougadi"),
            ("2028-05-01", "Labour Day"),
            ("2028-08-15", "Assumption of the Blessed Virgin Mary"),
            ("2028-08-23", "Ganesh Chaturthi"),
            ("2028-10-17", "Divali"),
            ("2028-11-02", "Arrival of Indentured Labourers"),
            ("2028-12-25", "Christmas Day"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2028-01-01", "New Year's Day"),
            ("2028-01-02", "Day after New Year's Day"),
            ("2028-01-03", "Day after New Year's Day (observed)"),
            ("2028-01-26", "Chinese Spring Festival"),
            ("2028-02-01", "Abolition of Slavery"),
            ("2028-02-09", "Thaipusam"),
            ("2028-02-23", "Maha Shivaratri"),
            ("2028-02-27", "Eid al-Fitr (estimated)"),
            ("2028-02-28", "Eid al-Fitr (observed, estimated)"),
            ("2028-03-12", "Independence and Republic Day"),
            ("2028-03-13", "Independence and Republic Day (observed)"),
            ("2028-03-27", "Ugadi"),
            ("2028-05-01", "Labor Day"),
            ("2028-08-15", "Assumption Day"),
            ("2028-08-23", "Ganesh Chaturthi"),
            ("2028-10-17", "Diwali"),
            ("2028-11-02", "Arrival of Indentured Laborers"),
            ("2028-12-25", "Christmas Day"),
        )
        # All Saints' Day is only observed in odd years.
        self.assertEqual(
            Mauritius(years=2027, language="en_US").get("2027-11-01"), "All Saints' Day"
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2028-01-01", "नए साल का दिन"),
            ("2028-01-02", "नए साल के बाद का दिन"),
            ("2028-01-03", "नए साल के बाद का दिन (मनाया गया)"),
            ("2028-01-26", "चीनी वसंत उत्सव"),
            ("2028-02-01", "दास प्रथा उन्मूलन दिवस"),
            ("2028-02-09", "थाईपूसम कावड़ी"),
            ("2028-02-23", "महाशिवरात्रि"),
            ("2028-02-27", "ईद-उल-फितर (अनुमानित)"),
            ("2028-02-28", "ईद-उल-फितर (मनाया गया, अनुमानित)"),
            ("2028-03-12", "स्वतंत्रता और गणतंत्र दिवस"),
            ("2028-03-13", "स्वतंत्रता और गणतंत्र दिवस (मनाया गया)"),
            ("2028-03-27", "उगादि"),
            ("2028-05-01", "मजदूर दिवस"),
            ("2028-08-15", "धन्य कुँवारी मरियम का स्वर्गारोहण"),
            ("2028-08-23", "गणेश चतुर्थी"),
            ("2028-10-17", "दिवाली"),
            ("2028-11-02", "गिरमिटिया मजदूरों का आगमन"),
            ("2028-12-25", "क्रिसमस डे"),
        )
        # All Saints' Day is only observed in odd years.
        self.assertEqual(Mauritius(years=2027, language="hi").get("2027-11-01"), "सर्व संत दिवस")
