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

from holidays.financial.brasil_bolsa_balcao import BrasilBolsaBalcao
from tests.common import CommonFinancialTests


class TestBrasilBolsaBalcao(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(BrasilBolsaBalcao)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(self.holidays.country)

    def test_carnival(self):
        name = "Carnaval"
        self.assertHolidayName(
            name,
            "2020-02-24",
            "2020-02-25",
            "2021-02-15",
            "2021-02-16",
            "2022-02-28",
            "2022-03-01",
            "2023-02-20",
            "2023-02-21",
            "2024-02-12",
            "2024-02-13",
        )
        self.assertHolidayNameCount(name, 2, self.full_range)

    def test_holy_thursday(self):
        name = "Quinta-feira Santa"
        self.assertHolidayName(
            name,
            "1995-04-13",
            "1996-04-04",
            "1997-03-27",
            "1998-04-09",
            "1999-04-01",
        )
        self.assertHolidayName(name, range(self.start_year, 2000))
        self.assertNoHolidayName(name, range(2000, self.end_year))

    def test_corpus_christi_day(self):
        name = "Corpus Christi"
        self.assertHolidayName(
            name,
            "2020-06-11",
            "2021-06-03",
            "2022-06-16",
            "2023-06-08",
            "2024-05-30",
        )
        self.assertHolidayName(name, self.full_range)

    def test_christmas_eve(self):
        name = "Véspera de Natal"
        years_absent = {2022, 2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertNoHolidayName(name, range(self.start_year, 2018), years_absent)
        self.assertHolidayName(
            name,
            (f"{year}-12-24" for year in range(2018, self.end_year) if year not in years_absent),
        )

    def test_last_business_day_of_year(self):
        name = "Último dia útil do ano"
        self.assertHolidayName(
            name,
            "2020-12-31",
            "2021-12-31",
            "2022-12-30",
            "2023-12-29",
            "2024-12-31",
            "2025-12-31",
            "2026-12-31",
        )
        self.assertNoHoliday(
            "2022-12-31",
            "2023-12-31",
        )
        self.assertHolidayName(name, range(2018, self.end_year))
        self.assertNoHolidayName(name, range(self.start_year, 2018))

    def test_2022(self):
        self.assertHolidaysInYear(
            2022,
            ("2022-02-28", "Carnaval"),
            ("2022-03-01", "Carnaval"),
            ("2022-04-15", "Sexta-feira Santa"),
            ("2022-04-21", "Tiradentes"),
            ("2022-06-16", "Corpus Christi"),
            ("2022-09-07", "Independência do Brasil"),
            ("2022-10-12", "Nossa Senhora Aparecida"),
            ("2022-11-02", "Finados"),
            ("2022-11-15", "Proclamação da República"),
            ("2022-12-30", "Último dia útil do ano"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2023-02-20", "Carnaval"),
            ("2023-02-21", "Carnaval"),
            ("2023-04-07", "Sexta-feira Santa"),
            ("2023-04-21", "Tiradentes"),
            ("2023-05-01", "Dia do Trabalhador"),
            ("2023-06-08", "Corpus Christi"),
            ("2023-09-07", "Independência do Brasil"),
            ("2023-10-12", "Nossa Senhora Aparecida"),
            ("2023-11-02", "Finados"),
            ("2023-11-15", "Proclamação da República"),
            ("2023-12-25", "Natal"),
            ("2023-12-29", "Último dia útil do ano"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2023-02-20", "Carnival"),
            ("2023-02-21", "Carnival"),
            ("2023-04-07", "Good Friday"),
            ("2023-04-21", "Tiradentes' Day"),
            ("2023-05-01", "Worker's Day"),
            ("2023-06-08", "Corpus Christi"),
            ("2023-09-07", "Independence Day"),
            ("2023-10-12", "Our Lady of Aparecida"),
            ("2023-11-02", "All Souls' Day"),
            ("2023-11-15", "Republic Proclamation Day"),
            ("2023-12-25", "Christmas Day"),
            ("2023-12-29", "Last Business Day of the Year"),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2023-02-20", "เทศกาลคาร์นิวัล"),
            ("2023-02-21", "เทศกาลคาร์นิวัล"),
            ("2023-04-07", "วันศุกร์ประเสริฐ"),
            ("2023-04-21", "วันตีราเดนตีส"),
            ("2023-05-01", "วันแรงงาน"),
            ("2023-06-08", "วันสมโภชพระคริสตวรกาย"),
            ("2023-09-07", "วันประกาศอิสรภาพบราซิล"),
            ("2023-10-12", "วันสมโภชแม่พระแห่งอาปาเรซีดา"),
            ("2023-11-02", "วันภาวนาอุทิศแด่ผู้ล่วงลับ"),
            ("2023-11-15", "วันประกาศสถาปนาสาธารณรัฐ"),
            ("2023-12-25", "วันคริสต์มาส"),
            ("2023-12-29", "วันทำการสุดท้ายของปี"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2023-02-20", "Карнавал"),
            ("2023-02-21", "Карнавал"),
            ("2023-04-07", "Страсна пʼятниця"),
            ("2023-04-21", "День Тирадентіса"),
            ("2023-05-01", "День трудящих"),
            ("2023-06-08", "Свято Тіла і Крові Христових"),
            ("2023-09-07", "День незалежності Бразилії"),
            ("2023-10-12", "День Богоматері Апаресіди"),
            ("2023-11-02", "День усіх померлих"),
            ("2023-11-15", "День проголошення республіки"),
            ("2023-12-25", "Різдво Христове"),
            ("2023-12-29", "Останній робочий день року"),
        )
