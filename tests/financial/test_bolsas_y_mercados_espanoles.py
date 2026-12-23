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

from holidays.financial.bolsas_y_mercados_espanoles import BolsasYMercadosEspanoles
from tests.common import CommonFinancialTests


class TestBolsasYMercadosEspanoles(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(BolsasYMercadosEspanoles)

    def test_new_years_day(self):
        name = "Año Nuevo"
        self.assertNonObservedHolidayName(name, (f"{year}-01-01" for year in self.full_range))
        self.assertHolidayName(
            name,
            "2020-01-01",
            "2021-01-01",
            "2024-01-01",
            "2025-01-01",
            "2026-01-01",
        )
        self.assertNoHoliday(
            "2022-01-01",
            "2023-01-01",
            "2022-01-03",
            "2023-01-02",
        )

    def test_epiphany_day(self):
        name = "Epifanía del Señor"
        self.assertHolidayName(
            name,
            "2000-01-06",
            "2003-01-06",
            "2004-01-06",
            "2005-01-06",
            "2006-01-06",
        )
        self.assertNoHolidayName(name, 2001, 2002)
        self.assertNoHolidayName(name, range(2007, self.end_year))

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
            "2026-04-03",
        )
        self.assertHolidayName(name, self.full_range)

    def test_easter_monday(self):
        name = "Lunes de Pascua"
        self.assertHolidayName(
            name,
            "2020-04-13",
            "2021-04-05",
            "2022-04-18",
            "2023-04-10",
            "2024-04-01",
            "2025-04-21",
            "2026-04-06",
        )
        self.assertHolidayName(name, self.full_range)

    def test_labor_day(self):
        name = "Día del Trabajo"
        self.assertNonObservedHolidayName(name, (f"{year}-05-01" for year in self.full_range))
        self.assertHolidayName(
            name,
            "2020-05-01",
            "2023-05-01",
            "2024-05-01",
            "2025-05-01",
            "2026-05-01",
        )
        self.assertNoHoliday(
            "2021-05-01",
            "2022-05-01",
            "2021-05-03",
            "2022-05-02",
        )

    def test_assumption_day(self):
        name = "Asunción de la Virgen"
        self.assertHolidayName(
            name,
            "2001-08-15",
            "2002-08-15",
            "2003-08-15",
            "2004-08-16",
        )
        self.assertNoHoliday("2000-08-15", "2004-08-15")
        self.assertNoHolidayName(name, range(2005, self.end_year))

    def test_national_day(self):
        name = "Fiesta Nacional de España"
        self.assertHolidayName(
            name,
            "2000-10-12",
            "2001-10-12",
            "2004-10-12",
        )
        self.assertNoHolidayName(name, 2002, 2003)
        self.assertNoHolidayName(name, range(2005, self.end_year))

    def test_all_saints_day(self):
        name = "Todos los Santos"
        self.assertHolidayName(
            name,
            "2000-11-01",
            "2002-11-01",
            "2004-11-01",
        )
        self.assertNoHoliday("2001-11-01")
        self.assertNoHolidayName(name, 2001, 2003)
        self.assertNoHolidayName(name, range(2005, self.end_year))

    def test_constitution_day(self):
        name = "Día de la Constitución Española"
        self.assertHolidayName(
            name,
            "2000-12-06",
            "2001-12-06",
            "2002-12-06",
            "2004-12-06",
        )
        self.assertNoHolidayName(name, 2003)
        self.assertNoHolidayName(name, range(2005, self.end_year))

    def test_immaculate_conception_day(self):
        name = "Inmaculada Concepción"
        self.assertHolidayName(
            name,
            "2000-12-08",
            "2003-12-08",
            "2004-12-08",
        )
        self.assertNoHolidayName(name, 2001, 2002)
        self.assertNoHolidayName(name, range(2005, self.end_year))

    def test_christmas_day(self):
        name = "Navidad"
        self.assertNonObservedHolidayName(name, (f"{year}-12-25" for year in self.full_range))
        self.assertHolidayName(
            name,
            "2020-12-25",
            "2023-12-25",
            "2024-12-25",
            "2025-12-25",
            "2026-12-25",
        )
        self.assertNoHoliday(
            "2021-12-25",
            "2022-12-25",
            "2021-12-27",
        )

    def test_saint_stephens_day(self):
        name = "San Esteban"
        self.assertNonObservedHolidayName(name, (f"{year}-12-26" for year in self.full_range))
        self.assertHolidayName(
            name,
            "2022-12-26",
            "2023-12-26",
            "2024-12-26",
            "2025-12-26",
        )
        self.assertNoHoliday(
            "2020-12-26",
            "2021-12-26",
            "2026-12-26",
            "2020-12-28",
            "2021-12-28",
        )

    def test_christmas_eve(self):
        name = "Nochebuena"
        years_closed = {2001, 2002, 2003, 2004, 2007, 2008, 2009, 2010, 2021}
        self.assertHolidayName(name, (f"{year}-12-24" for year in years_closed))
        self.assertNoHolidayName(name, set(self.full_range) - years_closed)

        name = "Nochebuena (los mercados cierran a las 14:00 CET)"
        self.assertNoHolidayName(name)
        self.assertNoHalfDayHolidayName(name, years_closed)
        self.assertHalfDayNonObservedHolidayName(
            name,
            (f"{year}-12-24" for year in self.full_range if year > 2010 and year != 2021),
        )
        self.assertHalfDayHolidayName(
            name,
            "2012-12-24",
            "2020-12-24",
            "2024-12-24",
            "2025-12-24",
            "2026-12-24",
        )
        self.assertNoHalfDayHolidayName(
            name,
            "2022-12-24",
            "2023-12-24",
        )

    def test_new_years_eve(self):
        name = "Nochevieja"
        years_closed = {2001, 2002, 2003, 2004, 2007, 2008, 2009, 2010, 2021}
        self.assertHolidayName(name, (f"{year}-12-31" for year in years_closed))
        self.assertNoHolidayName(name, set(self.full_range) - years_closed)

        name = "Nochevieja (los mercados cierran a las 14:00 CET)"
        self.assertNoHolidayName(name)
        self.assertNoHalfDayHolidayName(name, years_closed)
        self.assertHalfDayNonObservedHolidayName(
            name,
            (f"{year}-12-31" for year in self.full_range if year > 2010 and year != 2021),
        )
        self.assertHalfDayHolidayName(
            name,
            "2012-12-31",
            "2020-12-31",
            "2024-12-31",
            "2025-12-31",
            "2026-12-31",
        )
        self.assertNoHalfDayHolidayName(
            name,
            "2022-12-31",
            "2023-12-31",
        )

    def test_2004(self):
        self.assertHolidaysInYear(
            2004,
            ("2004-01-01", "Año Nuevo"),
            ("2004-01-06", "Epifanía del Señor"),
            ("2004-04-09", "Viernes Santo"),
            ("2004-04-12", "Lunes de Pascua"),
            ("2004-08-16", "Asunción de la Virgen"),
            ("2004-10-12", "Fiesta Nacional de España"),
            ("2004-11-01", "Todos los Santos"),
            ("2004-12-06", "Día de la Constitución Española"),
            ("2004-12-08", "Inmaculada Concepción"),
            ("2004-12-24", "Nochebuena"),
            ("2004-12-31", "Nochevieja"),
        )

    def test_2021(self):
        self.assertHolidaysInYear(
            2021,
            ("2021-01-01", "Año Nuevo"),
            ("2021-04-02", "Viernes Santo"),
            ("2021-04-05", "Lunes de Pascua"),
            ("2021-12-24", "Nochebuena"),
            ("2021-12-31", "Nochevieja"),
        )

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "Año Nuevo"),
            ("2025-04-18", "Viernes Santo"),
            ("2025-04-21", "Lunes de Pascua"),
            ("2025-05-01", "Día del Trabajo"),
            ("2025-12-25", "Navidad"),
            ("2025-12-26", "San Esteban"),
        )

    def test_half_day_2025(self):
        self.assertHalfDayHolidaysInYear(
            2025,
            ("2025-12-24", "Nochebuena (los mercados cierran a las 14:00 CET)"),
            ("2025-12-31", "Nochevieja (los mercados cierran a las 14:00 CET)"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2004-01-01", "Año Nuevo"),
            ("2004-01-06", "Epifanía del Señor"),
            ("2004-04-09", "Viernes Santo"),
            ("2004-04-12", "Lunes de Pascua"),
            ("2004-08-16", "Asunción de la Virgen"),
            ("2004-10-12", "Fiesta Nacional de España"),
            ("2004-11-01", "Todos los Santos"),
            ("2004-12-06", "Día de la Constitución Española"),
            ("2004-12-08", "Inmaculada Concepción"),
            ("2004-12-24", "Nochebuena"),
            ("2004-12-31", "Nochevieja"),
        )
        self.assertLocalizedHolidays(
            ("2024-01-01", "Año Nuevo"),
            ("2024-03-29", "Viernes Santo"),
            ("2024-04-01", "Lunes de Pascua"),
            ("2024-05-01", "Día del Trabajo"),
            ("2024-12-24", "Nochebuena (los mercados cierran a las 14:00 CET)"),
            ("2024-12-25", "Navidad"),
            ("2024-12-26", "San Esteban"),
            ("2024-12-31", "Nochevieja (los mercados cierran a las 14:00 CET)"),
        )

    def test_l10n_ca(self):
        self.assertLocalizedHolidays(
            "ca",
            ("2004-01-01", "Cap d'Any"),
            ("2004-01-06", "Reis"),
            ("2004-04-09", "Divendres Sant"),
            ("2004-04-12", "Dilluns de Pasqua"),
            ("2004-08-16", "Assumpció de la Verge"),
            ("2004-10-12", "Festa Nacional d'Espanya"),
            ("2004-11-01", "Tots Sants"),
            ("2004-12-06", "Dia de la Constitució Espanyola"),
            ("2004-12-08", "Immaculada Concepció"),
            ("2004-12-24", "Vigília de Nadal"),
            ("2004-12-31", "Vigília de Cap d'Any"),
        )
        self.assertLocalizedHolidays(
            "ca",
            ("2024-01-01", "Cap d'Any"),
            ("2024-03-29", "Divendres Sant"),
            ("2024-04-01", "Dilluns de Pasqua"),
            ("2024-05-01", "Dia del Treball"),
            ("2024-12-24", "Vigília de Nadal (els mercats tanquen a les 14:00 CET)"),
            ("2024-12-25", "Nadal"),
            ("2024-12-26", "Sant Esteve"),
            ("2024-12-31", "Vigília de Cap d'Any (els mercats tanquen a les 14:00 CET)"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2004-01-01", "New Year's Day"),
            ("2004-01-06", "Epiphany"),
            ("2004-04-09", "Good Friday"),
            ("2004-04-12", "Easter Monday"),
            ("2004-08-16", "Assumption Day"),
            ("2004-10-12", "National Day"),
            ("2004-11-01", "All Saints' Day"),
            ("2004-12-06", "Constitution Day"),
            ("2004-12-08", "Immaculate Conception"),
            ("2004-12-24", "Christmas Eve"),
            ("2004-12-31", "New Year's Eve"),
        )
        self.assertLocalizedHolidays(
            "en_US",
            ("2024-01-01", "New Year's Day"),
            ("2024-03-29", "Good Friday"),
            ("2024-04-01", "Easter Monday"),
            ("2024-05-01", "Labor Day"),
            ("2024-12-24", "Christmas Eve (markets close at 14:00 CET)"),
            ("2024-12-25", "Christmas Day"),
            ("2024-12-26", "Saint Stephen's Day"),
            ("2024-12-31", "New Year's Eve (markets close at 14:00 CET)"),
        )

    def test_l10n_fr(self):
        self.assertLocalizedHolidays(
            "fr",
            ("2004-01-01", "Jour de l'an"),
            ("2004-01-06", "Épiphanie"),
            ("2004-04-09", "Vendredi saint"),
            ("2004-04-12", "Lundi de Pâques"),
            ("2004-08-16", "Assomption"),
            ("2004-10-12", "Fête nationale"),
            ("2004-11-01", "Toussaint"),
            ("2004-12-06", "Jour de la Constitution"),
            ("2004-12-08", "Immaculée Conception"),
            ("2004-12-24", "Veille de Noël"),
            ("2004-12-31", "Saint-Sylvestre"),
        )
        self.assertLocalizedHolidays(
            "fr",
            ("2024-01-01", "Jour de l'an"),
            ("2024-03-29", "Vendredi saint"),
            ("2024-04-01", "Lundi de Pâques"),
            ("2024-05-01", "Fête du Travail"),
            ("2024-12-24", "Veille de Noël (fermeture des marchés à 14h00 HEC)"),
            ("2024-12-25", "Noël"),
            ("2024-12-26", "Saint-Étienne"),
            ("2024-12-31", "Saint-Sylvestre (fermeture des marchés à 14h00 HEC)"),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2004-01-01", "วันขึ้นปีใหม่"),
            ("2004-01-06", "วันสมโภชพระคริสต์แสดงองค์"),
            ("2004-04-09", "วันศุกร์ประเสริฐ"),
            ("2004-04-12", "วันจันทร์อีสเตอร์"),
            ("2004-08-16", "วันสมโภชแม่พระรับเกียรติยกขึ้นสวรรค์"),
            ("2004-10-12", "วันชาติสเปน"),
            ("2004-11-01", "วันสมโภชนักบุญทั้งหลาย"),
            ("2004-12-06", "วันรัฐธรรมนูญสเปน"),
            ("2004-12-08", "วันสมโภชแม่พระผู้ปฏิสนธินิรมล"),
            ("2004-12-24", "วันคริสต์มาสอีฟ"),
            ("2004-12-31", "วันสิ้นปี"),
        )
        self.assertLocalizedHolidays(
            "th",
            ("2024-01-01", "วันขึ้นปีใหม่"),
            ("2024-03-29", "วันศุกร์ประเสริฐ"),
            ("2024-04-01", "วันจันทร์อีสเตอร์"),
            ("2024-05-01", "วันแรงงาน"),
            ("2024-12-24", "วันคริสต์มาสอีฟ (ตลาดปิดเวลา 14:00 น. CET)"),
            ("2024-12-25", "วันคริสต์มาส"),
            ("2024-12-26", "วันสมโภชนักบุญสเตเฟน"),
            ("2024-12-31", "วันสิ้นปี (ตลาดปิดเวลา 14:00 น. CET)"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2004-01-01", "Новий рік"),
            ("2004-01-06", "Богоявлення"),
            ("2004-04-09", "Страсна пʼятниця"),
            ("2004-04-12", "Великодній понеділок"),
            ("2004-08-16", "Внебовзяття Пресвятої Діви Марії"),
            ("2004-10-12", "Національний день Іспанії"),
            ("2004-11-01", "День усіх святих"),
            ("2004-12-06", "День Конституції Іспанії"),
            ("2004-12-08", "Непорочне зачаття Діви Марії"),
            ("2004-12-24", "Святий вечір"),
            ("2004-12-31", "Переддень Нового року"),
        )
        self.assertLocalizedHolidays(
            "uk",
            ("2024-01-01", "Новий рік"),
            ("2024-03-29", "Страсна пʼятниця"),
            ("2024-04-01", "Великодній понеділок"),
            ("2024-05-01", "День праці"),
            ("2024-12-24", "Святий вечір (закриття ринків о 14:00 CET)"),
            ("2024-12-25", "Різдво Христове"),
            ("2024-12-26", "День Святого Стефана"),
            ("2024-12-31", "Переддень Нового року (закриття ринків о 14:00 CET)"),
        )
