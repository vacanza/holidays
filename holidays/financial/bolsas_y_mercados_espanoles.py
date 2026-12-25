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

from holidays.constants import HALF_DAY, PUBLIC
from holidays.groups import ChristianHolidays, InternationalHolidays
from holidays.helpers import tr
from holidays.observed_holiday_base import (
    ObservedHolidayBase,
    SAT_SUN_TO_NONE,
    SUN_TO_NEXT_MON,
)


class BolsasYMercadosEspanoles(ObservedHolidayBase, ChristianHolidays, InternationalHolidays):
    """Bolsas y Mercados Españoles (BME) holidays.

    References:
        [2000](https://web.archive.org/web/20040618185722/http://www.bolsamadrid.es/esp/bolsamadrid/calendario/anyo.asp?anyo=2000)
        [2001](https://web.archive.org/web/20011114223014/http://www.bolsamadrid.es/esp/bolsamadrid/calendario/anyo.asp?anyo=2001)
        [2002](https://web.archive.org/web/20020220043140/http://www.bolsamadrid.es/esp/bolsamadrid/calendario/anyo.asp?anyo=2002)
        [2003](https://web.archive.org/web/20030103134645/http://www.bolsamadrid.es/esp/bolsamadrid/calendario/anyo.asp)
        [2004](https://web.archive.org/web/20041207110853/http://www.bolsamadrid.es/esp/bolsamadrid/calendario/anyo.asp?anyo=2004)
        [2005](https://web.archive.org/web/20050924040818/http://www.bolsamadrid.es/esp/bolsamadrid/calendario/anyo.asp?anyo=2005)
        [2006](https://web.archive.org/web/20060829212853/http://www.bolsamadrid.es/esp/bolsamadrid/calendario/anyo.asp?anyo=2006)
        [2007](https://web.archive.org/web/20070117164434/http://www.bolsamadrid.es/esp/bolsamadrid/calendario/anyo.asp?anyo=2007)
        [2008](https://web.archive.org/web/20080110192922/http://www.bolsamadrid.es/esp/bolsamadrid/calendario/anyo.asp?anyo=2008)
        [2009](https://web.archive.org/web/20090220062314/http://www.bolsamadrid.es/esp/bolsamadrid/calendario/anyo.asp?anyo=2009)
        [2010](https://web.archive.org/web/20100614215309/http://www.bolsamadrid.es/esp/bolsamadrid/calendario/anyo.asp?anyo=2010)
        [2011](https://web.archive.org/web/20101225231710/http://www.bolsamadrid.es/esp/bolsamadrid/calendario/anyo.asp?anyo=2011)
        [2012](https://web.archive.org/web/20121114140924/http://www.bolsamadrid.es/ing/aspx/Inversores/Agenda/Calendario.aspx)
        [2013](https://web.archive.org/web/20131220023431/http://www.bolsamadrid.es/ing/aspx/Inversores/Agenda/Calendario.aspx)
        [2014](https://web.archive.org/web/20141224194955/http://www.bolsamadrid.es/ing/aspx/Inversores/Agenda/Calendario.aspx)
        [2015](https://web.archive.org/web/20150320055500/http://www.bolsamadrid.es/ing/aspx/Inversores/Agenda/Calendario.aspx)
        [2016](https://web.archive.org/web/20160422163937/http://www.bolsamadrid.es/ing/aspx/Inversores/Agenda/Calendario.aspx)
        [2017](https://web.archive.org/web/20170508172001/http://www.bolsamadrid.es/ing/aspx/Inversores/Agenda/Calendario.aspx)
        [2018](https://web.archive.org/web/20180731072453/http://www.bolsamadrid.es/ing/aspx/Inversores/Agenda/Calendario.aspx)
        [2019](https://web.archive.org/web/20190825063749/http://www.bolsamadrid.es/ing/aspx/Inversores/Agenda/Calendario.aspx)
        [2020](https://web.archive.org/web/20200929043214/http://www.bolsamadrid.es/ing/aspx/Inversores/Agenda/Calendario.aspx)
        [2021](https://web.archive.org/web/20211006222059/http://www.bolsamadrid.es/ing/aspx/Inversores/Agenda/Calendario.aspx)
        [2022](https://web.archive.org/web/20220519151137/https://www.bolsamadrid.es/ing/aspx/Inversores/Agenda/Calendario.aspx)
        [2023](https://web.archive.org/web/20230401165323/https://www.bolsasymercados.es/bme-exchange/es/Negociar/Calendario-Mercado)
        [2024](https://web.archive.org/web/20240530063923/https://www.bolsasymercados.es/bme-exchange/es/Negociar/Calendario-Mercado)
        [2025](https://web.archive.org/web/20250804221451/https://www.bolsasymercados.es/bme-exchange/es/Negociar/Calendario-Mercado)
        [2026](https://web.archive.org/web/20260217165615/https://www.bolsasymercados.es/bme-exchange/es/Negociar/Calendario-Mercado)
    """

    market = "XMAD"
    default_language = "es"
    supported_languages = ("ca", "en_US", "es", "fr", "th", "uk")
    start_year = 2000
    supported_categories = (HALF_DAY, PUBLIC)

    def __init__(self, *args, **kwargs) -> None:
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        kwargs.setdefault("observed_rule", SAT_SUN_TO_NONE)
        super().__init__(*args, **kwargs)

    def _is_year_end_closed(self) -> bool:
        """Return `True` if markets are closed on December 24 and 31, not just closing early."""
        return self._year <= 2010 or self._year == 2021

    def _populate_public_holidays(self) -> None:
        # New Year's Day.
        self._move_holiday(self._add_new_years_day(tr("Año Nuevo")))

        if self._year <= 2006:
            # Epiphany.
            self._move_holiday(self._add_epiphany_day(tr("Epifanía del Señor")))

        # Good Friday.
        self._add_good_friday(tr("Viernes Santo"))

        # Easter Monday.
        self._add_easter_monday(tr("Lunes de Pascua"))

        # Labor Day.
        self._move_holiday(self._add_labor_day(tr("Día del Trabajo")))

        if 2001 <= self._year <= 2004:
            self._move_holiday(
                # Assumption Day.
                self._add_assumption_of_mary_day(tr("Asunción de la Virgen")),
                rule=SUN_TO_NEXT_MON,
            )

        if self._year <= 2004:
            # National Day.
            self._move_holiday(self._add_columbus_day(tr("Fiesta Nacional de España")))

            if self._year != 2001:
                # All Saints' Day.
                self._move_holiday(self._add_all_saints_day(tr("Todos los Santos")))

            # Constitution Day.
            self._move_holiday(self._add_holiday_dec_6(tr("Día de la Constitución Española")))

            self._move_holiday(
                # Immaculate Conception.
                self._add_immaculate_conception_day(tr("Inmaculada Concepción"))
            )

        if self._is_year_end_closed():
            # Christmas Eve.
            self._move_holiday(self._add_christmas_eve(tr("Nochebuena")))

            # New Year's Eve.
            self._move_holiday(self._add_new_years_eve(tr("Nochevieja")))

        # Christmas Day.
        self._move_holiday(self._add_christmas_day(tr("Navidad")))

        # Saint Stephen's Day.
        self._move_holiday(self._add_christmas_day_two(tr("San Esteban")))

    def _populate_half_day_holidays(self) -> None:
        if self._is_year_end_closed():
            return None

        # %s (markets close at 14:00 CET).
        pause_label = tr("%s (los mercados cierran a las 14:00 CET)")

        self._move_holiday(
            # Christmas Eve.
            self._add_christmas_eve(self._format_holiday_name(pause_label, tr("Nochebuena")))
        )

        self._move_holiday(
            # New Year's Eve.
            self._add_new_years_eve(self._format_holiday_name(pause_label, tr("Nochevieja")))
        )


class XMAD(BolsasYMercadosEspanoles):
    pass


class BME(BolsasYMercadosEspanoles):
    pass
