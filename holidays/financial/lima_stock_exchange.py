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

from holidays.countries.peru import Peru


class LimaStockExchange(Peru):
    """Lima Stock Exchange (BVL) holidays.

    BVL observes Peruvian national public holidays falling on weekdays (Monday to Friday).

    References:
        * <https://www.bvl.com.pe/>
        * <https://web.archive.org/web/20250414165243/https://www.gob.pe/feriados/>
    """

    country = None  # type: ignore[assignment]
    market = "XLIM"
    parent_entity = Peru
    start_year = 2022

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)


class XLIM(LimaStockExchange):
    pass


class BVL(LimaStockExchange):
    pass
