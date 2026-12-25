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

from holidays.constants import BANK, PUBLIC
from holidays.countries.pakistan import Pakistan
from tests.common import CommonCountryTests


class TestPakistan(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Pakistan)

    def test_no_holidays(self):
        super().test_no_holidays()

        self.assertNoHolidays(Pakistan(categories=BANK, years=range(self.start_year, 2002)))

    def test_special_holidays(self):
        self.assertHolidayName(
            "Eid-ul-Fitr",
            "2007-10-16",
            "2008-10-01",
            "2010-09-13",
            "2011-09-03",
            "2014-08-01",
            "2015-07-20",
            "2015-07-21",
            "2016-07-05",
            "2018-06-15",
            "2019-06-04",
            "2020-05-22",
            "2020-05-23",
            "2020-05-27",
            "2021-05-10",
            "2021-05-11",
            "2021-05-12",
            "2022-05-02",
            "2023-04-21",
            "2023-04-25",
            "2026-03-20",
        )
        self.assertHolidayName(
            "Eid-ul-Adha",
            "2008-12-08",
            "2009-11-27",
            "2012-10-29",
            "2013-10-18",
            "2017-09-01",
            "2018-08-21",
            "2019-08-15",
            "2021-07-20",
            "2022-07-08",
            "2022-07-09",
            "2023-06-28",
            "2025-06-06",
            "2026-05-26",
        )
        self.assertHolidayName(
            "General Election Day",
            "2008-02-18",
            "2018-07-25",
            "2024-02-08",
        )
        self.assertHolidayName("Benazir Bhutto's Martyrdom Day", "2008-12-27")
        self.assertHolidayName("Youm-e-Ishq-e-Rasool", "2012-09-21")

    def test_kashmir_day(self):
        name = "Kashmir Solidarity Day"
        self.assertHolidayName(name, (f"{year}-02-05" for year in range(1990, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1990))

    def test_pakistan_day(self):
        name = "Pakistan Day"
        self.assertHolidayName(name, (f"{year}-03-23" for year in range(1956, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1956))

    def test_labor_day(self):
        name = "Labour Day"
        self.assertHolidayName(name, (f"{year}-05-01" for year in range(1972, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1972))

    def test_youm_e_takbeer(self):
        name = "Youm-e-Takbeer"
        self.assertHolidayName(name, (f"{year}-05-28" for year in range(2024, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2024))

    def test_independence_day(self):
        self.assertHolidayName("Independence Day", (f"{year}-08-14" for year in self.full_range))

    def test_iqbal_day(self):
        name = "Iqbal Day"
        self.assertHolidayName(
            name,
            (
                f"{year}-11-09"
                for year in (*range(self.start_year, 2015), *range(2022, self.end_year))
            ),
        )
        self.assertNoHolidayName(name, range(2015, 2022))

    def test_quaid_e_azam_day(self):
        self.assertHolidayName("Quaid-e-Azam Day", (f"{year}-12-25" for year in self.full_range))

    def test_eid_al_fitr(self):
        name = "Eid-ul-Fitr"
        self.assertHolidayName(
            name,
            "2020-05-22",
            "2020-05-23",
            "2020-05-24",
            "2020-05-25",
            "2020-05-26",
            "2020-05-27",
            "2021-05-10",
            "2021-05-11",
            "2021-05-12",
            "2021-05-13",
            "2021-05-14",
            "2021-05-15",
            "2022-05-02",
            "2022-05-03",
            "2022-05-04",
            "2022-05-05",
            "2023-04-21",
            "2023-04-22",
            "2023-04-23",
            "2023-04-24",
            "2023-04-25",
            "2024-04-10",
            "2024-04-11",
            "2024-04-12",
            "2025-03-31",
            "2025-04-01",
            "2025-04-02",
            "2026-03-20",
            "2026-03-21",
        )
        self.assertNoHolidayName(name, "2026-03-22", "2026-03-23")
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_eid_al_adha(self):
        name = "Eid-ul-Adha"
        self.assertHolidayName(
            name,
            "2020-07-31",
            "2020-08-01",
            "2020-08-02",
            "2021-07-20",
            "2021-07-21",
            "2021-07-22",
            "2022-07-08",
            "2022-07-09",
            "2022-07-10",
            "2022-07-11",
            "2022-07-12",
            "2023-06-28",
            "2023-06-29",
            "2023-06-30",
            "2023-07-01",
            "2024-06-17",
            "2024-06-18",
            "2024-06-19",
            "2025-06-06",
            "2025-06-07",
            "2025-06-08",
            "2025-06-09",
            "2026-05-26",
            "2026-05-27",
            "2026-05-28",
        )
        self.assertNoHoliday("2021-07-23", "2026-05-29")
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_prophets_birthday(self):
        name = "Eid Milad-un-Nabi"
        self.assertHolidayName(
            name,
            "2020-10-30",
            "2021-10-19",
            "2022-10-09",
            "2023-09-29",
            "2024-09-17",
            "2025-09-06",
            "2026-08-26",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_ashura(self):
        name = "Ashura"
        self.assertHolidayName(
            name,
            "2020-08-29",
            "2020-08-30",
            "2021-08-18",
            "2021-08-19",
            "2022-08-08",
            "2022-08-09",
            "2023-07-28",
            "2023-07-29",
            "2024-07-16",
            "2024-07-17",
            "2025-07-05",
            "2025-07-06",
            "2026-06-25",
            "2026-06-26",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_bank_holiday(self):
        name = "Bank Holiday"
        self.assertNoHolidayName(name)
        self.assertBankHolidayName(
            name,
            # New Year.
            "2004-01-01",
            "2005-01-01",
            "2006-01-02",
            "2007-01-03",
            "2008-01-01",
            "2009-01-01",
            "2010-01-01",
            "2011-01-01",
            "2012-01-02",
            "2013-01-01",
            "2014-01-01",
            "2015-01-01",
            "2016-01-01",
            "2017-01-02",
            "2018-01-01",
            "2019-01-01",
            "2020-01-01",
            "2021-01-01",
            "2022-01-03",
            "2023-01-02",
            "2024-01-01",
            "2025-01-01",
            "2026-01-01",
            # July 1.
            "2002-07-01",
            "2003-07-01",
            "2004-07-01",
            "2005-07-01",
            "2006-07-01",
            "2007-07-02",
            "2008-07-01",
            "2009-07-01",
            "2010-07-01",
            "2011-07-01",
            "2012-07-02",
            "2013-07-01",
            "2014-07-01",
            "2015-07-01",
            "2016-07-01",
            "2017-07-03",
            "2018-07-02",
            "2019-07-01",
            "2020-07-01",
            "2021-07-01",
            "2022-07-01",
            "2023-07-03",
            "2024-07-01",
            "2025-07-01",
            "2026-07-01",
        )
        self.assertNoBankHoliday(
            "2003-01-01",
            "2006-01-01",
            "2007-01-01",
            "2007-07-01",
            "2012-01-01",
            "2012-07-01",
            "2017-01-01",
            "2017-07-01",
            "2018-07-01",
            "2022-01-01",
            "2023-01-01",
            "2023-07-01",
        )
        self.assertBankHolidayName(name, range(2002, self.end_year))
        self.assertNoBankHolidayName(name, range(self.start_year, 2002))

    def test_zakat_deduction_bank_holiday(self):
        name = "Bank Holiday for Zakat Deduction"
        self.assertNoHolidayName(name)
        self.assertBankHolidayName(
            name,
            "2012-07-23",
            "2013-07-11",
            "2015-06-19",
            "2016-06-07",
            "2017-05-29",
            "2018-05-17",
            "2019-05-07",
            "2020-04-27",
            "2021-04-14",
            "2022-04-04",
            "2023-03-24",
            "2024-03-12",
            "2025-03-03",
            "2026-02-19",
        )
        self.assertNoBankHoliday(
            "2012-07-21",
            "2014-06-30",
            "2017-05-28",
            "2020-04-25",
            "2022-04-03",
            "2023-03-23",
            "2025-03-02",
        )
        self.assertNoBankHolidayName(name, range(self.start_year, 2002), 2014)
        # Sunday to Monday.
        self.assertBankHolidayName(f"{name} (estimated)", "2006-09-25", "2009-08-24")

    def test_bank_and_public_holidays(self):
        # Moving the bank holiday must not remove a public holiday on the original date.
        holidays = Pakistan(categories=(BANK, PUBLIC), years=2023)
        self.assertEqual(holidays["2023-07-01"], "Eid-ul-Adha")
        self.assertEqual(holidays["2023-07-03"], "Bank Holiday")

    def test_2002(self):
        self.assertHolidaysInYear(
            2002,
            ("2002-02-05", "Kashmir Solidarity Day"),
            ("2002-02-23", "Eid-ul-Adha (estimated)"),
            ("2002-02-24", "Eid-ul-Adha (estimated)"),
            ("2002-02-25", "Eid-ul-Adha (estimated)"),
            ("2002-03-23", "Pakistan Day"),
            ("2002-03-24", "Ashura (estimated)"),
            ("2002-03-25", "Ashura (estimated)"),
            ("2002-05-01", "Labour Day"),
            ("2002-05-25", "Eid Milad-un-Nabi (estimated)"),
            ("2002-08-14", "Independence Day"),
            ("2002-11-09", "Iqbal Day"),
            ("2002-12-06", "Eid-ul-Fitr (estimated)"),
            ("2002-12-07", "Eid-ul-Fitr (estimated)"),
            ("2002-12-08", "Eid-ul-Fitr (estimated)"),
            ("2002-12-25", "Quaid-e-Azam Day"),
        )

    def test_2022(self):
        self.assertHolidaysInYear(
            2022,
            ("2022-02-05", "Kashmir Solidarity Day"),
            ("2022-03-23", "Pakistan Day"),
            ("2022-05-01", "Labour Day"),
            ("2022-05-02", "Eid-ul-Fitr"),
            ("2022-05-03", "Eid-ul-Fitr"),
            ("2022-05-04", "Eid-ul-Fitr"),
            ("2022-05-05", "Eid-ul-Fitr"),
            ("2022-07-08", "Eid-ul-Adha"),
            ("2022-07-09", "Eid-ul-Adha"),
            ("2022-07-10", "Eid-ul-Adha"),
            ("2022-07-11", "Eid-ul-Adha"),
            ("2022-07-12", "Eid-ul-Adha"),
            ("2022-08-08", "Ashura"),
            ("2022-08-09", "Ashura"),
            ("2022-08-14", "Independence Day"),
            ("2022-10-09", "Eid Milad-un-Nabi"),
            ("2022-11-09", "Iqbal Day"),
            ("2022-12-25", "Quaid-e-Azam Day"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2024-01-01", "Bank Holiday"),
            ("2024-02-05", "Kashmir Solidarity Day"),
            ("2024-02-08", "General Election Day"),
            ("2024-03-12", "Bank Holiday for Zakat Deduction"),
            ("2024-03-23", "Pakistan Day"),
            ("2024-04-10", "Eid-ul-Fitr"),
            ("2024-04-11", "Eid-ul-Fitr"),
            ("2024-04-12", "Eid-ul-Fitr"),
            ("2024-05-01", "Labour Day"),
            ("2024-05-28", "Youm-e-Takbeer"),
            ("2024-06-17", "Eid-ul-Adha"),
            ("2024-06-18", "Eid-ul-Adha"),
            ("2024-06-19", "Eid-ul-Adha"),
            ("2024-07-01", "Bank Holiday"),
            ("2024-07-16", "Ashura"),
            ("2024-07-17", "Ashura"),
            ("2024-08-14", "Independence Day"),
            ("2024-09-17", "Eid Milad-un-Nabi"),
            ("2024-11-09", "Iqbal Day"),
            ("2024-12-25", "Quaid-e-Azam Day"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2024-01-01", "Bank Holiday"),
            ("2024-02-05", "Kashmir Solidarity Day"),
            ("2024-02-08", "General Election Day"),
            ("2024-03-12", "Bank Holiday for Zakat Deduction"),
            ("2024-03-23", "Pakistan Day"),
            ("2024-04-10", "Eid al-Fitr"),
            ("2024-04-11", "Eid al-Fitr"),
            ("2024-04-12", "Eid al-Fitr"),
            ("2024-05-01", "Labor Day"),
            ("2024-05-28", "Youm-e-Takbeer"),
            ("2024-06-17", "Eid al-Adha"),
            ("2024-06-18", "Eid al-Adha"),
            ("2024-06-19", "Eid al-Adha"),
            ("2024-07-01", "Bank Holiday"),
            ("2024-07-16", "Ashura"),
            ("2024-07-17", "Ashura"),
            ("2024-08-14", "Independence Day"),
            ("2024-09-17", "Prophet's Birthday"),
            ("2024-11-09", "Iqbal Day"),
            ("2024-12-25", "Quaid-e-Azam Day"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2024-01-01", "बैंक अवकाश"),
            ("2024-02-05", "कश्मीर एकजुटता दिवस"),
            ("2024-02-08", "आम चुनाव दिवस"),
            ("2024-03-12", "ज़कात कटौती के लिए बैंक अवकाश"),
            ("2024-03-23", "पाकिस्तान दिवस"),
            ("2024-04-10", "ईद-उल-फितर"),
            ("2024-04-11", "ईद-उल-फितर"),
            ("2024-04-12", "ईद-उल-फितर"),
            ("2024-05-01", "मजदूर दिवस"),
            ("2024-05-28", "यौम-ए-तकबीर"),
            ("2024-06-17", "ईद-उल-ज़ुहा"),
            ("2024-06-18", "ईद-उल-ज़ुहा"),
            ("2024-06-19", "ईद-उल-ज़ुहा"),
            ("2024-07-01", "बैंक अवकाश"),
            ("2024-07-16", "मुहर्रम"),
            ("2024-07-17", "मुहर्रम"),
            ("2024-08-14", "स्वतंत्रता दिवस"),
            ("2024-09-17", "मिलाद-उन-नबी"),
            ("2024-11-09", "इकबाल दिवस"),
            ("2024-12-25", "कायद-ए-आज़म दिवस"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2024-01-01", "بینک تعطیل"),
            ("2024-02-05", "یوم یکجہتی کشمیر"),
            ("2024-02-08", "عام انتخابات کا دن"),
            ("2024-03-12", "زکوٰۃ کی کٹوتی کے لیے بینک تعطیل"),
            ("2024-03-23", "یوم پاکستان"),
            ("2024-04-10", "عید الفطر"),
            ("2024-04-11", "عید الفطر"),
            ("2024-04-12", "عید الفطر"),
            ("2024-05-01", "یوم مزدور"),
            ("2024-05-28", "یوم تکبیر"),
            ("2024-06-17", "عید الاضحی"),
            ("2024-06-18", "عید الاضحی"),
            ("2024-06-19", "عید الاضحی"),
            ("2024-07-01", "بینک تعطیل"),
            ("2024-07-16", "عاشورہ"),
            ("2024-07-17", "عاشورہ"),
            ("2024-08-14", "یوم آزادی"),
            ("2024-09-17", "عید میلاد النبی"),
            ("2024-11-09", "یوم اقبال"),
            ("2024-12-25", "یوم قائداعظم"),
        )
