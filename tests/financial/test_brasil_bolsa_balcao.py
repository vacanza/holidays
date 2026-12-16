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

    def test_special_holidays(self):
        self.assertHolidayName("Dia de eleições gerais", "1990-10-03", "1994-10-03")
        self.assertHolidayName("Dia de eleições municipais", "1996-10-03")
        self.assertHolidayName("Jogo de abertura da Copa do Mundo FIFA 2014", "2014-06-12")

    def test_universal_fraternization_day(self):
        name = "Confraternização Universal"
        self.assertHolidayName(name, (f"{year}-01-01" for year in self.full_range))

    def test_sao_paulo_city_anniversary(self):
        name = "Aniversário da Cidade de São Paulo"
        self.assertHolidayName(
            name, (f"{year}-01-25" for year in range(1986, 2022) if year != 1989), "1989-01-23"
        )
        self.assertNoHolidayName(name, range(self.start_year, 1986), range(2022, self.end_year))
        self.assertNoHoliday("1989-01-25")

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

    def test_ash_wednesday(self):
        name = "Quarta-feira de Cinzas"
        self.assertHolidayName(
            name,
            "1986-02-12",
            "1987-03-04",
            "1988-02-17",
            "1989-02-08",
            "1990-02-28",
            "1991-02-13",
            "1992-03-04",
            "1993-02-24",
            "1994-02-16",
            "1995-03-01",
            "1996-02-21",
        )
        self.assertNoHolidayName(name, range(self.start_year, 1986), range(1997, self.end_year))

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

    def test_good_friday(self):
        name = "Sexta-feira Santa"
        self.assertHolidayName(
            name,
            "2020-04-10",
            "2021-04-02",
            "2022-04-15",
            "2023-04-07",
            "2024-03-29",
        )
        self.assertHolidayName(name, self.full_range)

    def test_tiradentes_day(self):
        name = "Tiradentes"
        years_absent = {1931, 1932}
        self.assertHolidayName(
            name, (f"{year}-04-21" for year in self.full_range if year not in years_absent)
        )
        self.assertNoHolidayName(name, years_absent)

    def test_workers_day(self):
        name = "Dia do Trabalhador"
        self.assertHolidayName(name, (f"{year}-05-01" for year in range(1925, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1925))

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

    def test_constitutionalist_revolution(self):
        name = "Revolução Constitucionalista"
        self.assertHolidayName(
            name, (f"{year}-07-09" for year in range(1997, 2022) if year != 2020)
        )
        self.assertNoHolidayName(
            name, range(self.start_year, 1997), 2020, range(2022, self.end_year)
        )

    def test_independence_day(self):
        name = "Independência do Brasil"
        self.assertHolidayName(name, (f"{year}-09-07" for year in self.full_range))

    def test_our_lady_of_aparecida(self):
        name = "Nossa Senhora Aparecida"
        self.assertHolidayName(name, (f"{year}-10-12" for year in range(1980, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1980))

    def test_all_souls_day(self):
        name = "Finados"
        self.assertHolidayName(name, (f"{year}-11-02" for year in self.full_range))

    def test_republic_proclamation_day(self):
        name = "Proclamação da República"
        self.assertHolidayName(name, (f"{year}-11-15" for year in self.full_range))

    def test_black_awareness_day(self):
        name = "Consciência Negra"
        self.assertHolidayName(
            name, (f"{year}-11-20" for year in range(2004, 2022) if year != 2020)
        )
        self.assertNoHolidayName(
            name, range(self.start_year, 2004), 2020, range(2022, self.end_year)
        )

    def test_national_day_of_zumbi_and_black_awareness(self):
        name = "Dia Nacional de Zumbi e da Consciência Negra"
        self.assertHolidayName(name, (f"{year}-11-20" for year in range(2024, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2024))

    def test_christmas_eve(self):
        name = "Véspera de Natal"
        self.assertHolidayName(name, (f"{year}-12-24" for year in range(1986, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1986))

    def test_christmas_day(self):
        name = "Natal"
        self.assertHolidayName(name, (f"{year}-12-25" for year in range(1922, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1922))

    def test_last_business_day_of_year(self):
        name = "Último dia útil do ano"
        self.assertHolidayName(
            name,
            "1986-12-31",
            "1988-12-30",
            "1989-12-29",
            "2011-12-30",
            "2016-12-30",
            "2017-12-29",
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
        self.assertHolidayName(name, range(1986, self.end_year))
        self.assertNoHolidayName(name, range(self.start_year, 1986))

    def test_2020(self):
        self.assertHolidays(
            BrasilBolsaBalcao(years=2020),
            ("2020-01-01", "Confraternização Universal"),
            ("2020-01-25", "Aniversário da Cidade de São Paulo"),
            ("2020-02-24", "Carnaval"),
            ("2020-02-25", "Carnaval"),
            ("2020-04-10", "Sexta-feira Santa"),
            ("2020-04-21", "Tiradentes"),
            ("2020-05-01", "Dia do Trabalhador"),
            ("2020-06-11", "Corpus Christi"),
            ("2020-09-07", "Independência do Brasil"),
            ("2020-10-12", "Nossa Senhora Aparecida"),
            ("2020-11-02", "Finados"),
            ("2020-11-15", "Proclamação da República"),
            ("2020-12-24", "Véspera de Natal"),
            ("2020-12-25", "Natal"),
            ("2020-12-31", "Último dia útil do ano"),
        )

    def test_2021(self):
        self.assertHolidays(
            BrasilBolsaBalcao(years=2021),
            ("2021-01-01", "Confraternização Universal"),
            ("2021-01-25", "Aniversário da Cidade de São Paulo"),
            ("2021-02-15", "Carnaval"),
            ("2021-02-16", "Carnaval"),
            ("2021-04-02", "Sexta-feira Santa"),
            ("2021-04-21", "Tiradentes"),
            ("2021-05-01", "Dia do Trabalhador"),
            ("2021-06-03", "Corpus Christi"),
            ("2021-07-09", "Revolução Constitucionalista"),
            ("2021-09-07", "Independência do Brasil"),
            ("2021-10-12", "Nossa Senhora Aparecida"),
            ("2021-11-02", "Finados"),
            ("2021-11-15", "Proclamação da República"),
            ("2021-11-20", "Consciência Negra"),
            ("2021-12-24", "Véspera de Natal"),
            ("2021-12-25", "Natal"),
            ("2021-12-31", "Último dia útil do ano"),
        )

    def test_2022(self):
        self.assertHolidays(
            BrasilBolsaBalcao(years=2022),
            ("2022-01-01", "Confraternização Universal"),
            ("2022-02-28", "Carnaval"),
            ("2022-03-01", "Carnaval"),
            ("2022-04-15", "Sexta-feira Santa"),
            ("2022-04-21", "Tiradentes"),
            ("2022-05-01", "Dia do Trabalhador"),
            ("2022-06-16", "Corpus Christi"),
            ("2022-09-07", "Independência do Brasil"),
            ("2022-10-12", "Nossa Senhora Aparecida"),
            ("2022-11-02", "Finados"),
            ("2022-11-15", "Proclamação da República"),
            ("2022-12-24", "Véspera de Natal"),
            ("2022-12-25", "Natal"),
            ("2022-12-30", "Último dia útil do ano"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2014-01-01", "Confraternização Universal"),
            ("2014-01-25", "Aniversário da Cidade de São Paulo"),
            ("2014-03-03", "Carnaval"),
            ("2014-03-04", "Carnaval"),
            ("2014-04-18", "Sexta-feira Santa"),
            ("2014-04-21", "Tiradentes"),
            ("2014-05-01", "Dia do Trabalhador"),
            ("2014-06-12", "Jogo de abertura da Copa do Mundo FIFA 2014"),
            ("2014-06-19", "Corpus Christi"),
            ("2014-07-09", "Revolução Constitucionalista"),
            ("2014-09-07", "Independência do Brasil"),
            ("2014-10-12", "Nossa Senhora Aparecida"),
            ("2014-11-02", "Finados"),
            ("2014-11-15", "Proclamação da República"),
            ("2014-11-20", "Consciência Negra"),
            ("2014-12-24", "Véspera de Natal"),
            ("2014-12-25", "Natal"),
            ("2014-12-31", "Último dia útil do ano"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2014-01-01", "Universal Fraternization Day"),
            ("2014-01-25", "São Paulo City Anniversary"),
            ("2014-03-03", "Carnival"),
            ("2014-03-04", "Carnival"),
            ("2014-04-18", "Good Friday"),
            ("2014-04-21", "Tiradentes' Day"),
            ("2014-05-01", "Worker's Day"),
            ("2014-06-12", "FIFA World Cup 2014 Opening Match"),
            ("2014-06-19", "Corpus Christi"),
            ("2014-07-09", "Constitutionalist Revolution"),
            ("2014-09-07", "Independence Day"),
            ("2014-10-12", "Our Lady of Aparecida"),
            ("2014-11-02", "All Souls' Day"),
            ("2014-11-15", "Republic Proclamation Day"),
            ("2014-11-20", "Black Awareness Day"),
            ("2014-12-24", "Christmas Eve"),
            ("2014-12-25", "Christmas Day"),
            ("2014-12-31", "Last Business Day of the Year"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2023-01-01", "День всесвітнього братання"),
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
            ("2023-12-24", "Святий вечір"),
            ("2023-12-25", "Різдво Христове"),
            ("2023-12-29", "Останній робочий день року"),
        )
