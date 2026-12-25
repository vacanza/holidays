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

from holidays.constants import PUBLIC
from holidays.countries.morocco import Morocco
from holidays.helpers import tr


class CasablancaStockExchange(Morocco):
    """Casablanca Stock Exchange (Bourse de Casablanca) holidays.

    The exchange observes Moroccan public holidays and New Year's Day falling on weekdays
    (Monday to Friday).

    References:
        * <https://www.casablanca-bourse.com/>
        * [Religious & National Holidays (French)](https://web.archive.org/web/20261203125509/https://maroc.ma/fr/le-maroc/fetes-nationales-et-religieuses)
    """

    country = None  # type: ignore[assignment]
    market = "XCAS"
    parent_entity = Morocco
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2020

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        # New Year's Day.
        self._add_new_years_day(tr("رأس السنة الميلادية"))


class XCAS(CasablancaStockExchange):
    pass


class CSE(CasablancaStockExchange):
    pass
