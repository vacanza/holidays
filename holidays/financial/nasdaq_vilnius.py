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

from holidays.calendars.gregorian import FEB, JAN, JUL, JUN, MAR, MAY, NOV, OCT
from holidays.countries.lithuania import Lithuania
from holidays.groups import StaticHolidays
from holidays.helpers import tr


class NasdaqVilnius(Lithuania, StaticHolidays):
    """Nasdaq Vilnius (XLIT) holidays.

    Nasdaq Vilnius closes on Lithuanian public holidays that fall on weekdays,
    as well as Good Friday, Ascension Day, and New Year's Eve.

    For 2008, see the official Nasdaq Baltic calendar linked in
    NasdaqVilniusStaticHolidays. The references below provide historical
    trading calendar evidence from 2009 through 2026.

    References:
        * [Trading Day Structure and Phases](https://web.archive.org/web/20261010164412/https://nasdaqbaltic.com/market-information/trading-day/)
        * [2009-2010](https://web.archive.org/web/20091019190702/http://www.nasdaqomxbaltic.com/en/news/trading-holidays)
        * [2011](https://web.archive.org/web/20110531015658/http://www.nasdaqomxbaltic.com/en/news/trading-holidays/)
        * [2012](https://web.archive.org/web/20120318163248/http://www.nasdaqomxbaltic.com/market/?pg=calendar&holidays=1&lang=en)
        * [2013](https://web.archive.org/web/20130204231355/http://www.nasdaqomxbaltic.com/market/?pg=calendar&holidays=1&lang=en)
        * [2014](https://web.archive.org/web/20140108061452/http://www.nasdaqomxbaltic.com/market/?pg=calendar&holidays=1&lang=en)
        * [2015](https://web.archive.org/web/20150325000400/http://www.nasdaqomxbaltic.com/market/?pg=calendar&holidays=1&lang=lt)
        * [2016](https://web.archive.org/web/20160414031535/http://www.nasdaqbaltic.com/market/?pg=calendar&holidays=1&lang=lt)
        * [2017](https://web.archive.org/web/20170126044936/http://www.nasdaqbaltic.com/market/?pg=calendar&holidays=1&lang=lt)
        * [2018](https://web.archive.org/web/20180208125519/http://www.nasdaqbaltic.com/market/?pg=calendar&holidays=1&lang=et)
        * [2019](https://web.archive.org/web/20191016141324/https://www.nasdaqbaltic.com/statistics/lt/calendar?filter=1&from=2019-01-01&to=2019-12-31&category=3)
        * [2020](https://web.archive.org/web/20200409222946/https://nasdaqbaltic.com/statistics/en/calendar?holidays=1)
        * [2021](https://web.archive.org/web/20211206223540/https://nasdaqbaltic.com/statistics/en/calendar?holidays=1)
        * [2022](https://web.archive.org/web/20221205065109/https://www.nasdaqbaltic.com/statistics/en/calendar?holidays=1)
        * [2023](https://web.archive.org/web/20231210125418/https://www.nasdaqbaltic.com/statistics/en/calendar?holidays=1)
        * [2024](https://web.archive.org/web/20241203052551/https://nasdaqbaltic.com/statistics/en/calendar?holidays=1)
        * [2025](https://web.archive.org/web/20251211024604/https://www.nasdaqbaltic.com/statistics/en/calendar?holidays=1)
        * [Trading Calendar (2026)](https://web.archive.org/web/20261205085920/https://nasdaqbaltic.com/statistics/en/calendar?holidays=1)
    """

    country = None  # type: ignore[assignment]
    market = "XLIT"
    parent_entity = Lithuania
    start_year = 2008

    def __init__(self, *args, **kwargs) -> None:
        StaticHolidays.__init__(self, NasdaqVilniusStaticHolidays)
        super().__init__(*args, **kwargs)

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        # Good Friday.
        self._add_good_friday(tr("Didysis penktadienis"))

        # Ascension Day.
        self._add_ascension_thursday(tr("Šeštinės"))

        # New Year's Eve.
        self._add_new_years_eve(tr("Naujųjų metų išvakarės"))


class XLIT(NasdaqVilnius):
    pass


class NasdaqVilniusStaticHolidays:
    """Nasdaq Vilnius special holidays.

    References:
        * [2008](https://nasdaqbaltic.com/statistics/lt/calendar?filter=1&from=2008-01-01&to=2008-12-31&category=3)
        * [2009](https://nasdaqbaltic.com/statistics/lt/calendar?filter=1&from=2009-01-01&to=2009-12-31&category=3)
        * [2010](https://nasdaqbaltic.com/statistics/lt/calendar?filter=1&from=2010-01-01&to=2010-12-31&category=3)
        * [2011](https://nasdaqbaltic.com/statistics/lt/calendar?filter=1&from=2011-01-01&to=2011-12-31&category=3)
    """

    # Non-trading day.
    name_non_trading_day = tr("Neprekybos diena")

    # Transferred rest days did not create Saturday trading sessions.
    special_public_holidays = {
        2008: (
            (FEB, 18, name_non_trading_day),
            (MAR, 10, name_non_trading_day),
            (MAR, 25, name_non_trading_day),
            (MAY, 2, name_non_trading_day),
            (MAY, 5, name_non_trading_day),
            (JUN, 23, name_non_trading_day),
            (JUL, 7, name_non_trading_day),
            (NOV, 3, name_non_trading_day),
        ),
        2009: (JAN, 2, name_non_trading_day),
        2010: (
            (FEB, 15, name_non_trading_day),
            (MAR, 12, name_non_trading_day),
            (JUN, 25, name_non_trading_day),
            (JUL, 5, name_non_trading_day),
        ),
        2011: (OCT, 31, name_non_trading_day),
    }
