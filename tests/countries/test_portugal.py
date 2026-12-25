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

import warnings
from unittest import TestCase

from holidays.constants import OPTIONAL, PUBLIC
from holidays.countries.portugal import Portugal
from tests.common import CommonCountryTests


class TestPortugal(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Portugal)

    def setUp(self):
        super().setUp()
        warnings.simplefilter("ignore", category=DeprecationWarning)

    def test_subdiv_deprecation(self):
        self.assertDeprecatedSubdivisions("This subdivision is deprecated and will be removed")

    def test_deprecated(self):
        self.assertEqual(
            Portugal(subdiv="Ext", years=2022).keys(),
            Portugal(categories=(OPTIONAL, PUBLIC), years=2022).keys(),
        )

    def test_new_years_day(self):
        self.assertHolidayName("Ano Novo", (f"{year}-01-01" for year in self.full_range))

    def test_good_friday(self):
        name = "Sexta-feira Santa"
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

    def test_easter_sunday(self):
        name = "Páscoa"
        self.assertHolidayName(
            name,
            "2020-04-12",
            "2021-04-04",
            "2022-04-17",
            "2023-04-09",
            "2024-03-31",
            "2025-04-20",
        )
        self.assertHolidayName(name, self.full_range)

    def test_corpus_christi(self):
        name = "Corpo de Deus"
        self.assertHolidayName(
            name,
            "2020-06-11",
            "2021-06-03",
            "2022-06-16",
            "2023-06-08",
            "2024-05-30",
            "2025-06-19",
        )
        self.assertHolidayName(name, range(self.start_year, 2013), range(2016, self.end_year))
        self.assertNoHolidayName(name, range(2013, 2016))

    def test_republic_day(self):
        name = "Implantação da República"
        self.assertHolidayName(
            name, (f"{year}-10-05" for year in (*range(1910, 2013), *range(2016, self.end_year)))
        )
        self.assertNoHolidayName(name, range(self.start_year, 1910), range(2013, 2016))

    def test_all_saints_day(self):
        name = "Dia de Todos os Santos"
        self.assertHolidayName(
            name,
            (
                f"{year}-11-01"
                for year in (*range(self.start_year, 2013), *range(2016, self.end_year))
            ),
        )
        self.assertNoHolidayName(name, range(2013, 2016))

    def test_restoration_of_independence_day(self):
        name = "Restauração da Independência"
        self.assertHolidayName(
            name, (f"{year}-12-01" for year in (*range(1823, 2013), *range(2016, self.end_year)))
        )
        self.assertNoHolidayName(name, range(self.start_year, 1823), range(2013, 2016))

    def test_freedom_day(self):
        name = "Dia da Liberdade"
        self.assertHolidayName(name, (f"{year}-04-25" for year in range(1974, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1974))

    def test_labor_day(self):
        name = "Dia do Trabalhador"
        self.assertHolidayName(name, (f"{year}-05-01" for year in range(1974, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1974))

    def test_portugal_day(self):
        name_1911 = "Dia de Portugal"
        name_1933 = "Dia de Camões, de Portugal e da Raça"
        name_1978 = "Dia de Portugal, de Camões e das Comunidades Portuguesas"
        self.assertHolidayName(
            name_1911, (f"{year}-06-10" for year in (*range(1911, 1933), *range(1974, 1978)))
        )
        self.assertHolidayName(name_1933, (f"{year}-06-10" for year in range(1933, 1974)))
        self.assertHolidayName(name_1978, (f"{year}-06-10" for year in range(1978, self.end_year)))
        self.assertNoHolidayName(
            name_1911, range(self.start_year, 1911), range(1933, 1974), range(1978, self.end_year)
        )
        self.assertNoHolidayName(
            name_1933, range(self.start_year, 1933), range(1974, self.end_year)
        )
        self.assertNoHolidayName(name_1978, range(self.start_year, 1978))

    def test_assumption_day(self):
        self.assertHolidayName(
            "Assunção de Nossa Senhora", (f"{year}-08-15" for year in self.full_range)
        )

    def test_immaculate_conception(self):
        self.assertHolidayName(
            "Imaculada Conceição", (f"{year}-12-08" for year in self.full_range)
        )

    def test_christmas_day(self):
        self.assertHolidayName("Dia de Natal", (f"{year}-12-25" for year in self.full_range))

    def test_carnival(self):
        name = "Carnaval"
        self.assertNoHolidayName(name)
        self.assertOptionalHolidayName(
            name,
            "2020-02-25",
            "2021-02-16",
            "2022-03-01",
            "2023-02-21",
            "2024-02-13",
            "2025-03-04",
        )
        self.assertOptionalHolidayName(name, self.full_range)

    def test_christmas_eve(self):
        name = "Véspera de Natal"
        self.assertNoHolidayName(name)
        self.assertOptionalHolidayName(name, (f"{year}-12-24" for year in self.full_range))

    def test_second_day_of_christmas(self):
        name = "26 de Dezembro"
        self.assertNoHolidayName(name)
        self.assertOptionalHolidayName(name, (f"{year}-12-26" for year in self.full_range))

    def test_new_years_eve(self):
        name = "Véspera de Ano Novo"
        self.assertNoHolidayName(name)
        self.assertOptionalHolidayName(name, (f"{year}-12-31" for year in self.full_range))

    def test_saint_joannas_day(self):
        name = "Dia de Santa Joana"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "01":
                self.assertHolidayName(
                    name, holidays, (f"{year}-05-12" for year in range(1911, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1911))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_ascension_day(self):
        name = "Quinta-feira da Ascensão"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "02":
                self.assertHolidayName(
                    name,
                    holidays,
                    "2020-05-21",
                    "2021-05-13",
                    "2022-05-26",
                    "2023-05-18",
                    "2024-05-09",
                    "2025-05-29",
                )
                self.assertHolidayName(name, holidays, range(1911, self.end_year))
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1911))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_saint_johns_day(self):
        name = "Dia de São João"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv in {"03", "13"}:
                self.assertHolidayName(
                    name, holidays, (f"{year}-06-24" for year in range(1911, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1911))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_feast_of_our_lady_of_graces(self):
        name = "Dia de Nossa Senhora das Graças"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "04":
                self.assertHolidayName(
                    name, holidays, (f"{year}-08-22" for year in range(1911, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1911))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_feast_of_our_lady_of_mercoles(self):
        name = "Dia de Nossa Senhora de Mércoles"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "05":
                self.assertHolidayName(
                    name,
                    holidays,
                    "2020-04-28",
                    "2021-04-20",
                    "2022-05-03",
                    "2023-04-25",
                    "2024-04-16",
                    "2025-05-06",
                )
                self.assertHolidayName(name, holidays, range(1911, self.end_year))
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1911))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_saint_elizabeths_day(self):
        name = "Dia de Santa Isabel"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "06":
                self.assertHolidayName(
                    name, holidays, (f"{year}-07-04" for year in range(1911, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1911))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_saint_peters_day(self):
        name = "Dia de São Pedro"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "07":
                self.assertHolidayName(
                    name, holidays, (f"{year}-06-29" for year in range(1911, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1911))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_municipal_holiday_of_faro(self):
        name = "Dia do Município de Faro"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "08":
                self.assertHolidayName(
                    name, holidays, (f"{year}-09-07" for year in range(1911, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1911))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_municipal_holiday_of_guarda(self):
        name = "Dia do Município da Guarda"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "09":
                self.assertHolidayName(
                    name, holidays, (f"{year}-11-27" for year in range(1911, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1911))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_municipal_holiday_of_leiria(self):
        name = "Dia do Município de Leiria"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "10":
                self.assertHolidayName(
                    name, holidays, (f"{year}-05-22" for year in range(1911, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1911))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_saint_anthonys_day(self):
        name = "Dia de Santo António"
        self.assertNoHolidayName(name)
        self.assertOptionalHolidayName(name, (f"{year}-06-13" for year in self.full_range))

        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv in {"11", "17"}:
                self.assertHolidayName(
                    name, holidays, (f"{year}-06-13" for year in range(1911, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1911))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_municipal_holiday_of_portalegre(self):
        name = "Dia do Município de Portalegre"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "12":
                self.assertHolidayName(
                    name, holidays, (f"{year}-05-23" for year in range(1911, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1911))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_saint_josephs_day(self):
        name = "Dia de São José"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "14":
                self.assertHolidayName(
                    name, holidays, (f"{year}-03-19" for year in range(1911, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1911))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_bocage_day(self):
        name = "Dia de Bocage"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "15":
                self.assertHolidayName(
                    name, holidays, (f"{year}-09-15" for year in range(1911, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1911))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_feast_of_our_lady_of_sorrows(self):
        name = "Dia de Nossa Senhora da Agonia"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "16":
                self.assertHolidayName(
                    name, holidays, (f"{year}-08-20" for year in range(1911, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1911))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_saint_matthews_day(self):
        name = "Dia de São Mateus"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "18":
                self.assertHolidayName(
                    name, holidays, (f"{year}-09-21" for year in range(1911, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1911))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_azores_day(self):
        name = "Dia da Região Autónoma dos Açores"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "20":
                self.assertHolidayName(
                    name,
                    holidays,
                    "2020-06-01",
                    "2021-05-24",
                    "2022-06-06",
                    "2023-05-29",
                    "2024-05-20",
                    "2025-06-09",
                )
                self.assertHolidayName(name, holidays, range(1981, self.end_year))
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1981))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_madeira_day(self):
        name_1979 = "Dia da Região Autónoma da Madeira"
        name_1989 = "Dia da Região Autónoma da Madeira e das Comunidades Madeirenses"
        self.assertNoHolidayName(name_1979)
        self.assertNoHolidayName(name_1989)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "30":
                self.assertHolidayName(
                    name_1979, holidays, (f"{year}-07-01" for year in range(1979, 1989))
                )
                self.assertHolidayName(
                    name_1989, holidays, (f"{year}-07-01" for year in range(1989, self.end_year))
                )
                self.assertNoHolidayName(
                    name_1979, holidays, range(self.start_year, 1979), range(1989, self.end_year)
                )
                self.assertNoHolidayName(name_1989, holidays, range(self.start_year, 1989))
            else:
                self.assertNoHolidayName(name_1979, holidays)
                self.assertNoHolidayName(name_1989, holidays)

    def test_autonomy_day(self):
        name = "Dia da Autonomia"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "30":
                self.assertHolidayName(
                    name, holidays, (f"{year}-04-02" for year in range(2025, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 2025))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_first_octave(self):
        name = "Primeira Oitava"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "30":
                self.assertHolidayName(
                    name, holidays, (f"{year}-12-26" for year in range(2002, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 2002))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_2014(self):
        # http://www.officeholidays.com/countries/portugal/2014.php
        self.assertHolidaysInYear(
            2014,
            ("2014-01-01", "Ano Novo"),
            ("2014-04-18", "Sexta-feira Santa"),
            ("2014-04-20", "Páscoa"),
            ("2014-04-25", "Dia da Liberdade"),
            ("2014-05-01", "Dia do Trabalhador"),
            ("2014-06-10", "Dia de Portugal, de Camões e das Comunidades Portuguesas"),
            ("2014-08-15", "Assunção de Nossa Senhora"),
            ("2014-12-08", "Imaculada Conceição"),
            ("2014-12-25", "Dia de Natal"),
        )

    def test_2017(self):
        # http://www.officeholidays.com/countries/portugal/2017.php
        self.assertHolidaysInYear(
            2017,
            ("2017-01-01", "Ano Novo"),
            ("2017-04-14", "Sexta-feira Santa"),
            ("2017-04-16", "Páscoa"),
            ("2017-04-25", "Dia da Liberdade"),
            ("2017-05-01", "Dia do Trabalhador"),
            ("2017-06-10", "Dia de Portugal, de Camões e das Comunidades Portuguesas"),
            ("2017-06-15", "Corpo de Deus"),
            ("2017-08-15", "Assunção de Nossa Senhora"),
            ("2017-10-05", "Implantação da República"),
            ("2017-11-01", "Dia de Todos os Santos"),
            ("2017-12-01", "Restauração da Independência"),
            ("2017-12-08", "Imaculada Conceição"),
            ("2017-12-25", "Dia de Natal"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2018-01-01", "Ano Novo"),
            ("2018-02-13", "Carnaval"),
            ("2018-03-19", "Dia de São José"),
            ("2018-03-30", "Sexta-feira Santa"),
            ("2018-04-01", "Páscoa"),
            ("2018-04-17", "Dia de Nossa Senhora de Mércoles"),
            ("2018-04-25", "Dia da Liberdade"),
            ("2018-05-01", "Dia do Trabalhador"),
            ("2018-05-10", "Quinta-feira da Ascensão"),
            ("2018-05-12", "Dia de Santa Joana"),
            ("2018-05-21", "Dia da Região Autónoma dos Açores"),
            ("2018-05-22", "Dia do Município de Leiria"),
            ("2018-05-23", "Dia do Município de Portalegre"),
            ("2018-05-31", "Corpo de Deus"),
            ("2018-06-10", "Dia de Portugal, de Camões e das Comunidades Portuguesas"),
            ("2018-06-13", "Dia de Santo António"),
            ("2018-06-24", "Dia de São João"),
            ("2018-06-29", "Dia de São Pedro"),
            ("2018-07-01", "Dia da Região Autónoma da Madeira e das Comunidades Madeirenses"),
            ("2018-07-04", "Dia de Santa Isabel"),
            ("2018-08-15", "Assunção de Nossa Senhora"),
            ("2018-08-20", "Dia de Nossa Senhora da Agonia"),
            ("2018-08-22", "Dia de Nossa Senhora das Graças"),
            ("2018-09-07", "Dia do Município de Faro"),
            ("2018-09-15", "Dia de Bocage"),
            ("2018-09-21", "Dia de São Mateus"),
            ("2018-10-05", "Implantação da República"),
            ("2018-11-01", "Dia de Todos os Santos"),
            ("2018-11-27", "Dia do Município da Guarda"),
            ("2018-12-01", "Restauração da Independência"),
            ("2018-12-08", "Imaculada Conceição"),
            ("2018-12-24", "Véspera de Natal"),
            ("2018-12-25", "Dia de Natal"),
            ("2018-12-26", "26 de Dezembro; Primeira Oitava"),
            ("2018-12-31", "Véspera de Ano Novo"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2018-01-01", "New Year's Day"),
            ("2018-02-13", "Carnival"),
            ("2018-03-19", "Saint Joseph's Day"),
            ("2018-03-30", "Good Friday"),
            ("2018-04-01", "Easter Sunday"),
            ("2018-04-17", "Feast of Our Lady of Mércoles"),
            ("2018-04-25", "Freedom Day"),
            ("2018-05-01", "Labor Day"),
            ("2018-05-10", "Ascension Day"),
            ("2018-05-12", "Saint Joanna's Day"),
            ("2018-05-21", "Day of the Autonomous Region of the Azores"),
            ("2018-05-22", "Municipal Holiday of Leiria"),
            ("2018-05-23", "Municipal Holiday of Portalegre"),
            ("2018-05-31", "Corpus Christi"),
            ("2018-06-10", "Day of Portugal, Camões, and the Portuguese Communities"),
            ("2018-06-13", "Saint Anthony's Day"),
            ("2018-06-24", "Saint John's Day"),
            ("2018-06-29", "Saint Peter's Day"),
            ("2018-07-01", "Day of the Autonomous Region of Madeira and the Madeiran Communities"),
            ("2018-07-04", "Saint Elizabeth's Day"),
            ("2018-08-15", "Assumption Day"),
            ("2018-08-20", "Feast of Our Lady of Sorrows"),
            ("2018-08-22", "Feast of Our Lady of Graces"),
            ("2018-09-07", "Municipal Holiday of Faro"),
            ("2018-09-15", "Bocage Day"),
            ("2018-09-21", "Saint Matthew's Day"),
            ("2018-10-05", "Republic Day"),
            ("2018-11-01", "All Saints' Day"),
            ("2018-11-27", "Municipal Holiday of Guarda"),
            ("2018-12-01", "Restoration of Independence Day"),
            ("2018-12-08", "Immaculate Conception"),
            ("2018-12-24", "Christmas Eve"),
            ("2018-12-25", "Christmas Day"),
            ("2018-12-26", "1st Octave; Second Day of Christmas"),
            ("2018-12-31", "New Year's Eve"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2018-01-01", "Новий рік"),
            ("2018-02-13", "Карнавал"),
            ("2018-03-19", "День Святого Йосипа"),
            ("2018-03-30", "Страсна пʼятниця"),
            ("2018-04-01", "Великдень"),
            ("2018-04-17", "День Богоматері Меркольської"),
            ("2018-04-25", "День свободи"),
            ("2018-05-01", "День праці"),
            ("2018-05-10", "Вознесіння Господнє"),
            ("2018-05-12", "День Святої Йоанни"),
            ("2018-05-21", "День автономного регіону Азорських островів"),
            ("2018-05-22", "День муніципалітету Лейрія"),
            ("2018-05-23", "День муніципалітету Порталегре"),
            ("2018-05-31", "Свято Тіла і Крові Христових"),
            ("2018-06-10", "День Португалії, Камоенса і португальських громад"),
            ("2018-06-13", "День Святого Антонія"),
            ("2018-06-24", "День Святого Івана"),
            ("2018-06-29", "День Святого Петра"),
            ("2018-07-01", "День автономного регіону Мадейра та мадейрських громад"),
            ("2018-07-04", "День Святої Єлизавети"),
            ("2018-08-15", "Внебовзяття Пресвятої Діви Марії"),
            ("2018-08-20", "День Богоматері Страждання"),
            ("2018-08-22", "День Богоматері Милосердя"),
            ("2018-09-07", "День муніципалітету Фару"),
            ("2018-09-15", "День Бокажі"),
            ("2018-09-21", "День Святого Матвія"),
            ("2018-10-05", "День Республіки"),
            ("2018-11-01", "День усіх святих"),
            ("2018-11-27", "День муніципалітету Гуарда"),
            ("2018-12-01", "День відновлення незалежності"),
            ("2018-12-08", "Непорочне зачаття Діви Марії"),
            ("2018-12-24", "Святий вечір"),
            ("2018-12-25", "Різдво Христове"),
            ("2018-12-26", "Другий день Різдва; Перша октава"),
            ("2018-12-31", "Переддень Нового року"),
        )
