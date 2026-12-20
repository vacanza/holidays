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

from holidays.financial.nasdaq_stockholm import NasdaqStockholm
from tests.common import CommonFinancialTests


class TestNasdaqStockholm(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(NasdaqStockholm)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_day_before_ascension_day(self):
        name = "Dag före Kristi himmelsfärdsdag (marknaderna stänger kl. 13.00 CET)"
        self.assertNoHolidayName(name)
        self.assertHalfDayHolidayName(
            name,
            "2024-05-08",
            "2025-05-28",
            "2026-05-13",
            "2027-05-05",
        )
        self.assertHalfDayHolidayName(name, self.full_range)

    def test_2024(self):
        self.assertHolidaysInYear(
            2024,
            ("2024-01-01", "Nyårsdagen"),
            ("2024-03-29", "Långfredagen"),
            ("2024-04-01", "Annandag påsk"),
            ("2024-05-01", "Första maj"),
            ("2024-05-09", "Kristi himmelsfärdsdag"),
            ("2024-06-06", "Nationaldagen"),
            ("2024-06-21", "Midsommarafton"),
            ("2024-12-24", "Julafton"),
            ("2024-12-25", "Juldagen"),
            ("2024-12-26", "Annandag jul"),
            ("2024-12-31", "Nyårsafton"),
        )

    def test_half_day_2024(self):
        self.assertHalfDayHolidaysInYear(
            2024,
            ("2024-01-05", "Trettondagsafton (marknaderna stänger kl. 13.00 CET)"),
            ("2024-03-28", "Skärtorsdagen (marknaderna stänger kl. 13.00 CET)"),
            ("2024-04-30", "Valborgsmässoafton (marknaderna stänger kl. 13.00 CET)"),
            ("2024-05-08", "Dag före Kristi himmelsfärdsdag (marknaderna stänger kl. 13.00 CET)"),
            ("2024-11-01", "Allahelgonsafton (marknaderna stänger kl. 13.00 CET)"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "Nyårsdagen"),
            ("2025-01-06", "Trettondedag jul"),
            ("2025-04-17", "Skärtorsdagen (marknaderna stänger kl. 13.00 CET)"),
            ("2025-04-18", "Långfredagen"),
            ("2025-04-21", "Annandag påsk"),
            ("2025-04-30", "Valborgsmässoafton (marknaderna stänger kl. 13.00 CET)"),
            ("2025-05-01", "Första maj"),
            ("2025-05-28", "Dag före Kristi himmelsfärdsdag (marknaderna stänger kl. 13.00 CET)"),
            ("2025-05-29", "Kristi himmelsfärdsdag"),
            ("2025-06-06", "Nationaldagen"),
            ("2025-06-20", "Midsommarafton"),
            ("2025-10-31", "Allahelgonsafton (marknaderna stänger kl. 13.00 CET)"),
            ("2025-12-24", "Julafton"),
            ("2025-12-25", "Juldagen"),
            ("2025-12-26", "Annandag jul"),
            ("2025-12-31", "Nyårsafton"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "New Year's Day"),
            ("2025-01-06", "Epiphany"),
            ("2025-04-17", "Maundy Thursday (markets close at 13:00 CET)"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter Monday"),
            ("2025-04-30", "Walpurgis Night (markets close at 13:00 CET)"),
            ("2025-05-01", "May Day"),
            ("2025-05-28", "Day before Ascension Day (markets close at 13:00 CET)"),
            ("2025-05-29", "Ascension Day"),
            ("2025-06-06", "National Day"),
            ("2025-06-20", "Midsummer Eve"),
            ("2025-10-31", "All Saints' Eve (markets close at 13:00 CET)"),
            ("2025-12-24", "Christmas Eve"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Second Day of Christmas"),
            ("2025-12-31", "New Year's Eve"),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2025-01-01", "วันขึ้นปีใหม่"),
            ("2025-01-06", "วันสมโภชพระคริสต์แสดงองค์"),
            ("2025-04-17", "วันพฤหัสศักดิ์สิทธิ์ (ตลาดปิดเวลา 13:00 น. CET)"),
            ("2025-04-18", "วันศุกร์ประเสริฐ"),
            ("2025-04-21", "วันจันทร์อีสเตอร์"),
            ("2025-04-30", "คืนวัลเพอร์กิส (ตลาดปิดเวลา 13:00 น. CET)"),
            ("2025-05-01", "วันเมย์เดย์ (วันแรงงาน)"),
            ("2025-05-28", "วันก่อนวันสมโภชพระเยซูเจ้าเสด็จขึ้นสวรรค์ (ตลาดปิดเวลา 13:00 น. CET)"),
            ("2025-05-29", "วันสมโภชพระเยซูเจ้าเสด็จขึ้นสวรรค์"),
            ("2025-06-06", "วันชาติสวีเดน"),
            ("2025-06-20", "วันก่อนวันกลางฤดูร้อน"),
            ("2025-10-31", "วันก่อนวันสมโภชนักบุญทั้งหลาย (ตลาดปิดเวลา 13:00 น. CET)"),
            ("2025-12-24", "วันคริสต์มาสอีฟ"),
            ("2025-12-25", "วันคริสต์มาส"),
            ("2025-12-26", "วันคริสต์มาสวันที่สอง"),
            ("2025-12-31", "วันสิ้นปี"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2025-01-01", "Новий рік"),
            ("2025-01-06", "Богоявлення"),
            ("2025-04-17", "Великий четвер (закриття ринків о 13:00 CET)"),
            ("2025-04-18", "Страсна пʼятниця"),
            ("2025-04-21", "Великодній понеділок"),
            ("2025-04-30", "Вальпургієва ніч (закриття ринків о 13:00 CET)"),
            ("2025-05-01", "Перше травня"),
            ("2025-05-28", "Переддень Вознесіння Господнього (закриття ринків о 13:00 CET)"),
            ("2025-05-29", "Вознесіння Господнє"),
            ("2025-06-06", "Національний день"),
            ("2025-06-20", "Переддень літнього сонцестояння"),
            ("2025-10-31", "Переддень Дня усіх святих (закриття ринків о 13:00 CET)"),
            ("2025-12-24", "Святий вечір"),
            ("2025-12-25", "Різдво Христове"),
            ("2025-12-26", "Другий день Різдва"),
            ("2025-12-31", "Переддень Нового року"),
        )
