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

from holidays.calendars.gregorian import JAN
from holidays.constants import HALF_DAY, PUBLIC
from holidays.countries.mauritius import Mauritius
from holidays.groups import StaticHolidays
from holidays.helpers import tr


class StockExchangeOfMauritius(Mauritius):
    """Stock Exchange of Mauritius (SEM) holidays.

    The exchange is closed on Mauritian public holidays falling on weekdays,
    and closes early at 12:00 p.m. MUT (GMT+4) on Christmas Eve and New Year's Eve.

    References:
        * [2020](https://web.archive.org/web/20200921182913/https://www.stockexchangeofmauritius.com/about-us/market-holidays)
        * [2021-2022](https://web.archive.org/web/20211018005858/https://www.stockexchangeofmauritius.com/about-us/market-holidays)
        * [2022-2023](https://web.archive.org/web/20221208154619/https://www.stockexchangeofmauritius.com/about-us/market-holidays)
        * [2023-2024](https://web.archive.org/web/20231224062058/https://www.stockexchangeofmauritius.com/about-us/market-holidays)
        * [2024](https://web.archive.org/web/20241114151246/https://www.stockexchangeofmauritius.com/about-us/trading-holidays)
        * [2025](https://web.archive.org/web/20250406022729/https://www.stockexchangeofmauritius.com/about-us/trading-settlement-holidays)
        * [2026-2027](https://web.archive.org/web/20261228185156/https://www.stockexchangeofmauritius.com/about-us/trading-settlement-holidays)
    """

    country = None  # type: ignore[assignment]
    market = "XMAU"
    parent_entity = Mauritius
    supported_categories: tuple[str, ...] = (HALF_DAY, PUBLIC)  # type: ignore[assignment]
    start_year = 2020

    def __init__(self, *args, **kwargs):
        StaticHolidays.__init__(self, StockExchangeOfMauritiusStaticHolidays)
        super().__init__(*args, **kwargs)

    def _populate_common_holidays(self):
        super()._populate_common_holidays()

        for dt in tuple(self.keys()):
            if dt.year == self._year and self._is_weekend(dt):
                self.pop(dt)

    def _populate_half_day_holidays(self):
        # %s (markets close at 12:00 p.m. MUT).
        early_close_label = tr("%s (markets close at 12:00 p.m. MUT)")

        # Christmas Eve.
        self._add_christmas_eve(self._format_holiday_name(early_close_label, tr("Christmas Eve")))

        # New Year's Eve.
        self._add_new_years_eve(self._format_holiday_name(early_close_label, tr("New Year's Eve")))


class XMAU(StockExchangeOfMauritius):
    pass


class SEM(StockExchangeOfMauritius):
    pass


class StockExchangeOfMauritiusStaticHolidays:
    """Stock Exchange of Mauritius (SEM) special holidays.

    References:
        * [2022-2023](https://web.archive.org/web/20221208154619/https://www.stockexchangeofmauritius.com/about-us/market-holidays)
        * [2023-2024](https://web.archive.org/web/20231224062058/https://www.stockexchangeofmauritius.com/about-us/market-holidays)
    """

    # New Year's Day.
    new_years_day = tr("New Year's Day")

    special_public_holidays = {
        2022: (JAN, 3, new_years_day),
        2023: (JAN, 3, new_years_day),
    }
