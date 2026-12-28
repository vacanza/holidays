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

from holidays.financial.bucharest_stock_exchange import BucharestStockExchange
from tests.common import CommonFinancialTests


class TestBucharestStockExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(BucharestStockExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_christmas_eve(self):
        name = "Ajunul Crăciunului"
        years_absent = {2016, 2017, 2022, 2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertHolidayName(
            name, (f"{year}-12-24" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent)

    def test_new_years_eve(self):
        name = "Ajunul Anului Nou"
        years_absent = {2016, 2017, 2022, 2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertHolidayName(
            name, (f"{year}-12-31" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent)

    def test_weekend_holidays_are_not_trading_days(self):
        self.assertNoHoliday(
            "2022-01-01",
            "2022-01-02",
            "2022-12-24",
            "2022-12-25",
            "2022-12-31",
            "2023-01-01",
            "2023-12-24",
            "2023-12-31",
            "2025-04-20",
            "2025-06-08",
        )

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "Anul Nou"),
            ("2025-01-02", "Anul Nou"),
            ("2025-01-06", "Botezul Domnului - Boboteaza"),
            ("2025-01-07", "Soborul Sfântului Proroc Ioan Botezătorul"),
            ("2025-01-24", "Ziua Unirii Principatelor Române"),
            ("2025-04-18", "Vinerea Mare"),
            ("2025-04-21", "Paștele"),
            ("2025-05-01", "Ziua Muncii"),
            ("2025-06-09", "Rusaliile"),
            ("2025-08-15", "Adormirea Maicii Domnului"),
            ("2025-12-01", "Ziua Națională a României"),
            ("2025-12-24", "Ajunul Crăciunului"),
            ("2025-12-25", "Crăciunul"),
            ("2025-12-26", "Crăciunul"),
            ("2025-12-31", "Ajunul Anului Nou"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "Anul Nou"),
            ("2025-01-02", "Anul Nou"),
            ("2025-01-06", "Botezul Domnului - Boboteaza"),
            ("2025-01-07", "Soborul Sfântului Proroc Ioan Botezătorul"),
            ("2025-01-24", "Ziua Unirii Principatelor Române"),
            ("2025-04-18", "Vinerea Mare"),
            ("2025-04-21", "Paștele"),
            ("2025-05-01", "Ziua Muncii"),
            ("2025-06-09", "Rusaliile"),
            ("2025-08-15", "Adormirea Maicii Domnului"),
            ("2025-12-01", "Ziua Națională a României"),
            ("2025-12-24", "Ajunul Crăciunului"),
            ("2025-12-25", "Crăciunul"),
            ("2025-12-26", "Crăciunul"),
            ("2025-12-31", "Ajunul Anului Nou"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "New Year's Day"),
            ("2025-01-02", "New Year's Day"),
            ("2025-01-06", "Epiphany"),
            ("2025-01-07", "Saint John the Baptist"),
            ("2025-01-24", "Unification of the Romanian Principalities Day"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter"),
            ("2025-05-01", "Labor Day"),
            ("2025-06-09", "Pentecost"),
            ("2025-08-15", "Dormition of the Mother of God"),
            ("2025-12-01", "National Day"),
            ("2025-12-24", "Christmas Eve"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Christmas Day"),
            ("2025-12-31", "New Year's Eve"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2025-01-01", "Новий рік"),
            ("2025-01-02", "Новий рік"),
            ("2025-01-06", "Богоявлення"),
            ("2025-01-07", "День Івана Хрестителя"),
            ("2025-01-24", "День обʼєднання Дунайських князівств"),
            ("2025-04-18", "Страсна пʼятниця"),
            ("2025-04-21", "Великдень"),
            ("2025-05-01", "День праці"),
            ("2025-06-09", "Пʼятидесятниця"),
            ("2025-08-15", "Успіння Пресвятої Богородиці"),
            ("2025-12-01", "Національний день Румунії"),
            ("2025-12-24", "Святвечір"),
            ("2025-12-25", "Різдво Христове"),
            ("2025-12-26", "Різдво Христове"),
            ("2025-12-31", "Переддень Нового року"),
        )
