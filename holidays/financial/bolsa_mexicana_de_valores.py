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

from holidays.calendars.gregorian import SEP
from holidays.countries.mexico import Mexico
from holidays.groups import StaticHolidays
from holidays.helpers import tr


class BolsaMexicanaDeValores(Mexico, StaticHolidays):
    """Bolsa Mexicana de Valores (BMV) holidays.

    References:
        * <https://web.archive.org/web/20260217214228/https://www.bmv.com.mx/es/grupo-bmv/calendario-de-dias-festivos>

    Historical data:
        * [2001](https://web.archive.org/web/20010609142152/http://www.bmv.com.mx/bmv/calendario.html)
        * [2002](https://web.archive.org/web/20021210142656/http://bmv.com.mx/BMV/HTML/sec1_diasnolabora.html)
        * [2003](https://web.archive.org/web/20031203014342/http://bmv.com.mx/BMV/HTML/sec1_diasnolabora.html)
        * [2004](https://web.archive.org/web/20041208225025/http://bmv.com.mx/BMV/HTML/sec1_diasnolabora.html)
        * [2005](https://web.archive.org/web/20051210114324/http://bmv.com.mx/BMV/HTML/sec1_diasnolabora.html)
        * [2006](https://web.archive.org/web/20060219160628/http://bmv.com.mx/BMV/HTML/sec1_diasnolabora.html)
        * [2007](https://web.archive.org/web/20071111015732/http://bmv.com.mx/wb3/wb/BMV/BMV_calendario_de_dias_festivos)
        * [2008](https://web.archive.org/web/20081206060322/http://bmv.com.mx/wb3/wb/BMV/BMV_calendario_de_dias_festivos)
        * [2009](https://web.archive.org/web/20091001053822/http://bmv.com.mx/wb3/wb/BMV/BMV_calendario_de_dias_festivos)
        * [2010](https://web.archive.org/web/20101018003727/http://bmv.com.mx/wb3/wb/BMV/BMV_calendario_de_dias_festivos)
        * [2011](https://web.archive.org/web/20111030174959/http://bmv.com.mx/wb3/wb/BMV/BMV_calendario_de_dias_festivos)
        * [2012](https://web.archive.org/web/20121124175114/http://bmv.com.mx/wb3/wb/BMV/BMV_calendario_de_dias_festivos)
        * [2013](https://web.archive.org/web/20131125224718/http://bmv.com.mx/wb3/wb/BMV/BMV_calendario_de_dias_festivos)
        * [2014](https://web.archive.org/web/20151002034151/https://www.bmv.com.mx/es/grupo-bmv/calendario-de-dias-festivos)
        * [2015](https://web.archive.org/web/20151002034151/https://www.bmv.com.mx/es/grupo-bmv/calendario-de-dias-festivos)
        * [2016](https://web.archive.org/web/20161018231815/https://www.bmv.com.mx/es/grupo-bmv/calendario-de-dias-festivos)
        * [2017](https://web.archive.org/web/20171102043000/https://www.bmv.com.mx/es/grupo-bmv/calendario-de-dias-festivos)
        * [2018](https://web.archive.org/web/20181104081233/https://www.bmv.com.mx/es/grupo-bmv/calendario-de-dias-festivos)
        * [2019](https://web.archive.org/web/20191113083233/http://www.bmv.com.mx/es/grupo-bmv/calendario-de-dias-festivos)
        * [2020](https://web.archive.org/web/20201027043731/http://www.bmv.com.mx/es/grupo-bmv/calendario-de-dias-festivos)
        * [2021](https://web.archive.org/web/20210105213246/http://www.bmv.com.mx/es/grupo-bmv/calendario-de-dias-festivos)
        * [2022](https://web.archive.org/web/20220427200741/http://www.bmv.com.mx/es/grupo-bmv/calendario-de-dias-festivos)
        * [2023](https://web.archive.org/web/20231205095710/https://www.bmv.com.mx/es/grupo-bmv/calendario-de-dias-festivos)
        * [2024](https://web.archive.org/web/20241227124527/https://www.bmv.com.mx/es/grupo-bmv/calendario-de-dias-festivos)
        * [2025](https://web.archive.org/web/20251008103743/https://www.bmv.com.mx/es/grupo-bmv/calendario-de-dias-festivos)
        * [2026](https://web.archive.org/web/20260217214228/https://www.bmv.com.mx/es/grupo-bmv/calendario-de-dias-festivos)
    """

    country = None  # type: ignore[assignment]
    market = "XMEX"
    parent_entity = Mexico
    start_year = 2001

    def __init__(self, *args, **kwargs):
        StaticHolidays.__init__(self, BolsaMexicanaDeValoresStaticHolidays)
        super().__init__(*args, **kwargs)

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        # Maundy Thursday.
        self._add_holy_thursday(tr("Jueves Santo"))

        # Good Friday.
        self._add_good_friday(tr("Viernes Santo"))

        if self._year >= 2006:
            # Day of the Dead.
            self._add_holiday_nov_2(tr("Día de Muertos"))

        # Bank Employee Day.
        self._add_holiday_dec_12(tr("Día del Empleado Bancario"))


class XMEX(BolsaMexicanaDeValores):
    pass


class BMV(BolsaMexicanaDeValores):
    pass


class BolsaMexicanaDeValoresStaticHolidays:
    """Bolsa Mexicana de Valores (BMV) special holidays.

    References:
        * [Bicentennial of Mexican Independence](https://web.archive.org/web/20260622174254/https://www.eleconomista.com.mx/mercados/BMV-cerrara-16-y-17-de-septiembre-20100913-0030.html)
    """

    special_public_holidays = {
        # Bicentennial of Mexican Independence (Bridge day).
        2010: (SEP, 17, tr("Bicentenario de la Independencia de México (Día Puente)")),
    }
