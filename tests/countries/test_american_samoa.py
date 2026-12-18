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

from holidays.countries.american_samoa import AmericanSamoa
from tests.common import CommonCountryTests


class TestAmericanSamoa(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(AmericanSamoa)

    def test_american_samoa_flag_day(self):
        name = "American Samoa Flag Day"
        self.assertHolidayName(name, (f"{year}-04-17" for year in self.full_range))
        obs_dts = (
            "2011-04-18",
            "2016-04-18",
            "2021-04-16",
            "2022-04-18",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_manuaa_islands_cession_day(self):
        name = "Manu'a Islands Cession Day"
        self.assertHolidayName(name, (f"{year}-07-16" for year in range(1983, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1983))
        obs_dts = (
            "2016-07-15",
            "2017-07-17",
            "2022-07-15",
            "2023-07-17",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_white_sunday(self):
        name = "White Sunday"
        self.assertHolidayName(
            name,
            "2020-10-11",
            "2021-10-10",
            "2022-10-09",
            "2023-10-08",
            "2024-10-13",
            "2025-10-12",
        )
        self.assertHolidayName(name, self.full_range)

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2022-01-01", "New Year's Day"),
            ("2022-01-17", "Martin Luther King Jr. Day"),
            ("2022-02-14", "Valentine's Day"),
            ("2022-02-21", "Washington's Birthday"),
            ("2022-03-17", "Saint Patrick's Day"),
            ("2022-04-15", "Good Friday"),
            ("2022-04-17", "American Samoa Flag Day; Easter Sunday"),
            ("2022-04-18", "American Samoa Flag Day (observed); Easter Sunday (observed)"),
            ("2022-05-08", "Mother's Day"),
            ("2022-05-30", "Memorial Day"),
            ("2022-06-19", "Father's Day; Juneteenth National Independence Day"),
            ("2022-06-20", "Juneteenth National Independence Day (observed)"),
            ("2022-07-04", "Independence Day"),
            ("2022-07-15", "Manu'a Islands Cession Day (observed)"),
            ("2022-07-16", "Manu'a Islands Cession Day"),
            ("2022-09-05", "Labor Day"),
            ("2022-10-09", "White Sunday"),
            ("2022-10-10", "Columbus Day"),
            ("2022-10-31", "Halloween"),
            ("2022-11-11", "Veterans Day"),
            ("2022-11-24", "Thanksgiving Day"),
            ("2022-12-24", "Christmas Eve"),
            ("2022-12-25", "Christmas Day"),
            ("2022-12-26", "Christmas Day (observed)"),
            ("2022-12-31", "New Year's Eve"),
        )

    def test_l10n_es(self):
        self.assertLocalizedHolidays(
            "es",
            ("2022-01-01", "Año Nuevo"),
            ("2022-01-17", "Día de Martin Luther King Jr."),
            ("2022-02-14", "Día de San Valentín"),
            ("2022-02-21", "Natalicio de Washington"),
            ("2022-03-17", "Día de San Patricio"),
            ("2022-04-15", "Viernes Santo"),
            ("2022-04-17", "Domingo de Pascua; Día de la Bandera de Samoa Americana"),
            (
                "2022-04-18",
                "Domingo de Pascua (observado); Día de la Bandera de Samoa Americana (observado)",
            ),
            ("2022-05-08", "Día de la Madre"),
            ("2022-05-30", "Día de los Caídos"),
            ("2022-06-19", "Día Nacional de la Independencia de Juneteenth; Día del Padre"),
            ("2022-06-20", "Día Nacional de la Independencia de Juneteenth (observado)"),
            ("2022-07-04", "Día de la Independencia"),
            ("2022-07-15", "Día de la Cesión de las Islas Manu'a (observado)"),
            ("2022-07-16", "Día de la Cesión de las Islas Manu'a"),
            ("2022-09-05", "Día del Trabajo"),
            ("2022-10-09", "Domingo Blanco"),
            ("2022-10-10", "Día de Colón"),
            ("2022-10-31", "Halloween"),
            ("2022-11-11", "Día de los Veteranos"),
            ("2022-11-24", "Día de Acción de Gracias"),
            ("2022-12-24", "Nochebuena"),
            ("2022-12-25", "Navidad"),
            ("2022-12-26", "Navidad (observado)"),
            ("2022-12-31", "Víspera de Año Nuevo"),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2022-01-01", "วันขึ้นปีใหม่"),
            ("2022-01-17", "วันมาร์ติน ลูเทอร์ คิง จูเนียร์"),
            ("2022-02-14", "วันวาเลนไทน์"),
            ("2022-02-21", "วันเกิดวอชิงตัน"),
            ("2022-03-17", "วันนักบุญแพทริก"),
            ("2022-04-15", "วันศุกร์ประเสริฐ"),
            ("2022-04-17", "วันธงชาติอเมริกันซามัว; วันอาทิตย์อีสเตอร์"),
            ("2022-04-18", "ชดเชยวันธงชาติอเมริกันซามัว; ชดเชยวันอาทิตย์อีสเตอร์"),
            ("2022-05-08", "วันแม่"),
            ("2022-05-30", "วันรำลึก"),
            ("2022-06-19", "วันประกาศอิสรภาพแห่งชาติจูนทีนท์; วันพ่อ"),
            ("2022-06-20", "ชดเชยวันประกาศอิสรภาพแห่งชาติจูนทีนท์"),
            ("2022-07-04", "วันประกาศอิสรภาพ"),
            ("2022-07-15", "ชดเชยวันส่งมอบหมู่เกาะมานูอา"),
            ("2022-07-16", "วันส่งมอบหมู่เกาะมานูอา"),
            ("2022-09-05", "วันแรงงาน"),
            ("2022-10-09", "วันอาทิตย์ขาว"),
            ("2022-10-10", "วันโคลัมบัส"),
            ("2022-10-31", "วันฮาโลวีน"),
            ("2022-11-11", "วันทหารผ่านศึก"),
            ("2022-11-24", "วันขอบคุณพระเจ้า"),
            ("2022-12-24", "วันคริสต์มาสอีฟ"),
            ("2022-12-25", "วันคริสต์มาส"),
            ("2022-12-26", "ชดเชยวันคริสต์มาส"),
            ("2022-12-31", "วันสิ้นปี"),
        )
