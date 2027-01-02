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

from holidays.calendars.gregorian import MAR, MAY, JUL, SEP
from holidays.constants import PUBLIC
from holidays.countries.kuwait import Kuwait
from holidays.groups import StaticHolidays
from holidays.helpers import tr


class BoursaKuwait(Kuwait):
    """Boursa Kuwait holidays.

    Formerly Kuwait Stock Exchange (KSE). Boursa Kuwait follows the Kuwait public holidays
    and trades from Sunday to Thursday. It announces every closure separately and was open
    on five days that the public sector had off: one in 2020 and four in 2022.

    References:
        * [Market Holidays 2022](https://web.archive.org/web/20221028140831/https://www.boursakuwait.com.kw/en/securities/trading/market-holidays/)
        * [Market Holidays 2023](https://web.archive.org/web/20230926195109/https://www.boursakuwait.com.kw/en/securities/trading/market-holidays/)
        * [Market Holidays 2024](https://web.archive.org/web/20240910181157/https://www.boursakuwait.com.kw/en/securities/trading/market-holidays/)
        * [Market Holidays 2025](https://web.archive.org/web/20250908190731/https://www.boursakuwait.com.kw/en/securities/trading/market-holidays/)
        * [Market Holidays 2026](https://web.archive.org/web/20260514135958/https://www.boursakuwait.com.kw/en/securities/trading/market-holidays/)
        * Trading on public sector days off:
            * [September 29, 2020](https://web.archive.org/web/20201028034725/https://www.bloombergquint.com/onweb/kuwait-s-stocks-slump-amid-renewed-concern-over-emir-s-health)
            * [March 2-3, 2022](https://web.archive.org/web/20220303141819/https://www.mubasher.info/news/3919639/%D8%B5%D8%B9%D9%88%D8%AF-%D9%84%D8%A7%D9%81%D8%AA-%D9%84%D8%A8%D9%88%D8%B1%D8%B5%D8%A9-%D8%A7%D9%84%D9%83%D9%88%D9%8A%D8%AA-%D9%81%D9%8A-%D8%A3%D8%B3%D8%A8%D9%88%D8%B9-%D8%A7%D9%82%D8%AA%D8%B5%D8%B1-%D8%B9%D9%84%D9%89-%D8%AC%D9%84%D8%B3%D8%AA%D9%8A%D9%86/)
            * [May 5, 2022](https://web.archive.org/web/20220706152533/https://www.alarabiya.net/aswaq/financial-markets/2022/05/05/%D8%A7%D9%84%D8%A8%D9%86%D9%88%D9%83-%D8%AA%D9%82%D9%88%D8%AF-%D8%A8%D9%88%D8%B1%D8%B5%D8%A9-%D8%A7%D9%84%D9%83%D9%88%D9%8A%D8%AA-%D9%84%D9%84%D8%B5%D8%B9%D9%88%D8%AF-%D8%A8%D8%B9%D8%AF-%D8%B1%D9%81%D8%B9-%D8%B3%D8%B9%D8%B1-%D8%A7%D9%84%D9%81%D8%A7%D8%A6%D8%AF%D8%A9)
            * [July 14, 2022](https://web.archive.org/web/20220714190739/https://www.aljarida.com/articles/1657813888730614500/)
    """

    country = None  # type: ignore[assignment]
    market = "XKUW"
    parent_entity = Kuwait
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2020

    def __init__(self, *args, **kwargs):
        StaticHolidays.__init__(self, BoursaKuwaitStaticHolidays)
        super().__init__(*args, **kwargs)

    def _populate_common_holidays(self):
        super()._populate_common_holidays()

        # Public sector days off on which the exchange was open.
        if self._year == 2020:
            self.pop(date(2020, SEP, 29))
        elif self._year == 2022:
            for month, day in ((MAR, 2), (MAR, 3), (MAY, 5), (JUL, 14)):
                self.pop(date(2022, month, day))

        for dt in tuple(self.keys()):
            if self._is_weekend(dt):
                self.pop(dt)


class XKUW(BoursaKuwait):
    pass


class BoursaKuwaitStaticHolidays:
    """Boursa Kuwait special holidays.

    References:
        * [Market Closure 2020](https://web.archive.org/web/20210510021039/https://www.argaam.com/en/article/articledetail/id/1355921)
        * [Market Closure 2026](https://web.archive.org/web/20260301093931/https://www.boursakuwait.com.kw/api/documents/boursa/1772319091779.pdf)
    """

    # Market Closure.
    market_closure = tr("إغلاق السوق")

    special_public_holidays = {
        2020: (MAR, 12, market_closure),
        2026: (MAR, 1, market_closure),
    }
