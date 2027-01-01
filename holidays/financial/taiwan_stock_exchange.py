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

from holidays.calendars.gregorian import JUL, AUG, SEP, OCT, _timedelta
from holidays.constants import PUBLIC
from holidays.countries.taiwan import Taiwan
from holidays.groups import StaticHolidays
from holidays.helpers import tr
from holidays.observed_holiday_base import SAT_TO_PREV_WORKDAY, SUN_TO_NEXT_WORKDAY


class TaiwanStockExchange(Taiwan):
    """Taiwan Stock Exchange (TWSE) holidays.

    References:
        [2008](https://web.archive.org/web/20080914083538/http://www.twse.com.tw/en/trading/trading_days.php)
        [2009](https://web.archive.org/web/20090414134906/http://www.twse.com.tw/en/trading/trading_days.php)
        [2010](https://web.archive.org/web/20100215175517/http://www.twse.com.tw/en/trading/trading_days.php)
        [2011](https://web.archive.org/web/20110410195932/http://www.twse.com.tw/en/trading/trading_days.php)
        [2012](https://web.archive.org/web/20120422140748/http://www.twse.com.tw/en/trading/trading_days.php)
        [2014](https://web.archive.org/web/20140220080914/http://www.twse.com.tw/en/trading/trading_days.php)
        [2015](https://web.archive.org/web/20150318064934/http://www.twse.com.tw/en/trading/trading_days.php)
        [2016](https://web.archive.org/web/20160320195836/http://www.twse.com.tw/en/trading/trading_days.php)
        [2017](https://web.archive.org/web/20170410051039/http://www.twse.com.tw/en/trading/trading_days.php)
        [2026](https://web.archive.org/web/20260621165435/https://www.twse.com.tw/en/trading/holiday.html)
    """

    country = None  # type: ignore[assignment]
    market = "XTAI"
    parent_entity = Taiwan
    supported_categories: tuple[str, ...] = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2008
    # %s (Adjusted Holiday).
    observed_label = tr("%s（調整放假）")
    # %s (Adjusted Holiday, estimated).
    observed_estimated_label = tr("%s（調整放假，推定）")

    def __init__(self, *args, **kwargs):
        StaticHolidays.__init__(self, TaiwanStockExchangeStaticHolidays)
        super().__init__(*args, **kwargs)

    def _populate_common_holidays(self):
        super()._populate_common_holidays()

        if self._year <= 2025:
            # Labor Day.
            may_1 = self._add_labor_day(tr("勞動節"))
            # In 2010, May 1 was a Saturday and the market was open on Friday, April 30.
            if self._year != 2010:
                self._add_observed(may_1, rule=SAT_TO_PREV_WORKDAY + SUN_TO_NEXT_WORKDAY)

        # No Trading (Market opens only for Clearing & Settlement).
        name = tr("無交易（僅辦理結算交割）")
        dt = _timedelta(self._chinese_new_year, -1)
        for _ in range(2):
            dt = self._get_next_workday(dt, -1)
            self._add_holiday(name, dt)


class XTAI(TaiwanStockExchange):
    pass


class TWSE(TaiwanStockExchange):
    pass


class TaiwanStockExchangeStaticHolidays:
    """Taiwan Stock Exchange (TWSE) special holidays.

    The market is closed for the whole day when Taipei City government offices are closed
    for the day or for the morning because of a typhoon.

    References:
        * [Closing rules](https://www.twse.com.tw/zh/clearing/suspended.html)

    Trading days in the months with typhoon closures:
        * [2008-07](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20080701&response=html)
        * [2008-09](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20080901&response=html)
        * [2009-08](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20090801&response=html)
        * [2012-08](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20120801&response=html)
        * [2013-08](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20130801&response=html)
        * [2014-07](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20140701&response=html)
        * [2015-07](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20150701&response=html)
        * [2015-09](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20150901&response=html)
        * [2016-07](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20160701&response=html)
        * [2016-09](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20160901&response=html)
        * [2019-08](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20190801&response=html)
        * [2019-09](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20190901&response=html)
        * [2023-08](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20230801&response=html)
        * [2024-07](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20240701&response=html)
        * [2024-10](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20241001&response=html)
        * [2026-07](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20260701&response=html)
        * [2026-10](https://www.twse.com.tw/rwd/en/afterTrading/FMTQIK?date=20261001&response=html)
    """

    # Market Closed due to Typhoon.
    typhoon = tr("颱風休市")

    special_public_holidays = {
        2008: (
            (JUL, 28, typhoon),
            (SEP, 29, typhoon),
        ),
        2009: (AUG, 7, typhoon),
        2012: (AUG, 2, typhoon),
        2013: (AUG, 21, typhoon),
        2014: (JUL, 23, typhoon),
        2015: (
            (JUL, 10, typhoon),
            (SEP, 29, typhoon),
        ),
        2016: (
            (JUL, 8, typhoon),
            (SEP, 27, typhoon),
            (SEP, 28, typhoon),
        ),
        2019: (
            (AUG, 9, typhoon),
            (SEP, 30, typhoon),
        ),
        2023: (AUG, 3, typhoon),
        2024: (
            (JUL, 24, typhoon),
            (JUL, 25, typhoon),
            (OCT, 2, typhoon),
            (OCT, 3, typhoon),
            (OCT, 31, typhoon),
        ),
        2026: (
            (JUL, 10, typhoon),
            (OCT, 23, typhoon),
        ),
    }
