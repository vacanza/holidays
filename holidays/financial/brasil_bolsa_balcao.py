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

from holidays.calendars.gregorian import JUN, OCT
from holidays.groups import ChristianHolidays, InternationalHolidays, StaticHolidays
from holidays.helpers import tr
from holidays.observed_holiday_base import ObservedHolidayBase


class BrasilBolsaBalcao(
    ObservedHolidayBase, ChristianHolidays, InternationalHolidays, StaticHolidays
):
    """Brasil, Bolsa, Balcão holidays.

    References:
        * [Decreto n. 155-B, de 14.01.1890](https://web.archive.org/web/20241226133739/https://www2.camara.leg.br/legin/fed/decret/1824-1899/decreto-155-b-14-janeiro-1890-517534-publicacaooriginal-1-pe.html)
        * [Decreto n. 19.488, de 15.12.1930](https://web.archive.org/web/20241006041503/http://camara.leg.br/legin/fed/decret/1930-1939/decreto-19488-15-dezembro-1930-508040-republicacao-85201-pe.html)
        * [Decreto n. 22.647, de 17.04.1933](https://web.archive.org/web/20220414202918/https://www2.camara.leg.br/legin/fed/decret/1930-1939/decreto-22647-17-abril-1933-558774-publicacaooriginal-80337-pe.html)
        * [Lei n. 662, de 6.04.1949](https://web.archive.org/web/20240913060643/https://www2.camara.leg.br/legin/fed/lei/1940-1949/lei-662-6-abril-1949-347136-publicacaooriginal-1-pl.html)
        * [Lei n. 6.802, de 30.06.1980](https://web.archive.org/web/20250206215621/http://www.planalto.gov.br/ccivil_03/leis/L6802.htm)
        * [Lei Estadual n. 9.497, de 05.03.1997](https://web.archive.org/web/20261021061028/https://www.al.sp.gov.br/repositorio/legislacao/lei/1997/lei-9497-05.03.1997.html)
        * [Resolução n. 2.516, de 29.06.1998](https://web.archive.org/web/20250428203302/https://www.bcb.gov.br/pre/normativos/res/1998/pdf/res_2516_v2_P.pdf)
        * [Lei Municipal n. 13.707, de 07.01.2004](https://web.archive.org/web/20250519045554/http://legislacao.prefeitura.sp.gov.br/leis/lei-13707-de-7-de-janeiro-de-2004/consolidado)
        * [Lei n. 14.759, de 21.12.2023](https://web.archive.org/web/20250402234552/https://www2.camara.leg.br/legin/fed/lei/2023/lei-14759-21-dezembro-2023-795091-publicacaooriginal-170522-pl.html)
        * [Ofício Circular 002/2005-DG, de 10.01.2005](https://web.archive.org/web/20261211210903/https://www.b3.com.br/data/files/89/64/D4/EF/1F0B25107399EA25790D8AA8/002-2005DG.pdf)
        * [Ofício Circular 021/2017-DO, de 22.11.2017](https://web.archive.org/web/20261111115804/https://www.b3.com.br/data/files/78/01/95/E5/33AEF5103EE99DF5790D8AA8/OC%20021-2017-DO_Feriados%202018_v6_R2.pdf)
        * [Ofício Circular 049/2018-VOP, de 11.12.2018](https://web.archive.org/web/20181222173329/http://www.b3.com.br/data/files/AF/A3/17/B1/13E97610F157B776AC094EA8/OC%20049-2018-VOP%20Feriados%202019_v7%20R_2.pdf)
        * [Ofício Circular 072/2020-PRE, de 08.06.2020](https://web.archive.org/web/20200709164144/http://www.b3.com.br/data/files/0B/D3/7F/D1/83592710547B5127AC094EA8/OC%20072-2020%20PRE%20%20Funcionamento%20da%20B3%20em%2011_06%2009_07%20e%2020_11.pdf)
        * [Ofício Circular 150/2020-PRE, de 17.11.2020](https://web.archive.org/web/20201118140824/http://www.b3.com.br/data/files/EB/27/C1/88/D28D5710700BFA57AC094EA8/OC%20150-2020%20PRE%20Calendários%20de%20Feriados%202021_2022.pdf)
        * [Ofício Circular 018/2021-PRE, de 19.03.2021](https://web.archive.org/web/20250714060911/https://www.b3.com.br/data/files/B0/41/B1/E3/8BC48710A90ED387DC0D8AA8/OC%20018-2021%20PRE%20Funcionamento%20da%20B3%20em%20Feriados.pdf)
        * [Calendário de negociação da B3 2026](https://web.archive.org/web/20261110210055/https://www.b3.com.br/pt_br/noticias/calendario-de-negociacao-da-b3-confira-o-funcionamento-da-bolsa-em-2026.htm)

    Historical data:
        * [Feriados ANBIMA 2001-2099](https://web.archive.org/web/20241209033536/https://www.anbima.com.br/feriados/)
        * [Calendario de negociação B3](https://web.archive.org/web/20250126154858/https://www.b3.com.br/pt_br/solucoes/plataformas/puma-trading-system/para-participantes-e-traders/calendario-de-negociacao/feriados/)
        * [Séries Históricas B3 (COTAHIST files, from 1986)](https://web.archive.org/web/20261124010733/https://www.b3.com.br/pt_br/market-data-e-indices/servicos-de-dados/market-data/historico/mercado-a-vista/series-historicas/)
    """

    market = "BVMF"
    default_language = "pt_BR"
    supported_languages = ("en_US", "pt_BR", "uk")
    # Decreto n. 155-B, de 14.01.1890
    # Curiously enough, 1890 is also the year of foundation of the
    # São Paulo Stock Exchange, which would later become the B3.
    start_year = 1890

    def __init__(self, *args, **kwargs) -> None:
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        StaticHolidays.__init__(self, BrasilBolsaBalcaoStaticHolidays)
        super().__init__(*args, **kwargs)

    def _populate_public_holidays(self):
        # Universal Fraternization Day.
        self._add_new_years_day(tr("Confraternização Universal"))

        # add São Paulo holidays until 2021
        # B3 used to close on local + national holidays, but switched
        # to national only in 2022 (Ofício Circular 150/2020-PRE, de 17.11.2020).
        if 1986 <= self._year <= 2021:
            # São Paulo City Anniversary.
            name = tr("Aniversário da Cidade de São Paulo")
            # In 1989, the holiday was moved to Monday, Jan 23: COTAHIST files show
            # no trading session that day and a regular one on Jan 25.
            if self._year == 1989:
                self._add_holiday_jan_23(name)
            else:
                self._add_holiday_jan_25(name)

            # On the first COVID year, São Paulo moved the holidays of Jul 9 and Nov 20 to May
            # B3 traded on days that it would originally be closed (Ofício Circular 072/2020-PRE).
            # In 2021, B3 kept the original dates (Ofício Circular 018/2021-PRE).
            # Lei Estadual n. 9.497, de 05.03.1997
            # not 2020, due to COVID
            if self._year >= 1997 and self._year != 2020:
                # Constitutionalist Revolution.
                self._add_holiday_jul_9(tr("Revolução Constitucionalista"))

            # Lei Municipal n. 13.707, de 07.01.2004
            # not 2020, due to COVID; during the period it was a local holiday.
            if self._year >= 2004 and self._year != 2020:
                # Black Awareness Day.
                self._add_holiday_nov_20(tr("Consciência Negra"))

        # Carnival.
        carnival_name = tr("Carnaval")
        self._add_carnival_monday(carnival_name)
        self._add_carnival_tuesday(carnival_name)

        # Ash Wednesday until 1996.
        # COTAHIST files, which start in 1986, show no trading session on Ash Wednesday
        # There's no official record on why it stopped in 1996
        if 1986 <= self._year <= 1996:
            # Ash Wednesday.
            self._add_ash_wednesday(tr("Quarta-feira de Cinzas"))

        # Resolução n. 2.516, de 29.06.1998
        if self._year <= 1999:
            # Holy Thursday.
            self._add_holy_thursday(tr("Quinta-feira Santa"))

        # Good Friday.
        self._add_good_friday(tr("Sexta-feira Santa"))

        # Tiradentes' Day was revoked by president Getúlio Vargas in
        # december of 1930, through Decreto n. 19.488, but reinstated
        # by the same president in 1933, through Decreto n. 22.647.
        if self._year not in {1931, 1932}:
            # Tiradentes' Day.
            self._add_holiday_apr_21(tr("Tiradentes"))

        if self._year >= 1925:
            # Worker's Day.
            self._add_labor_day(tr("Dia do Trabalhador"))

        # Corpus Christi.
        self._add_corpus_christi_day(tr("Corpus Christi"))

        # Independence Day.
        self._add_holiday_sep_7(tr("Independência do Brasil"))

        # Lei n. 6.802, de 30.06.1980
        if self._year >= 1980:
            # Our Lady of Aparecida.
            self._add_holiday_oct_12(tr("Nossa Senhora Aparecida"))

        # All Souls' Day.
        self._add_all_souls_day(tr("Finados"))

        # Republic Proclamation Day.
        self._add_holiday_nov_15(tr("Proclamação da República"))

        # Lei n. 14.759, de 21.12.2023
        if self._year >= 2024:
            # National Day of Zumbi and Black Awareness.
            self._add_holiday_nov_20(tr("Dia Nacional de Zumbi e da Consciência Negra"))

        if self._year >= 1922:
            # Christmas Day.
            self._add_christmas_day(tr("Natal"))

        # Reconciliation to B3's COTAHIST files
        # Moved start to 1986 to match exchange records.
        # COTAHIST files show no trading session on Christmas Eve
        # and on the last business day of the year.
        if self._year >= 1986:
            # Christmas Eve.
            self._add_christmas_eve(tr("Véspera de Natal"))
            # Ofício Circular 021/2017-DO, de 22.11.2017
            self._add_holiday(
                # Last Business Day of the Year.
                tr("Último dia útil do ano"),
                self._get_next_workday(self._next_year_new_years_day, -1),
            )


class BVMF(BrasilBolsaBalcao):
    pass


class B3(BrasilBolsaBalcao):
    pass


class BrasilBolsaBalcaoStaticHolidays:
    """Brasil, Bolsa, Balcão special holidays.

    References:
        * [Lei n. 4.737, de 15.07.1965](https://web.archive.org/web/20261123215937/https://www2.camara.leg.br/legin/fed/lei/1960-1969/lei-4737-15-julho-1965-356297-publicacaooriginal-1-pl.html)
        * [Constituição da República Federativa do Brasil, de 05.10.1988](https://web.archive.org/web/20261113034639/https://www2.camara.leg.br/legin/fed/consti/1988/constituicao-1988-5-outubro-1988-322142-publicacaooriginal-1-pl.html)
        * [Lei n. 8.713, de 30.09.1993](https://web.archive.org/web/20250911152836/https://www2.camara.leg.br/legin/fed/lei/1993/lei-8713-30-setembro-1993-496757-publicacaooriginal-1-pl.html)
        * [Decreto n. 2.012, de 24.09.1996](https://web.archive.org/web/20260818031054/http://www.planalto.gov.br/ccivil_03/decreto/1996/d2012.htm)
        * [Ofício Circular 037/2014-DP, de 29.05.2014](https://web.archive.org/web/20261211210841/https://www.b3.com.br/data/files/50/C4/03/99/F01B25107399EA25790D8AA8/037-2014DP.pdf)
    """

    # General Election Day.
    name_general_election_day = tr("Dia de eleições gerais")

    # Municipal Election Day.
    name_municipal_election_day = tr("Dia de eleições municipais")

    # FIFA World Cup 2014 Opening Match.
    name_world_cup_opening_match = tr("Jogo de abertura da Copa do Mundo FIFA 2014")

    special_public_holidays = {
        # Lei n. 4.737, de 15.07.1965 (art. 380), and the Constitution of 1988
        # (art. 28), which held the election 90 days before the mandates ended.
        1990: (OCT, 3, name_general_election_day),
        # Lei n. 4.737, de 15.07.1965 (art. 380), and Lei n. 8.713, de 30.09.1993
        1994: (OCT, 3, name_general_election_day),
        # Decreto n. 2.012, de 24.09.1996
        1996: (OCT, 3, name_municipal_election_day),
        # Ofício Circular 037/2014-DP, de 29.05.2014
        2014: (JUN, 12, name_world_cup_opening_match),
    }
