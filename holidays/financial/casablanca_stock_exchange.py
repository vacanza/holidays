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

from holidays.calendars.gregorian import MAR, MAY
from holidays.constants import PUBLIC
from holidays.countries.morocco import Morocco
from holidays.groups import StaticHolidays
from holidays.helpers import tr


class CasablancaStockExchange(Morocco, StaticHolidays):
    """Casablanca Stock Exchange (Bourse de Casablanca) holidays.

    The exchange observes Moroccan public and government holidays falling on weekdays
    (Monday to Friday), as well as exchange-specific multi-day religious closures.

    References:
        * <https://www.casablanca-bourse.com/>
        * [2026 Market Holidays Notice (AV-2026-042)](https://www.casablanca-bourse.com/sites/default/files/avis/2026-06/av-2026-042_fr.pdf)
        * [Religious & National Holidays (French)](https://web.archive.org/web/20261203125509/https://maroc.ma/fr/le-maroc/fetes-nationales-et-religieuses)
    """

    country = None  # type: ignore[assignment]
    market = "XCAS"
    parent_entity = Morocco
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2020

    def __init__(self, *args, **kwargs):
        StaticHolidays.__init__(self, CasablancaStockExchangeStaticHolidays)
        super().__init__(*args, **kwargs)

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        self._populate_government_holidays()


class XCAS(CasablancaStockExchange):
    pass


class CSE(CasablancaStockExchange):
    pass


class CasablancaStockExchangeStaticHolidays:
    """Casablanca Stock Exchange (Bourse de Casablanca) special holidays."""

    special_public_holidays = {
        2026: (
            # Eid al-Fitr.
            (MAR, 23, tr("عيد الفطر")),
            # Eid al-Adha.
            (MAY, 29, tr("عيد الأضحى")),
        ),
    }
