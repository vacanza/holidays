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

from holidays.constants import PUBLIC
from holidays.countries.slovakia import Slovakia
from holidays.helpers import tr


class BratislavaStockExchange(Slovakia):
    """Bratislava Stock Exchange (BSSE) holidays.

    The exchange is closed on Slovak public holidays falling on weekdays,
    as well as on New Year's Eve.

    References:
        * [2023](https://web.archive.org/web/20230617000423/https://www.bsse.sk/bcpb/en/trading-days/)
        * [2024-2025](https://web.archive.org/web/20241107073116/https://www.bsse.sk/bcpb/o-trhu/obchodne-dni/)
        * [2025-2026](https://web.archive.org/web/20251210045048/https://www.bsse.sk/bcpb/en/trading-days/)
        * [2026-2027](https://web.archive.org/web/20261224151741/https://www.bsse.sk/bcpb/en/trading-days/)
    """

    country = None  # type: ignore[assignment]
    market = "XBRA"
    parent_entity = Slovakia
    # The regions and the SCHOOL and WORKDAY categories are specific to the country entity.
    subdivisions = ()  # type: ignore[assignment]
    subdivisions_aliases = {}  # type: ignore[assignment]
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2023

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        # New Year's Eve.
        self._add_new_years_eve(tr("Silvester"))


class XBRA(BratislavaStockExchange):
    pass


class BSSE(BratislavaStockExchange):
    pass
