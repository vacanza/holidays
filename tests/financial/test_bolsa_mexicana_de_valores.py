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

from holidays.financial.bolsa_mexicana_de_valores import BolsaMexicanaDeValores
from tests.common import CommonFinancialTests


class TestBolsaMexicanaDeValores(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(BolsaMexicanaDeValores)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(self.holidays.country)

    def test_special_holidays(self):
        self.assertHoliday("2010-09-17")

    def test_holy_thursday(self):
        name = "Jueves Santo"
        self.assertHolidayName(
            name,
            "2020-04-09",
            "2021-04-01",
            "2022-04-14",
            "2023-04-06",
            "2024-03-28",
            "2025-04-17",
        )
        self.assertHolidayName(name, self.full_range)

    def test_good_friday(self):
        name = "Viernes Santo"
        self.assertHolidayName(
            name,
            "2020-04-10",
            "2021-04-02",
            "2022-04-15",
            "2023-04-07",
            "2024-03-29",
            "2025-04-18",
        )
        self.assertHolidayName(name, self.full_range)

    def test_day_of_the_dead(self):
        name = "Día de Muertos"
        years_absent = {2008, 2013, 2014, 2019, 2024, 2025, 2030, 2031, 2036, 2041, 2042, 2047}
        self.assertNoHolidayName(name, range(self.start_year, 2006), years_absent)
        self.assertHolidayName(
            name,
            (f"{year}-11-02" for year in range(2006, self.end_year) if year not in years_absent),
        )

    def test_bank_employee_day(self):
        name = "Día del Empleado Bancario"
        years_absent = {
            2004,
            2009,
            2010,
            2015,
            2020,
            2021,
            2026,
            2027,
            2032,
            2037,
            2038,
            2043,
            2048,
            2049,
        }
        self.assertNoHolidayName(name, years_absent)
        self.assertHolidayName(
            name, (f"{year}-12-12" for year in self.full_range if year not in years_absent)
        )

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "Año Nuevo"),
            ("2025-02-03", "Día de la Constitución"),
            ("2025-03-17", "Natalicio de Benito Juárez"),
            ("2025-04-17", "Jueves Santo"),
            ("2025-04-18", "Viernes Santo"),
            ("2025-05-01", "Día del Trabajo"),
            ("2025-09-16", "Día de la Independencia"),
            ("2025-11-17", "Día de la Revolución"),
            ("2025-12-12", "Día del Empleado Bancario"),
            ("2025-12-25", "Navidad"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2024-01-01", "Año Nuevo"),
            ("2024-02-05", "Día de la Constitución"),
            ("2024-03-18", "Natalicio de Benito Juárez"),
            ("2024-03-28", "Jueves Santo"),
            ("2024-03-29", "Viernes Santo"),
            ("2024-05-01", "Día del Trabajo"),
            ("2024-09-16", "Día de la Independencia"),
            ("2024-10-01", "Transmisión del Poder Ejecutivo Federal"),
            ("2024-11-18", "Día de la Revolución"),
            ("2024-12-12", "Día del Empleado Bancario"),
            ("2024-12-25", "Navidad"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2024-01-01", "New Year's Day"),
            ("2024-02-05", "Constitution Day"),
            ("2024-03-18", "Benito Juárez's birthday"),
            ("2024-03-28", "Maundy Thursday"),
            ("2024-03-29", "Good Friday"),
            ("2024-05-01", "Labor Day"),
            ("2024-09-16", "Independence Day"),
            ("2024-10-01", "Change of Federal Government"),
            ("2024-11-18", "Revolution Day"),
            ("2024-12-12", "Bank Employee Day"),
            ("2024-12-25", "Christmas Day"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2024-01-01", "नव वर्ष दिवस"),
            ("2024-02-05", "संविधान दिवस"),
            ("2024-03-18", "बेनिटो हुआरेज़ जयंती"),
            ("2024-03-28", "मॉन्डी गुरुवार"),
            ("2024-03-29", "गुड फ्राइडे"),
            ("2024-05-01", "मज़दूर दिवस"),
            ("2024-09-16", "स्वतंत्रता दिवस"),
            ("2024-10-01", "संघीय कार्यपालिका का हस्तांतरण"),
            ("2024-11-18", "क्रांति दिवस"),
            ("2024-12-12", "बैंक कर्मचारी दिवस"),
            ("2024-12-25", "क्रिसमस दिवस"),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2024-01-01", "วันขึ้นปีใหม่"),
            ("2024-02-05", "วันรัฐธรรมนูญ"),
            ("2024-03-18", "วันคล้ายวันเกิดเบนิโต ฮัวเรซ"),
            ("2024-03-28", "วันพฤหัสศักดิ์สิทธิ์"),
            ("2024-03-29", "วันศุกร์ประเสริฐ"),
            ("2024-05-01", "วันแรงงาน"),
            ("2024-09-16", "วันประกาศอิสรภาพ"),
            ("2024-10-01", "วันเปลี่ยนผ่านรัฐบาลกลาง"),
            ("2024-11-18", "วันปฏิวัติเม็กซิโก"),
            ("2024-12-12", "วันหยุดพนักงานธนาคาร"),
            ("2024-12-25", "วันคริสต์มาส"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2024-01-01", "Новий рік"),
            ("2024-02-05", "День Конституції"),
            ("2024-03-18", "Річниця Беніто Хуареса"),
            ("2024-03-28", "Великий четвер"),
            ("2024-03-29", "Страсна пʼятниця"),
            ("2024-05-01", "День праці"),
            ("2024-09-16", "День незалежності"),
            ("2024-10-01", "Передача федеральної виконавчої влади"),
            ("2024-11-18", "День революції"),
            ("2024-12-12", "День банківського працівника"),
            ("2024-12-25", "Різдво Христове"),
        )
