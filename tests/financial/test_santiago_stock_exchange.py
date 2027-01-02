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

from holidays.financial.santiago_stock_exchange import SantiagoStockExchange
from tests.common import CommonFinancialTests


class TestSantiagoStockExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(SantiagoStockExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_bank_holiday(self):
        name = "Feriado bancario"
        years_absent = {2017, 2022, 2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertHolidayName(
            name, (f"{year}-12-31" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent)

    def test_holy_thursday(self):
        name = "Jueves Santo (cierre a las 13:00 CLT)"
        self.assertHalfDayHolidayName(
            name,
            "2024-03-28",
            "2025-04-17",
            "2026-04-02",
        )
        self.assertHalfDayHolidayName(name, self.full_range)

    def test_independence_day_eve(self):
        name = "Víspera de Fiestas Patrias (cierre a las 13:00 CLT)"
        self.assertHalfDayHolidayName(
            name,
            "2024-09-17",
            "2025-09-17",
            "2026-09-17",
        )
        self.assertNoHalfDayHolidayName(name, 2018, 2021, 2022, 2023, 2027, 2028)

    def test_christmas_eve(self):
        name = "Víspera de Navidad (cierre a las 13:00 CLT)"
        years_absent = {2017, 2022, 2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertHalfDayHolidayName(
            name, (f"{year}-12-24" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHalfDayHolidayName(name, years_absent)

    def test_weekend_holidays_are_not_trading_days(self):
        self.assertNoHoliday(
            "2022-01-01",
            "2022-12-31",
            "2023-01-01",
            "2023-12-31",
        )
        self.assertNoHalfDayHoliday(
            "2022-12-24",
            "2023-12-24",
        )

    def test_no_regional_holidays_and_preserved_custom_dates(self):
        self.assertNoHoliday("2024-06-07", "2024-08-20")
        for subdiv in ("AP", "NB"):
            with self.assertRaises(NotImplementedError):
                SantiagoStockExchange(years=2024, subdiv=subdiv)

        no_observed = SantiagoStockExchange(
            years=2025, observed=False, categories=SantiagoStockExchange.supported_categories
        )
        self.assertEqual(no_observed.get("2025-09-17"), "Fiestas Patrias")

        cal = SantiagoStockExchange(years=2024)
        cal["2024-06-01"] = "Custom closure"
        _ = "2025-01-01" in cal
        self.assertIn("2024-06-01", cal)

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "Año Nuevo"),
            ("2025-04-18", "Viernes Santo"),
            ("2025-05-01", "Día Nacional del Trabajo"),
            ("2025-05-21", "Día de las Glorias Navales"),
            ("2025-06-20", "Día Nacional de los Pueblos Indígenas"),
            ("2025-07-16", "Virgen del Carmen"),
            ("2025-08-15", "Asunción de la Virgen"),
            ("2025-09-18", "Día de la Independencia"),
            ("2025-09-19", "Día de las Glorias del Ejército"),
            ("2025-10-31", "Día Nacional de las Iglesias Evangélicas y Protestantes"),
            ("2025-12-08", "La Inmaculada Concepción"),
            ("2025-12-25", "Navidad"),
            ("2025-12-31", "Feriado bancario"),
        )
        self.assertHalfDayHolidaysInYear(
            2025,
            ("2025-04-17", "Jueves Santo (cierre a las 13:00 CLT)"),
            ("2025-09-17", "Víspera de Fiestas Patrias (cierre a las 13:00 CLT)"),
            ("2025-12-24", "Víspera de Navidad (cierre a las 13:00 CLT)"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "Año Nuevo"),
            ("2025-04-17", "Jueves Santo (cierre a las 13:00 CLT)"),
            ("2025-04-18", "Viernes Santo"),
            ("2025-05-01", "Día Nacional del Trabajo"),
            ("2025-05-21", "Día de las Glorias Navales"),
            ("2025-06-20", "Día Nacional de los Pueblos Indígenas"),
            ("2025-07-16", "Virgen del Carmen"),
            ("2025-08-15", "Asunción de la Virgen"),
            ("2025-09-17", "Víspera de Fiestas Patrias (cierre a las 13:00 CLT)"),
            ("2025-09-18", "Día de la Independencia"),
            ("2025-09-19", "Día de las Glorias del Ejército"),
            ("2025-10-31", "Día Nacional de las Iglesias Evangélicas y Protestantes"),
            ("2025-12-08", "La Inmaculada Concepción"),
            ("2025-12-24", "Víspera de Navidad (cierre a las 13:00 CLT)"),
            ("2025-12-25", "Navidad"),
            ("2025-12-31", "Feriado bancario"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "New Year's Day"),
            ("2025-04-17", "Holy Thursday (early close at 1:00 PM CLT)"),
            ("2025-04-18", "Good Friday"),
            ("2025-05-01", "Labor Day"),
            ("2025-05-21", "Navy Day"),
            ("2025-06-20", "National Indigenous Peoples Day"),
            ("2025-07-16", "Our Lady of Mount Carmel"),
            ("2025-08-15", "Assumption Day"),
            ("2025-09-17", "Independence Day Eve (early close at 1:00 PM CLT)"),
            ("2025-09-18", "Independence Day"),
            ("2025-09-19", "Army Day"),
            ("2025-10-31", "Reformation Day"),
            ("2025-12-08", "Immaculate Conception"),
            ("2025-12-24", "Christmas Eve (early close at 1:00 PM CLT)"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-31", "Bank Holiday"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2025-01-01", "Новий рік"),
            ("2025-04-17", "Великий четвер (закриття о 13:00 CLT)"),
            ("2025-04-18", "Страсна пʼятниця"),
            ("2025-05-01", "День праці"),
            ("2025-05-21", "День військово-морської слави"),
            ("2025-06-20", "Національний день корінних народів"),
            ("2025-07-16", "Матір Божа Кармельська"),
            ("2025-08-15", "Внебовзяття Пресвятої Діви Марії"),
            ("2025-09-17", "Переддень Дня незалежності (закриття о 13:00 CLT)"),
            ("2025-09-18", "День незалежності"),
            ("2025-09-19", "День військової слави"),
            ("2025-10-31", "День Реформації"),
            ("2025-12-08", "Непорочне зачаття Діви Марії"),
            ("2025-12-24", "Святвечір (закриття о 13:00 CLT)"),
            ("2025-12-25", "Різдво Христове"),
            ("2025-12-31", "Банківський вихідний"),
        )
