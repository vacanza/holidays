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

from holidays.financial.bulgarian_stock_exchange import BulgarianStockExchange
from tests.common import CommonFinancialTests


class TestBulgarianStockExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(BulgarianStockExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_weekend_holidays_are_not_trading_days(self):
        self.assertNoHoliday(
            "2022-01-01",
            "2023-01-01",
            "2024-03-03",
            "2025-04-19",
            "2025-04-20",
            "2025-05-24",
            "2025-09-06",
        )

        cal = BulgarianStockExchange(years=2024)
        cal["2024-06-01"] = "Custom closure"
        _ = "2025-01-01" in cal
        self.assertIn("2024-06-01", cal)

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "Нова година"),
            ("2025-03-03", "Ден на Освобождението на България от османско иго"),
            ("2025-04-18", "Велики петък"),
            ("2025-04-21", "Великден"),
            ("2025-05-01", "Ден на труда и на международната работническа солидарност"),
            ("2025-05-06", "Гергьовден, Ден на храбростта и Българската армия"),
            (
                "2025-05-26",
                "Ден на светите братя Кирил и Методий, на българската азбука, просвета и "
                "култура и на славянската книжовност (почивен ден)",
            ),
            ("2025-09-08", "Ден на Съединението (почивен ден)"),
            ("2025-09-22", "Ден на Независимостта на България"),
            ("2025-12-24", "Бъдни вечер"),
            ("2025-12-25", "Рождество Христово"),
            ("2025-12-26", "Рождество Христово"),
            ("2025-12-31", "Неприсъствен ден"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "Нова година"),
            ("2025-03-03", "Ден на Освобождението на България от османско иго"),
            ("2025-04-18", "Велики петък"),
            ("2025-04-21", "Великден"),
            ("2025-05-01", "Ден на труда и на международната работническа солидарност"),
            ("2025-05-06", "Гергьовден, Ден на храбростта и Българската армия"),
            (
                "2025-05-26",
                "Ден на светите братя Кирил и Методий, на българската азбука, просвета и "
                "култура и на славянската книжовност (почивен ден)",
            ),
            ("2025-09-08", "Ден на Съединението (почивен ден)"),
            ("2025-09-22", "Ден на Независимостта на България"),
            ("2025-12-24", "Бъдни вечер"),
            ("2025-12-25", "Рождество Христово"),
            ("2025-12-26", "Рождество Христово"),
            ("2025-12-31", "Неприсъствен ден"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "New Year's Day"),
            ("2025-03-03", "Liberation Day"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter"),
            ("2025-05-01", "Labor Day and International Workers' Solidarity Day"),
            ("2025-05-06", "Saint George's Day, Day of the Bulgarian Army"),
            (
                "2025-05-26",
                "Day of Slavonic Alphabet, Bulgarian Enlightenment and Culture (observed)",
            ),
            ("2025-09-08", "Unification Day (observed)"),
            ("2025-09-22", "Independence Day"),
            ("2025-12-24", "Christmas Eve"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Christmas Day"),
            ("2025-12-31", "Non-working day"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2025-01-01", "Новий рік"),
            ("2025-03-03", "День визволення Болгарії від османського іга"),
            ("2025-04-18", "Страсна пʼятниця"),
            ("2025-04-21", "Великдень"),
            ("2025-05-01", "День праці та міжнародної солідарності трудящих"),
            ("2025-05-06", "День Святого Георгія та День хоробрості і болгарської армії"),
            (
                "2025-05-26",
                "День святих братів Кирила і Мефодія, болгарської писемності, освіти і культури "
                "та словʼянської літератури (вихідний)",
            ),
            ("2025-09-08", "День обʼєднання (вихідний)"),
            ("2025-09-22", "День незалежності Болгарії"),
            ("2025-12-24", "Святий вечір"),
            ("2025-12-25", "Різдво Христове"),
            ("2025-12-26", "Різдво Христове"),
            ("2025-12-31", "Неробочий день"),
        )
