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

from holidays.calendars.gregorian import JAN, FEB, MAR, APR, MAY, JUN, JUL, AUG, SEP, OCT, NOV, DEC
from holidays.constants import PUBLIC
from holidays.countries.oman import Oman, OmanStaticHolidays
from holidays.groups import StaticHolidays
from holidays.helpers import tr


class MuscatStockExchange(Oman):
    """Muscat Stock Exchange (MSX) holidays.

    Formerly Muscat Securities Market (MSM). MSX follows the Oman public holidays and trades
    from Sunday to Thursday.

    References:
        * [Sunday-Thursday trading week](https://web.archive.org/web/20261216164159id_/https://www.khaleejtimes.com/business/working-week-in-oman-in-line-with-global-markets)
        * [Trading Info](https://web.archive.org/web/20261213124529/https://www.msx.om/page.aspx?b1=Trading&b2=Trading-Info&mi=3&ti=Trading-Info)
    """

    country = None  # type: ignore[assignment]
    market = "XMUS"
    parent_entity = Oman
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2009

    def __init__(self, *args, **kwargs):
        StaticHolidays.__init__(self, MuscatStockExchangeStaticHolidays)
        super().__init__(*args, **kwargs)

    def _get_weekend(self, dt: date) -> set[int]:
        return self.weekend

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        for month, day in MuscatStockExchangeStaticHolidays.trading_days.get(self._year, ()):
            self.pop(date(self._year, month, day))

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
        * [2009 trading-day total](https://web.archive.org/web/20240807195138id_/https://menafatf.org/sites/default/files/Mutual_Evaluation_Report_of_the_Sultanate_of_Oman.pdf#page=23)
        * [2012-2016 trading-day totals](https://web.archive.org/web/20240713121903id_/https://cbo.gov.om/sites/assets/Documents/English/Publications/AnnualReports/AnnualReport2016.pdf#page=88)
        * [April 2019 trading cancellation](https://web.archive.org/web/20261216152508id_/https://www.omanobserver.om/ampArticle/33867)
        * [Cyclone Shaheen 2021](https://web.archive.org/web/20261213124308/https://timesofoman.com/article/107442-cyclone-shaheen-two-days-holiday-declared-in-oman)
        * [MSX Closure 2021](https://web.archive.org/web/20261213124302/https://www.mubasher.info/news/21256293/)
        * [Weather 2024](https://web.archive.org/web/20261213124306/https://www.omanobserver.om/article/1149504/oman/weather/monday-declared-official-holiday-due-to-weather-conditions)
    """

    # Market Closure.
    market_closure = tr("إغلاق السوق")

    trading_days = {
        2009: ((MAR, 9), (JUL, 23), (NOV, 26)),
        2010: ((SEP, 8), (SEP, 9)),
        2011: ((FEB, 15), (JUN, 29), (AUG, 29)),
        2012: ((OCT, 25), (NOV, 15)),
        2013: ((AUG, 6), (NOV, 4)),
        2014: ((JAN, 13), (MAY, 26), (JUL, 23)),
        2015: ((SEP, 22), (OCT, 14), (DEC, 23)),
        2016: ((MAY, 4), (JUL, 4), (OCT, 2), (DEC, 11)),
        2017: ((APR, 24), (SEP, 21), (NOV, 30)),
        2018: ((JUN, 13),),
        2019: ((JUN, 3),),
    }

    special_public_holidays = {
        2009: (
            (JAN, 1, OmanStaticHolidays.islamic_new_year),
            (JAN, 18, market_closure),
            (MAR, 12, market_closure),
            (SEP, 23, OmanStaticHolidays.eid_al_fitr),
            (SEP, 24, OmanStaticHolidays.eid_al_fitr),
            (NOV, 30, OmanStaticHolidays.eid_al_adha),
            (DEC, 1, OmanStaticHolidays.national_day),
            (DEC, 2, OmanStaticHolidays.national_day),
            (DEC, 3, OmanStaticHolidays.eid_al_adha),
            (DEC, 17, market_closure),
        ),
        2010: (
            (SEP, 13, OmanStaticHolidays.eid_al_fitr),
            (SEP, 14, OmanStaticHolidays.eid_al_fitr),
            (DEC, 8, market_closure),
            (DEC, 9, market_closure),
            (DEC, 26, market_closure),
            (DEC, 27, market_closure),
            (DEC, 28, market_closure),
        ),
        2011: (
            (FEB, 17, OmanStaticHolidays.mawlid),
            (JUN, 30, OmanStaticHolidays.isra_and_miraj),
            (JUL, 21, OmanStaticHolidays.renaissance_day),
            (SEP, 4, OmanStaticHolidays.eid_al_fitr),
            (NOV, 9, market_closure),
            (NOV, 10, market_closure),
            (NOV, 27, OmanStaticHolidays.national_day),
            (NOV, 28, OmanStaticHolidays.national_day),
        ),
        2012: (
            (FEB, 5, OmanStaticHolidays.mawlid),
            (AUG, 22, OmanStaticHolidays.eid_al_fitr),
            (OCT, 29, OmanStaticHolidays.eid_al_adha),
            (OCT, 30, OmanStaticHolidays.eid_al_adha),
            (OCT, 31, OmanStaticHolidays.eid_al_adha),
            (NOV, 28, OmanStaticHolidays.national_day),
            (NOV, 29, OmanStaticHolidays.national_day),
        ),
        2013: (
            (MAY, 2, market_closure),
            (AUG, 11, OmanStaticHolidays.eid_al_fitr),
            (AUG, 12, OmanStaticHolidays.eid_al_fitr),
            (NOV, 5, market_closure),
            (NOV, 27, OmanStaticHolidays.national_day),
            (NOV, 28, OmanStaticHolidays.national_day),
        ),
        2014: (
            (JAN, 14, OmanStaticHolidays.mawlid),
            (MAR, 25, market_closure),
            (MAY, 27, OmanStaticHolidays.isra_and_miraj),
            (JUL, 24, OmanStaticHolidays.renaissance_day),
            (JUL, 31, OmanStaticHolidays.eid_al_fitr),
            (OCT, 7, OmanStaticHolidays.eid_al_adha),
            (OCT, 8, OmanStaticHolidays.eid_al_adha),
            (OCT, 9, OmanStaticHolidays.eid_al_adha),
            (OCT, 26, OmanStaticHolidays.islamic_new_year),
            (NOV, 26, OmanStaticHolidays.national_day),
            (NOV, 27, OmanStaticHolidays.national_day),
        ),
        2015: (
            (JAN, 4, OmanStaticHolidays.mawlid),
            (JAN, 25, OmanStaticHolidays.official_mourning),
            (MAY, 17, OmanStaticHolidays.isra_and_miraj),
            (JUL, 20, OmanStaticHolidays.eid_al_fitr),
            (OCT, 15, OmanStaticHolidays.islamic_new_year),
            (DEC, 2, OmanStaticHolidays.national_day),
            (DEC, 3, OmanStaticHolidays.national_day),
            (DEC, 24, OmanStaticHolidays.mawlid),
        ),
        2016: (
            (MAY, 5, OmanStaticHolidays.isra_and_miraj),
            (JUL, 24, OmanStaticHolidays.renaissance_day),
            (SEP, 14, OmanStaticHolidays.eid_al_adha),
            (SEP, 15, OmanStaticHolidays.eid_al_adha),
            (OCT, 3, OmanStaticHolidays.islamic_new_year),
            (NOV, 23, OmanStaticHolidays.national_day),
            (NOV, 24, OmanStaticHolidays.national_day),
            (DEC, 12, OmanStaticHolidays.mawlid),
        ),
        2017: (
            (APR, 25, OmanStaticHolidays.isra_and_miraj),
            (JUN, 28, OmanStaticHolidays.eid_al_fitr),
            (JUN, 29, OmanStaticHolidays.eid_al_fitr),
            (SEP, 4, OmanStaticHolidays.eid_al_adha),
            (SEP, 24, OmanStaticHolidays.islamic_new_year),
            (DEC, 3, OmanStaticHolidays.national_day),
            (DEC, 4, OmanStaticHolidays.national_day),
            (DEC, 5, OmanStaticHolidays.mawlid),
        ),
        2018: (
            (APR, 15, OmanStaticHolidays.isra_and_miraj),
            (JUN, 18, OmanStaticHolidays.eid_al_fitr),
            (AUG, 19, OmanStaticHolidays.eid_al_adha),
            (NOV, 21, OmanStaticHolidays.national_day),
            (NOV, 22, OmanStaticHolidays.national_day),
        ),
        2019: (
            (APR, 4, OmanStaticHolidays.isra_and_miraj),
            (APR, 11, market_closure),
            (AUG, 14, OmanStaticHolidays.eid_al_adha),
            (AUG, 15, OmanStaticHolidays.eid_al_adha),
            (NOV, 10, OmanStaticHolidays.mawlid),
            (NOV, 27, OmanStaticHolidays.national_day),
            (NOV, 28, OmanStaticHolidays.national_day),
        ),
        2021: (
            (OCT, 3, market_closure),
            (OCT, 4, market_closure),
        ),
        2024: (FEB, 12, market_closure),
    }
