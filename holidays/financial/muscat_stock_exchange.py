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

from holidays.calendars.gregorian import FEB, APR, OCT
from holidays.constants import PUBLIC
from holidays.countries.oman import Oman
from holidays.groups import StaticHolidays
from holidays.helpers import tr


class MuscatStockExchange(Oman):
    """Muscat Stock Exchange (MSX) holidays.

    Formerly Muscat Securities Market (MSM). MSX follows the Oman public holidays and trades
    from Sunday to Thursday.

    References:
        * [Trading Info](https://web.archive.org/web/20261213124529/https://www.msx.om/page.aspx?b1=Trading&b2=Trading-Info&mi=3&ti=Trading-Info)
    """

    country = None  # type: ignore[assignment]
    market = "XMUS"
    parent_entity = Oman
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2014

    def __init__(self, *args, **kwargs):
        StaticHolidays.__init__(self, MuscatStockExchangeStaticHolidays)
        super().__init__(*args, **kwargs)

    def _populate_common_holidays(self):
        super()._populate_common_holidays()

        for dt in tuple(self.keys()):
            if self._is_weekend(dt):
                self.pop(dt)


class XMUS(MuscatStockExchange):
    pass


class MSX(MuscatStockExchange):
    pass


class MuscatStockExchangeStaticHolidays:
    """Muscat Stock Exchange (MSX) special holidays.

    References:
        * [April 2019 trading cancellation](https://web.archive.org/web/20261216152508/https://www.omanobserver.om/ampArticle/33867)
        * [Cyclone Shaheen 2021](https://web.archive.org/web/20261213124308/https://timesofoman.com/article/107442-cyclone-shaheen-two-days-holiday-declared-in-oman)
        * [MSX Closure 2021](https://web.archive.org/web/20261213124302/https://www.mubasher.info/news/21256293/)
        * [Weather 2024](https://web.archive.org/web/20261213124306/https://www.omanobserver.om/article/1149504/oman/weather/monday-declared-official-holiday-due-to-weather-conditions)
    """

    # Market Closure.
    market_closure = tr("إغلاق السوق")

    special_public_holidays = {
        2019: (APR, 11, market_closure),
        2021: (
            (OCT, 3, market_closure),
            (OCT, 4, market_closure),
        ),
        2024: (FEB, 12, market_closure),
    }
