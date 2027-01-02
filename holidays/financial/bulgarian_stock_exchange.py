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
from holidays.countries.bulgaria import Bulgaria


class BulgarianStockExchange(Bulgaria):
    """Bulgarian Stock Exchange (BSE) holidays.

    The exchange observes Bulgarian public holidays falling on weekdays (Monday to Friday).

    References:
        * <https://www.bse-sofia.bg/>
        * [Bulgarian public holidays](https://web.archive.org/web/20240814165123/https://www.parliament.bg/bg/24)
        * [Working days and weekends calendar](https://web.archive.org/web/20250916112151/https://kik-info.com/spravochnik/calendar/2025/)
    """

    country = None  # type: ignore[assignment]
    market = "XBUL"
    parent_entity = Bulgaria
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2017

    def _populate_common_holidays(self):
        existing_dates = set(self.keys())
        super()._populate_common_holidays()

        for dt in tuple(self.keys()):
            if dt not in existing_dates and dt.year == self._year and self._is_weekend(dt):
                self.pop(dt)


class XBUL(BulgarianStockExchange):
    pass
