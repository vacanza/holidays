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

from holidays.financial.lima_stock_exchange import LimaStockExchange
from tests.common import CommonFinancialTests


class TestLimaStockExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(LimaStockExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_weekend_holidays_are_not_trading_days(self):
        self.assertNoHoliday(
            "2022-01-01",
            "2022-04-17",
            "2022-05-01",
            "2022-12-25",
            "2025-06-07",
            "2025-06-29",
            "2025-08-30",
            "2025-11-01",
        )

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "Año Nuevo"),
            ("2025-04-17", "Jueves Santo"),
            ("2025-04-18", "Viernes Santo"),
            ("2025-05-01", "Día del Trabajo"),
            ("2025-07-23", "Día de la Fuerza Aérea del Perú"),
            ("2025-07-28", "Día de la Independencia"),
            ("2025-07-29", "Día de la Gran Parada Militar"),
            ("2025-08-06", "Batalla de Junín"),
            ("2025-10-08", "Combate de Angamos"),
            ("2025-12-08", "Inmaculada Concepción"),
            ("2025-12-09", "Batalla de Ayacucho"),
            ("2025-12-25", "Navidad del Señor"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "Año Nuevo"),
            ("2025-04-17", "Jueves Santo"),
            ("2025-04-18", "Viernes Santo"),
            ("2025-05-01", "Día del Trabajo"),
            ("2025-07-23", "Día de la Fuerza Aérea del Perú"),
            ("2025-07-28", "Día de la Independencia"),
            ("2025-07-29", "Día de la Gran Parada Militar"),
            ("2025-08-06", "Batalla de Junín"),
            ("2025-10-08", "Combate de Angamos"),
            ("2025-12-08", "Inmaculada Concepción"),
            ("2025-12-09", "Batalla de Ayacucho"),
            ("2025-12-25", "Navidad del Señor"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "New Year's Day"),
            ("2025-04-17", "Maundy Thursday"),
            ("2025-04-18", "Good Friday"),
            ("2025-05-01", "Labor Day"),
            ("2025-07-23", "Peruvian Air Force Day"),
            ("2025-07-28", "Independence Day"),
            ("2025-07-29", "Great Military Parade Day"),
            ("2025-08-06", "Battle of Junín Day"),
            ("2025-10-08", "Battle of Angamos Day"),
            ("2025-12-08", "Immaculate Conception"),
            ("2025-12-09", "Battle of Ayacucho Day"),
            ("2025-12-25", "Christmas Day"),
        )
