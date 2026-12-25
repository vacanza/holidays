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

from holidays.countries.romania import Romania
from holidays.helpers import tr


class BucharestStockExchange(Romania):
    """Bucharest Stock Exchange (BVB) holidays.

    The exchange is closed on Romanian legal public holidays falling on weekdays,
    as well as Christmas Eve (December 24) and New Year's Eve (December 31).

    References:
        * <https://web.archive.org/web/20261218083418/https://www.bvb.ro/TradingAndStatistics/TradingSessionSchedule>
        * <https://web.archive.org/web/20141215113719/http://www.bvb.ro/TradingAndStatistics/TradingSessionSchedule>
    """

    country = None  # type: ignore[assignment]
    market = "XBSE"
    parent_entity = Romania
    start_year = 2014

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        # Christmas Eve.
        self._add_christmas_eve(tr("Ajunul Crăciunului"))

        # New Year's Eve.
        self._add_new_years_eve(tr("Ajunul Anului Nou"))


class XBSE(BucharestStockExchange):
    pass


class BVB(BucharestStockExchange):
    pass
