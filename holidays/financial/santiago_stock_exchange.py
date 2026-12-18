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

from datetime import date

from holidays.calendars.gregorian import SEP, DEC, TUE, WED, THU
from holidays.constants import HALF_DAY, PUBLIC
from holidays.countries.chile import Chile
from holidays.helpers import tr


class SantiagoStockExchange(Chile):
    """Santiago Stock Exchange (Bolsa de Comercio de Santiago) holidays.

    The exchange is closed on Chilean national public holidays falling on weekdays,
    the December 31 bank holiday, and closes early at 13:00 CLT on Holy Thursday,
    Independence Day Eve (when not a public holiday or weekend), and Christmas Eve.

    References:
        * <https://www.bolsadesantiago.com/>
        * [Law 21.791 (Dec 31 bank holiday)](https://web.archive.org/web/20251219021727/https://www.bcn.cl/leychile/navegar?idNorma=1219578&idVersion=2025-12-17)
    """

    country = None  # type: ignore[assignment]
    market = "XSGO"
    parent_entity = Chile
    # Subdivisions and the BANK category are specific to the country entity.
    subdivisions = ()  # type: ignore[assignment]
    subdivisions_aliases = {}  # type: ignore[assignment]
    supported_categories = (HALF_DAY, PUBLIC)
    start_year = 2017

    def _populate_subdiv_holidays(self):
        pass

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        # Bank Holiday.
        self._add_holiday_dec_31(tr("Feriado bancario"))

        for dt in tuple(self.keys()):
            if dt.year == self._year and self._is_weekend(dt):
                self.pop(dt)

    def _populate_half_day_holidays(self):
        # %s (early close at 1:00 PM CLT).
        early_close_label = tr("%s (cierre a las 13:00 CLT)")

        self._add_holy_thursday(
            # Holy Thursday.
            self._format_holiday_name(early_close_label, tr("Jueves Santo"))
        )

        if self.observed and date(self._year, SEP, 17).weekday() in {TUE, WED, THU}:
            self._add_holiday_sep_17(
                self._format_holiday_name(
                    early_close_label,
                    # Independence Day Eve.
                    tr("Víspera de Fiestas Patrias"),
                )
            )

        if not self._is_weekend(DEC, 24):
            self._add_christmas_eve(
                self._format_holiday_name(
                    early_close_label,
                    # Christmas Eve.
                    tr("Víspera de Navidad"),
                )
            )


class XSGO(SantiagoStockExchange):
    pass


class BCS(SantiagoStockExchange):
    pass
