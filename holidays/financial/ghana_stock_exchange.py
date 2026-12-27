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
from holidays.countries.ghana import Ghana


class GhanaStockExchange(Ghana):
    """Ghana Stock Exchange (GSE) holidays.

    The exchange observes Ghanaian statutory public holidays falling on weekdays
    (Monday to Friday), including substitute weekday holidays declared when
    statutory holidays fall on weekends.

    References:
        * <https://gse.com.gh/>
        * [2025 Statutory Holidays](https://web.archive.org/web/20250915194425/https://www.mint.gov.gh/statutory-public-holidays/)
        * [2026 Statutory Holidays](https://web.archive.org/web/20260526175503/https://www.mint.gov.gh/statutory-public-holidays/)
    """

    country = None  # type: ignore[assignment]
    market = "XGHA"
    parent_entity = Ghana
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2019

    def _populate_common_holidays(self):
        existing_dates = set(self.keys())
        super()._populate_common_holidays()

        for dt in tuple(self.keys()):
            if dt not in existing_dates and self._is_weekend(dt):
                self.pop(dt)


class XGHA(GhanaStockExchange):
    pass


class GSE(GhanaStockExchange):
    pass
