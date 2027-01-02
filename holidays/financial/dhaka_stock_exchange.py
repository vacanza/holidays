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

from holidays.calendars.gregorian import FEB, MAR, MAY, JUL, OCT, DEC
from holidays.constants import PUBLIC
from holidays.countries.bangladesh import Bangladesh
from holidays.groups import StaticHolidays
from holidays.helpers import tr


class DhakaStockExchange(Bangladesh):
    """Dhaka Stock Exchange (DSE) holidays.

    DSE follows the Bangladesh public holidays and trades from Sunday to Thursday, so
    the Friday-Saturday weekend is not part of its calendar. It also closes on the two
    bank-holiday trading days, on the extra days around Eid al-Fitr and Eid al-Adha,
    for Durga Puja and for general elections.

    References:
        * <https://www.dse.com.bd/holidays>
    """

    country = None  # type: ignore[assignment]
    market = "XDHA"
    parent_entity = Bangladesh
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    supported_languages = ("ar", "bn", "en_BD", "en_US", "hi", "kn", "ur_PK")
    start_year = 2026

    def __init__(self, *args, **kwargs):
        StaticHolidays.__init__(self, DhakaStockExchangeStaticHolidays)
        super().__init__(*args, **kwargs)

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)


class XDHA(DhakaStockExchange):
    pass


class DSE(DhakaStockExchange):
    pass


class DhakaStockExchangeStaticHolidays:
    """Dhaka Stock Exchange (DSE) special holidays.

    References:
        * <https://www.dse.com.bd/holidays>
    """

    # Election and Referendum.
    election = tr("নির্বাচন ও গণভোট")

    # Exchange Holiday.
    exchange_holiday = tr("এক্সচেঞ্জ হলিডে")

    # Eid al-Fitr.
    eid_al_fitr = tr("ঈদুল ফিতর")

    # Eid al-Adha.
    eid_al_adha = tr("ঈদুল আজহা")

    # Durga Puja.
    durga_puja = tr("দূর্গাপূজা")

    special_public_holidays = {
        2026: (
            (FEB, 11, election),
            (FEB, 12, election),
            (MAR, 18, eid_al_fitr),
            (MAR, 19, eid_al_fitr),
            (MAY, 25, eid_al_adha),
            (MAY, 26, eid_al_adha),
            (MAY, 27, eid_al_adha),
            (MAY, 31, eid_al_adha),
            (JUL, 1, exchange_holiday),
            (OCT, 20, durga_puja),
            (OCT, 21, durga_puja),
            (OCT, 22, durga_puja),
            (DEC, 31, exchange_holiday),
        ),
    }
