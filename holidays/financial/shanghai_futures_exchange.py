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

from holidays.financial.shanghai_stock_exchange import ShanghaiStockExchange


class ShanghaiFuturesExchange(ShanghaiStockExchange):
    """Shanghai Futures Exchange (SHFE) holidays.

    Mainland China futures exchanges close on the same days as the stock exchanges, so this
    class reuses the Shanghai Stock Exchange calendar and provides SHFE-specific market codes
    and translations.

    The night session belongs to the next trading day and is not held on the evening before
    a holiday closure. This class covers full-day closures only.

    References:
        * [2025 Chinese New Year](https://www.shfe.com.cn/publicnotice/notice/202501/t20250122_824396.html)
        * [2025 National Day and Mid-Autumn Festival](https://www.shfe.com.cn/publicnotice/notice/202509/t20250924_829115.html)
        * [2026](https://www.shfe.com.cn/publicnotice/notice/202512/t20251217_829805.html)
        * [2027](https://www.shfe.com.cn/publicnotice/notice/202612/t20261218_834543.html)
        * [Closures and night sessions, 2026-2027](https://marketsopen.today/shfe/)
    """

    market = "XSGE"
    start_year = 2006


class XSGE(ShanghaiFuturesExchange):
    pass


class SHFE(ShanghaiFuturesExchange):
    pass
