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

from datetime import date, timedelta
from unittest import TestCase

from holidays.financial.shanghai_futures_exchange import ShanghaiFuturesExchange
from tests.common import CommonFinancialTests


class TestShanghaiFuturesExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(ShanghaiFuturesExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_trading_days(self):
        # Number of days with SHFE trades, counted from daily contract data.
        trading_days = {
            2003: 241,
            2004: 243,
            2005: 242,
            2006: 243,
            2007: 242,
            2008: 246,
            2009: 244,
            2010: 242,
            2011: 244,
            2012: 243,
            2013: 238,
            2014: 245,
            2015: 244,
            2016: 244,
            2017: 244,
            2018: 243,
            2019: 244,
            2020: 243,
            2021: 243,
            2022: 242,
            2023: 242,
            2024: 242,
            2025: 243,
        }
        for year, expected in trading_days.items():
            dt = date(year, 1, 1)
            actual = 0
            while dt.year == year:
                actual += self.holidays.is_working_day(dt)
                dt += timedelta(days=1)
            self.assertEqual(actual, expected, year)

    def test_special_holidays(self):
        # Closures announced by SHFE that the Shanghai Stock Exchange calendar does not include.
        self.assertHoliday(
            "2003-01-30",
            "2003-01-31",
            "2003-05-08",
            "2003-05-09",
            "2004-01-19",
            "2004-01-20",
            "2004-01-21",
            "2005-02-07",
            "2005-02-08",
        )
        self.assertNoHoliday(
            "2003-01-29",
            "2003-05-12",
            "2004-01-16",
            "2004-01-29",
            "2005-02-04",
            "2005-02-16",
        )

    def test_2027(self):
        # Weekday closures announced by SHFE for 2027.
        self.assertHoliday(
            "2027-01-01",
            "2027-02-05",
            "2027-02-08",
            "2027-02-09",
            "2027-02-10",
            "2027-02-11",
            "2027-02-12",
            "2027-04-05",
            "2027-05-03",
            "2027-05-04",
            "2027-05-05",
            "2027-06-09",
            "2027-09-15",
            "2027-10-01",
            "2027-10-04",
            "2027-10-05",
            "2027-10-06",
            "2027-10-07",
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2024-01-01", "元旦"),
            ("2024-02-09", "农历除夕"),
            ("2024-02-10", "春节"),
            ("2024-02-11", "春节"),
            ("2024-02-12", "春节"),
            ("2024-02-13", "春节（补假）"),
            ("2024-02-14", "春节（补假）"),
            ("2024-02-15", "休息日（由 2024-02-04 调休）"),
            ("2024-02-16", "休息日（由 2024-02-18 调休）"),
            ("2024-04-04", "清明节"),
            ("2024-04-05", "休息日（由 2024-04-07 调休）"),
            ("2024-05-01", "劳动节"),
            ("2024-05-02", "休息日（由 2024-04-28 调休）"),
            ("2024-05-03", "休息日（由 2024-05-11 调休）"),
            ("2024-06-10", "端午节"),
            ("2024-09-16", "休息日（由 2024-09-14 调休）"),
            ("2024-09-17", "中秋节"),
            ("2024-10-01", "国庆节"),
            ("2024-10-02", "国庆节"),
            ("2024-10-03", "国庆节"),
            ("2024-10-04", "休息日（由 2024-09-29 调休）"),
            ("2024-10-07", "休息日（由 2024-10-12 调休）"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2024-01-01", "New Year's Day"),
            ("2024-02-09", "Chinese New Year's Eve"),
            ("2024-02-10", "Chinese New Year (Spring Festival)"),
            ("2024-02-11", "Chinese New Year (Spring Festival)"),
            ("2024-02-12", "Chinese New Year (Spring Festival)"),
            ("2024-02-13", "Chinese New Year (Spring Festival) (observed)"),
            ("2024-02-14", "Chinese New Year (Spring Festival) (observed)"),
            ("2024-02-15", "Day off (substituted from 02/04/2024)"),
            ("2024-02-16", "Day off (substituted from 02/18/2024)"),
            ("2024-04-04", "Tomb-Sweeping Day"),
            ("2024-04-05", "Day off (substituted from 04/07/2024)"),
            ("2024-05-01", "Labor Day"),
            ("2024-05-02", "Day off (substituted from 04/28/2024)"),
            ("2024-05-03", "Day off (substituted from 05/11/2024)"),
            ("2024-06-10", "Dragon Boat Festival"),
            ("2024-09-16", "Day off (substituted from 09/14/2024)"),
            ("2024-09-17", "Mid-Autumn Festival"),
            ("2024-10-01", "National Day"),
            ("2024-10-02", "National Day"),
            ("2024-10-03", "National Day"),
            ("2024-10-04", "Day off (substituted from 09/29/2024)"),
            ("2024-10-07", "Day off (substituted from 10/12/2024)"),
        )

    def test_l10n_ko(self):
        self.assertLocalizedHolidays(
            "ko",
            ("2024-01-01", "새해 첫날"),
            ("2024-02-09", "춘절 전날"),
            ("2024-02-10", "춘절"),
            ("2024-02-11", "춘절"),
            ("2024-02-12", "춘절"),
            ("2024-02-13", "춘절 대체 휴일"),
            ("2024-02-14", "춘절 대체 휴일"),
            ("2024-02-15", "휴무일 (2024-02-04 대체 근무)"),
            ("2024-02-16", "휴무일 (2024-02-18 대체 근무)"),
            ("2024-04-04", "청명절"),
            ("2024-04-05", "휴무일 (2024-04-07 대체 근무)"),
            ("2024-05-01", "노동절"),
            ("2024-05-02", "휴무일 (2024-04-28 대체 근무)"),
            ("2024-05-03", "휴무일 (2024-05-11 대체 근무)"),
            ("2024-06-10", "단오절"),
            ("2024-09-16", "휴무일 (2024-09-14 대체 근무)"),
            ("2024-09-17", "중추절"),
            ("2024-10-01", "국경절"),
            ("2024-10-02", "국경절"),
            ("2024-10-03", "국경절"),
            ("2024-10-04", "휴무일 (2024-09-29 대체 근무)"),
            ("2024-10-07", "휴무일 (2024-10-12 대체 근무)"),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2024-01-01", "วันปีใหม่สากล"),
            ("2024-02-09", "วันก่อนวันตรุษจีน"),
            ("2024-02-10", "วันตรุษจีน"),
            ("2024-02-11", "วันตรุษจีน"),
            ("2024-02-12", "วันตรุษจีน"),
            ("2024-02-13", "ชดเชยวันตรุษจีน"),
            ("2024-02-14", "ชดเชยวันตรุษจีน"),
            ("2024-02-15", "วันหยุด (แทน 04/02/2024)"),
            ("2024-02-16", "วันหยุด (แทน 18/02/2024)"),
            ("2024-04-04", "วันเช็งเม้ง"),
            ("2024-04-05", "วันหยุด (แทน 07/04/2024)"),
            ("2024-05-01", "วันแรงงาน"),
            ("2024-05-02", "วันหยุด (แทน 28/04/2024)"),
            ("2024-05-03", "วันหยุด (แทน 11/05/2024)"),
            ("2024-06-10", "วันไหว้บ๊ะจ่าง"),
            ("2024-09-16", "วันหยุด (แทน 14/09/2024)"),
            ("2024-09-17", "วันไหว้พระจันทร์"),
            ("2024-10-01", "วันชาติจีน"),
            ("2024-10-02", "วันชาติจีน"),
            ("2024-10-03", "วันชาติจีน"),
            ("2024-10-04", "วันหยุด (แทน 29/09/2024)"),
            ("2024-10-07", "วันหยุด (แทน 12/10/2024)"),
        )

    def test_l10n_zh_tw(self):
        self.assertLocalizedHolidays(
            "zh_TW",
            ("2024-01-01", "元旦"),
            ("2024-02-09", "農曆除夕"),
            ("2024-02-10", "春節"),
            ("2024-02-11", "春節"),
            ("2024-02-12", "春節"),
            ("2024-02-13", "春節（補假）"),
            ("2024-02-14", "春節（補假）"),
            ("2024-02-15", "放假日（2024-02-04 補班）"),
            ("2024-02-16", "放假日（2024-02-18 補班）"),
            ("2024-04-04", "清明節"),
            ("2024-04-05", "放假日（2024-04-07 補班）"),
            ("2024-05-01", "勞動節"),
            ("2024-05-02", "放假日（2024-04-28 補班）"),
            ("2024-05-03", "放假日（2024-05-11 補班）"),
            ("2024-06-10", "端午節"),
            ("2024-09-16", "放假日（2024-09-14 補班）"),
            ("2024-09-17", "中秋節"),
            ("2024-10-01", "國慶節"),
            ("2024-10-02", "國慶節"),
            ("2024-10-03", "國慶節"),
            ("2024-10-04", "放假日（2024-09-29 補班）"),
            ("2024-10-07", "放假日（2024-10-12 補班）"),
        )
