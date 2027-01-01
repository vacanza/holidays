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
from holidays.countries.iceland import Iceland
from holidays.helpers import tr


class NasdaqIceland(Iceland):
    """Nasdaq Iceland (XICE) holidays.

    Nasdaq Iceland is closed on weekdays falling on New Year's Day,
    Maundy Thursday, Good Friday, Easter Monday, First Day of Summer,
    Labor Day, Ascension Day, Pentecost Monday, National Day,
    Commerce Day, Christmas Eve, Christmas Day, Second Day of Christmas
    and New Year's Eve.

    References:
        * [2024](https://web.archive.org/web/20241224082233/https://www.nasdaq.com/european-market-activity/trading-hours)
        * [2025-2027](https://web.archive.org/web/20261130073831/https://www.nasdaq.com/european-market-activity/trading-hours)
    """

    country = None  # type: ignore[assignment]
    market = "XICE"
    parent_entity = Iceland
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2024

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        # Christmas Eve.
        self._add_christmas_eve(tr("Aðfangadagur"))

        # New Year's Eve.
        self._add_new_years_eve(tr("Gamlársdagur"))


class XICE(NasdaqIceland):
    pass
