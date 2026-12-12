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
from holidays.countries.slovenia import Slovenia
from holidays.helpers import tr


class LjubljanaStockExchange(Slovenia):
    """Ljubljana Stock Exchange (LJSE) holidays.

    The exchange is closed on Slovenian public holidays falling on weekdays,
    as well as on Good Friday, Christmas Eve, and New Year's Eve.

    References:
        * [2020-2021](https://web.archive.org/web/20201202160426/https://ljse.si/si/netrgovalni-dnevi/110)
        * [2022-2023](https://web.archive.org/web/20221205014928/https://ljse.si/si/netrgovalni-dnevi/110)
        * [2023-2024](https://web.archive.org/web/20231205044916/https://ljse.si/en/non-trading-days/110)
        * [2024-2025](https://web.archive.org/web/20241210120148/https://ljse.si/si/netrgovalni-dnevi/110)
        * [2026](https://web.archive.org/web/20260808011931/https://ljse.si/si/netrgovalni-dnevi/110)
    """

    country = None  # type: ignore[assignment]
    market = "XLJU"
    parent_entity = Slovenia
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2020

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        # Good Friday.
        self._add_good_friday(tr("veliki petek"))

        # Christmas Eve.
        self._add_christmas_eve(tr("predbožični večer"))

        # New Year's Eve.
        self._add_new_years_eve(tr("silvestrovo"))


class XLJU(LjubljanaStockExchange):
    pass


class LJSE(LjubljanaStockExchange):
    pass
