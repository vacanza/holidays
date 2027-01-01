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

from holidays.calendars.gregorian import JAN, FEB, MAY
from holidays.financial.shanghai_stock_exchange import ShanghaiStockExchange
from holidays.helpers import tr


class ShanghaiFuturesExchange(ShanghaiStockExchange):
    """Shanghai Futures Exchange (SHFE) holidays.

    Mainland China futures exchanges close on the same days as the stock exchanges, so this
    class reuses the Shanghai Stock Exchange calendar and adds the SHFE closures of 2003-2005
    that it does not include.

    The night session belongs to the next trading day and is not held on the evening before
    a holiday closure. This class covers full-day closures only.

    References:
        * <https://www.shfe.com.cn/services/calenderandholidays/holiday/>

    Historical data:
        * [2003](https://www.shfe.com.cn/publicnotice/notice/200212/t20021214_783762.html)
        * [2003 changes](https://www.shfe.com.cn/publicnotice/notice/200304/t20030429_783837.html)
        * [2004](https://www.shfe.com.cn/publicnotice/notice/200312/t20031225_784078.html)
        * [2005](https://www.shfe.com.cn/publicnotice/notice/200412/t20041223_784575.html)
        * [2006](https://www.shfe.com.cn/publicnotice/notice/200512/t20051223_785122.html)
        * [2007](https://www.shfe.com.cn/publicnotice/notice/200612/t20061221_785782.html)
        * [2008](https://www.shfe.com.cn/publicnotice/notice/200712/t20071226_786474.html)
        * [2009](https://www.shfe.com.cn/publicnotice/notice/200812/t20081223_787009.html)
        * [2010](https://www.shfe.com.cn/publicnotice/notice/200912/t20091223_787612.html)
        * [2011](https://www.shfe.com.cn/publicnotice/notice/201012/t20101227_788124.html)
        * [2012](https://www.shfe.com.cn/publicnotice/notice/201112/t20111221_788769.html)
        * [2013](https://www.shfe.com.cn/publicnotice/notice/201212/t20121221_789366.html)
        * [2014](https://www.shfe.com.cn/publicnotice/notice/201312/t20131224_790109.html)
        * [2015](https://www.shfe.com.cn/publicnotice/notice/201412/t20141224_790742.html)
        * [2015 changes](https://www.shfe.com.cn/publicnotice/notice/201506/t20150604_791001.html)
        * [2016](https://www.shfe.com.cn/publicnotice/notice/201512/t20151224_791285.html)
        * [2017](https://www.shfe.com.cn/publicnotice/notice/201612/t20161223_792067.html)
        * [2018](https://www.shfe.com.cn/publicnotice/notice/201712/t20171222_792839.html)
        * [2019](https://www.shfe.com.cn/publicnotice/notice/201812/t20181221_794040.html)
        * [2019 changes](https://www.shfe.com.cn/publicnotice/notice/201904/t20190415_794430.html)
        * [2020](https://www.shfe.com.cn/publicnotice/notice/201912/t20191224_795447.html)
        * [2020 changes](https://www.shfe.com.cn/publicnotice/notice/202001/t20200127_795578.html)
        * [2021](https://www.shfe.com.cn/publicnotice/notice/202012/t20201223_796877.html)
        * [2022](https://www.shfe.com.cn/publicnotice/notice/202112/t20211217_798298.html)
        * [2023](https://www.shfe.com.cn/publicnotice/notice/202212/t20221227_799690.html)
        * [2024](https://www.shfe.com.cn/eng/CircularNews/Circular/202312/t20231226_827352.html)
        * [2025](https://www.shfe.com.cn/publicnotice/notice/202412/t20241223_824109.html)
        * [2026](https://www.shfe.com.cn/publicnotice/notice/202512/t20251217_829805.html)
        * [2027](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834543.html)
    """

    market = "XSGE"
    start_year = 2003

    # Chinese New Year's Eve.
    chinese_new_years_eve = tr("农历除夕")

    # Chinese New Year (Spring Festival) Extended Holiday.
    chinese_new_year_extended = tr("春节延长假期")

    # Labor Day.
    labor_day = tr("劳动节")

    special_public_holidays = {
        2003: (
            (JAN, 30, chinese_new_year_extended),
            (JAN, 31, chinese_new_years_eve),
            # Labor Day closure extended because of SARS.
            (MAY, 8, labor_day),
            (MAY, 9, labor_day),
        ),
        2004: (
            (JAN, 19, chinese_new_year_extended),
            (JAN, 20, chinese_new_year_extended),
            (JAN, 21, chinese_new_years_eve),
        ),
        2005: (
            (FEB, 7, chinese_new_year_extended),
            (FEB, 8, chinese_new_years_eve),
        ),
    }


class XSGE(ShanghaiFuturesExchange):
    pass


class SHFE(ShanghaiFuturesExchange):
    pass
