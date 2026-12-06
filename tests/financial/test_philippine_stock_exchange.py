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

from holidays.financial.philippine_stock_exchange import PhilippineStockExchange
from tests.common import CommonFinancialTests


class TestPhilippineStockExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(PhilippineStockExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_covid_19_trading_suspension(self):
        name = "COVID-19 Trading Suspension"
        self.assertHolidayName(name, "2020-03-17", "2020-03-18")
        self.assertNoHolidayName(name, range(2021, self.end_year))
        # Trading resumed the next day on shortened hours.
        self.assertNoHoliday("2020-03-19")

    def test_covid_19_trading_suspension_l10n(self):
        fil_holidays = self.test_class(years=2020, language="fil")
        self.assertEqual(
            fil_holidays.get("2020-03-17"), "Pagsuspinde ng Trading dahil sa COVID-19"
        )
        self.assertEqual(
            fil_holidays.get("2020-03-18"), "Pagsuspinde ng Trading dahil sa COVID-19"
        )
        th_holidays = self.test_class(years=2020, language="th")
        self.assertEqual(th_holidays.get("2020-03-17"), "การระงับการซื้อขายเนื่องจากโควิด-19")
        self.assertEqual(th_holidays.get("2020-03-18"), "การระงับการซื้อขายเนื่องจากโควิด-19")

    def test_taal_volcano_trading_suspension(self):
        # Trading suspended by the Taal Volcano eruption on 13 Jan 2020.
        self.assertHolidayName("Taal Volcano Trading Suspension", "2020-01-13")
        self.assertNoHolidayName("Taal Volcano Trading Suspension", range(2021, self.end_year))

    def test_technical_halt_trading_suspension(self):
        # Trading cancelled due to technical problems on 4 Jan 2022.
        self.assertHolidayName("Technical Halt Trading Suspension", "2022-01-04")
        self.assertNoHolidayName("Technical Halt Trading Suspension", range(2023, self.end_year))

    def test_typhoon_trading_suspensions(self):
        # Trading suspended by Typhoon Ulysses (Vamco) on 12 Nov 2020,
        # Super Typhoon Karding (Noru) on 26 Sep 2022, and Super Typhoon
        # Carina (Gaemi) on 24 Jul 2024.
        self.assertHolidayName("Typhoon Ulysses Trading Suspension", "2020-11-12")
        self.assertHolidayName("Typhoon Karding Trading Suspension", "2022-09-26")
        self.assertHolidayName("Typhoon Carina Trading Suspension", "2024-07-24")

    def test_half_day_2021(self):
        self.assertHalfDayHolidaysInYear(
            2021,
            ("2021-12-24", "Christmas Eve (markets close early)"),
            ("2021-12-31", "Last Day of the Year (markets close early)"),
        )

    def test_estimated_eid_on_independence_day(self):
        # Estimated Eid'l Adha falls on Independence Day in 2057: both
        # names stay on the date, the Eid one marked as estimated.
        holidays_2057 = PhilippineStockExchange(years=2057)
        self.assertEqual(holidays_2057["2057-06-12"], "Eid'l Adha (estimated); Independence Day")

    def test_edsa_people_power_revolution_anniversary(self):
        # A special working day: the market stays open.
        self.assertNoHoliday("2025-02-25", "2026-02-25", "2027-02-25")

    def test_eid_dates_2027_estimated(self):
        # Eid'l Fitr and Eid'l Adha for 2027 are not yet proclaimed, so the
        # estimated dates are listed with the estimated label, following
        # the library's convention. The Adha date falls on a Sunday, so it
        # is not a closure.
        self.assertHolidayName("Eid'l Fitr (estimated)", "2027-03-09")
        self.assertNoHoliday("2027-05-16")

    def test_2020(self):
        self.assertHolidaysInYear(
            2020,
            ("2020-01-01", "New Year's Day"),
            ("2020-01-13", "Taal Volcano Trading Suspension"),
            ("2020-02-25", "EDSA People Power Revolution Anniversary"),
            ("2020-03-17", "COVID-19 Trading Suspension"),
            ("2020-03-18", "COVID-19 Trading Suspension"),
            ("2020-04-09", "Araw ng Kagitingan; Maundy Thursday"),
            ("2020-04-10", "Good Friday"),
            ("2020-05-01", "Labor Day"),
            ("2020-05-25", "Eid'l Fitr"),
            ("2020-06-12", "Independence Day"),
            ("2020-07-31", "Eid'l Adha"),
            ("2020-08-21", "Ninoy Aquino Day"),
            ("2020-08-31", "National Heroes Day"),
            ("2020-11-02", "Additional special (non-working) day"),
            ("2020-11-12", "Typhoon Ulysses Trading Suspension"),
            ("2020-11-30", "Bonifacio Day"),
            ("2020-12-08", "Feast of the Immaculate Conception of Mary"),
            ("2020-12-24", "Additional special (non-working) day"),
            ("2020-12-25", "Christmas Day"),
            ("2020-12-30", "Rizal Day"),
            ("2020-12-31", "Last Day of the Year"),
        )

    def test_2022(self):
        self.assertHolidaysInYear(
            2022,
            ("2022-01-04", "Technical Halt Trading Suspension"),
            ("2022-02-01", "Chinese New Year"),
            ("2022-02-25", "EDSA People Power Revolution Anniversary"),
            ("2022-04-14", "Maundy Thursday"),
            ("2022-04-15", "Good Friday"),
            ("2022-05-03", "Eid'l Fitr"),
            ("2022-05-09", "Elections special (non-working) day"),
            ("2022-08-29", "National Heroes Day"),
            ("2022-09-26", "Typhoon Karding Trading Suspension"),
            ("2022-10-31", "Additional special (non-working) day"),
            ("2022-11-01", "All Saints' Day"),
            ("2022-11-30", "Bonifacio Day"),
            ("2022-12-08", "Feast of the Immaculate Conception of Mary"),
            ("2022-12-30", "Rizal Day"),
        )

    def test_2024(self):
        self.assertHolidaysInYear(
            2024,
            ("2024-01-01", "New Year's Day"),
            ("2024-02-09", "Additional special (non-working) day"),
            ("2024-03-28", "Maundy Thursday"),
            ("2024-03-29", "Good Friday"),
            ("2024-04-09", "Araw ng Kagitingan"),
            ("2024-04-10", "Eid'l Fitr"),
            ("2024-05-01", "Labor Day"),
            ("2024-06-12", "Independence Day"),
            ("2024-06-17", "Eid'l Adha"),
            ("2024-07-24", "Typhoon Carina Trading Suspension"),
            ("2024-08-23", "Ninoy Aquino Day"),
            ("2024-08-26", "National Heroes Day"),
            ("2024-11-01", "All Saints' Day"),
            ("2024-12-24", "Additional special (non-working) day"),
            ("2024-12-25", "Christmas Day"),
            ("2024-12-30", "Rizal Day"),
            ("2024-12-31", "Last Day of the Year"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "New Year's Day"),
            ("2026-02-17", "Chinese New Year"),
            ("2026-03-20", "Eid'l Fitr"),
            ("2026-04-02", "Maundy Thursday"),
            ("2026-04-03", "Good Friday"),
            ("2026-04-09", "Araw ng Kagitingan"),
            ("2026-05-01", "Labor Day"),
            ("2026-05-27", "Eid'l Adha"),
            ("2026-06-12", "Independence Day"),
            ("2026-08-21", "Ninoy Aquino Day"),
            ("2026-08-31", "National Heroes Day"),
            ("2026-11-02", "All Souls' Day"),
            ("2026-11-30", "Bonifacio Day"),
            ("2026-12-08", "Feast of the Immaculate Conception of Mary"),
            ("2026-12-24", "Christmas Eve"),
            ("2026-12-25", "Christmas Day"),
            ("2026-12-30", "Rizal Day"),
            ("2026-12-31", "Last Day of the Year"),
        )

    def test_2027(self):
        self.assertHolidaysInYear(
            2027,
            ("2027-01-01", "New Year's Day"),
            ("2027-03-09", "Eid'l Fitr (estimated)"),
            ("2027-03-25", "Maundy Thursday"),
            ("2027-03-26", "Good Friday"),
            ("2027-04-09", "Araw ng Kagitingan"),
            ("2027-08-30", "National Heroes Day"),
            ("2027-11-01", "All Saints' Day"),
            ("2027-11-02", "All Souls' Day"),
            ("2027-11-30", "Bonifacio Day"),
            ("2027-12-08", "Feast of the Immaculate Conception of Mary"),
            ("2027-12-24", "Christmas Eve"),
            ("2027-12-30", "Rizal Day"),
            ("2027-12-31", "Last Day of the Year"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "New Year's Day"),
            ("2025-01-29", "Chinese New Year"),
            ("2025-04-01", "Eid'l Fitr"),
            ("2025-04-09", "Araw ng Kagitingan"),
            ("2025-04-17", "Maundy Thursday"),
            ("2025-04-18", "Good Friday"),
            ("2025-05-01", "Labor Day"),
            ("2025-05-12", "Elections special (non-working) day"),
            ("2025-06-06", "Eid'l Adha"),
            ("2025-06-12", "Independence Day"),
            ("2025-08-21", "Ninoy Aquino Day"),
            ("2025-08-25", "National Heroes Day"),
            ("2025-10-31", "All Saints' Day Eve"),
            ("2025-12-08", "Feast of the Immaculate Conception of Mary"),
            ("2025-12-24", "Christmas Eve"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-30", "Rizal Day"),
            ("2025-12-31", "Last Day of the Year"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "New Year's Day"),
            ("2025-01-29", "Chinese New Year"),
            ("2025-04-01", "Eid al-Fitr"),
            ("2025-04-09", "Day of Valor"),
            ("2025-04-17", "Maundy Thursday"),
            ("2025-04-18", "Good Friday"),
            ("2025-05-01", "Labor Day"),
            ("2025-05-12", "Elections special (non-working) day"),
            ("2025-06-06", "Eid al-Adha"),
            ("2025-06-12", "Independence Day"),
            ("2025-08-21", "Ninoy Aquino Day"),
            ("2025-08-25", "National Heroes Day"),
            ("2025-10-31", "All Saints' Eve"),
            ("2025-12-08", "Immaculate Conception"),
            ("2025-12-24", "Christmas Eve"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-30", "Rizal Day"),
            ("2025-12-31", "New Year's Eve"),
        )

    def test_l10n_fil(self):
        self.assertLocalizedHolidays(
            "fil",
            ("2025-01-01", "Bagong Taon"),
            ("2025-01-29", "Bagong Taon ng mga Tsino"),
            ("2025-04-01", "Eid al-Fitr"),
            ("2025-04-09", "Araw ng Kagitingan"),
            ("2025-04-17", "Huwebes Santo"),
            ("2025-04-18", "Biyernes Santo"),
            ("2025-05-01", "Araw ng Paggawa"),
            ("2025-05-12", "Araw ng Halalan (Walang Trabajo)"),
            ("2025-06-06", "Eid al-Adha"),
            ("2025-06-12", "Araw ng Kalayaan"),
            ("2025-08-21", "Araw ng Kabayanihan ni Ninoy Aquino"),
            ("2025-08-25", "Araw ng mga Bayani"),
            ("2025-10-31", "Bisperas ng Araw ng mga Santo"),
            (
                "2025-12-08",
                "Dakilang Kapistahan ng Kalinis-linisang Paglilihi sa Mahal na Birheng Maria",
            ),
            ("2025-12-24", "Bisperas ng Pasko"),
            ("2025-12-25", "Pasko"),
            ("2025-12-30", "Araw ng Kabayanihan ni Rizal"),
            ("2025-12-31", "Bisperas ng Bagong Taon"),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2025-01-01", "วันขึ้นปีใหม่"),
            ("2025-01-29", "วันตรุษจีน"),
            ("2025-04-01", "วันอีฎิ้ลฟิตริ"),
            ("2025-04-09", "วันแห่งความกล้าหาญ"),
            ("2025-04-17", "วันพฤหัสบดีศักดิ์สิทธิ์"),
            ("2025-04-18", "วันศุกร์ประเสริฐ"),
            ("2025-05-01", "วันแรงงาน"),
            ("2025-05-12", "วันหยุดพิเศษ (เลือกตั้ง)"),
            ("2025-06-06", "วันอีดิ้ลอัฎฮา"),
            ("2025-06-12", "วันประกาศเอกราชสาธารณรัฐฟิลิปปินส์"),
            ("2025-08-21", "วันนินอย อากีโน"),
            ("2025-08-25", "วันวีรบุรุษแห่งชาติ"),
            ("2025-10-31", "วันก่อนวันสมโภชนักบุญทั้งหลาย"),
            ("2025-12-08", "วันสมโภชแม่พระผู้ปฏิสนธินิรมล"),
            ("2025-12-24", "วันคริสต์มาสอีฟ"),
            ("2025-12-25", "วันคริสต์มาส"),
            ("2025-12-30", "วันรีซัล"),
            ("2025-12-31", "วันสิ้นปี"),
        )
