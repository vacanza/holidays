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

from holidays.calendars.gregorian import MAR
from holidays.constants import PUBLIC
from holidays.countries.united_arab_emirates import UnitedArabEmirates
from holidays.groups import StaticHolidays
from holidays.helpers import tr


class AbuDhabiSecuritiesExchange(UnitedArabEmirates):
    """Abu Dhabi Securities Exchange (ADX) holidays.

    ADX follows the United Arab Emirates public holidays and trades from Monday to Friday.
    Market holidays are announced by the UAE Capital Market Authority (formerly the Securities
    and Commodities Authority) jointly for ADX and the Dubai Financial Market.

    References:
        * 2024:
            * [New Year's Day](https://web.archive.org/web/20240921143441/https://www.emiratesnbdsecurities.com/en/investor-updates/holiday-notification-new-year-2024)
            * [Eid al-Fitr](https://web.archive.org/web/20240829164053/https://www.emiratesnbdsecurities.com/en/investor-updates/holiday-notification-eid-al-fitr-2024)
            * [Eid al-Adha](https://web.archive.org/web/20261215235214/https://www.uaecma.gov.ae/en/media-center/news/12/6/2024/financial-markets-to-close-for-eid-al-adha-holidays-from-june-15-to-18.aspx)
            * [National Day](https://web.archive.org/web/20261215235114/https://www.emiratesnbdsecurities.com/en/investor-updates/holiday-notification-eid-al-etihad-2024)
        * 2025:
            * [New Year's Day](https://web.archive.org/web/20261215235820/https://www.emiratesnbdsecurities.com/en/investor-updates/holiday-notification-new-year-2025)
            * [Eid al-Fitr](https://web.archive.org/web/20261215235237/https://www.uaecma.gov.ae/en/media-center/news/28/3/2025/financial-markets-will-be-closed-in-observance-of-eid-al-fitr.aspx)
            * [Eid al-Adha](https://web.archive.org/web/20261215235108/https://www.emiratesnbdsecurities.com/en/investor-updates/holiday-notification-eid-al-adha-2025)
            * [Islamic New Year](https://web.archive.org/web/20261215235254/https://www.uaecma.gov.ae/en/media-center/news/24/6/2025/hijri-new-year-holiday-announced-for-financial-markets)
            * [Prophet's Birthday](https://web.archive.org/web/20261215235737/https://www.emiratesnbdsecurities.com/en/investor-updates/holiday-notification-prophet-muhammad-birthday)
            * [National Day](https://web.archive.org/web/20261215235120/https://www.emiratesnbdsecurities.com/en/investor-updates/holiday-notification-eid-al-etihad-2025)
        * 2026:
            * [New Year's Day](https://web.archive.org/web/20261216000149/https://www.emiratesnbdsecurities.com/en/investor-updates/new-year-2026-holiday-notification)
            * [Market Closure](https://web.archive.org/web/20260304230353/https://www.thenationalnews.com/business/markets/2026/03/01/uae-stock-markets-shut-until-march-3-amid-iranian-strikes/)
            * [Eid al-Fitr](https://web.archive.org/web/20261215235723/https://www.emiratesnbdsecurities.com/en/investor-updates/holiday-notification-eid-al-fitr-2026)
            * [Eid al-Adha](https://web.archive.org/web/20260907124446/https://www.uaecma.gov.ae/en/media-center/news/22/5/2026/عطلة-الأسواق-المالية-بمناسبة-عيد-الأضحى)
            * [Islamic New Year](https://web.archive.org/web/20261215235102/https://mondovisione.com/media-and-resources/news/uae-capital-market-authority-abu-dhabi-securities-exchange-and-dubai-financial-2026612/)
            * [Prophet's Birthday](https://web.archive.org/web/20261216000312/https://www.emiratesnbdsecurities.com/en/investor-updates/holiday-notification-prophet-muhammad-birthday-2026)
            * [National Day](https://web.archive.org/web/20261209233936/https://www.uaecma.gov.ae/en/media-center/news/30/11/2026/uae-financial-markets-to-close-for-55rd-national-day-on-wednesday-december-2-trading-resumes)
    """

    country = None  # type: ignore[assignment]
    market = "XADS"
    parent_entity = UnitedArabEmirates
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2024

    def __init__(self, *args, **kwargs):
        StaticHolidays.__init__(self, AbuDhabiSecuritiesExchangeStaticHolidays)
        super().__init__(*args, **kwargs)

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)


class XADS(AbuDhabiSecuritiesExchange):
    pass


class ADX(AbuDhabiSecuritiesExchange):
    pass


class AbuDhabiSecuritiesExchangeStaticHolidays:
    # Market Closure.
    market_closure = tr("إغلاق السوق")

    special_public_holidays = {
        2026: (
            (MAR, 2, market_closure),
            (MAR, 3, market_closure),
        ),
    }
