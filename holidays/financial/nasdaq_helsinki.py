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
from holidays.countries.finland import Finland
from holidays.helpers import tr


class NasdaqHelsinki(Finland):
    """Nasdaq Helsinki (XHEL) holidays.

    Nasdaq Helsinki is closed on weekdays falling on New Year's Day,
    Epiphany, Good Friday, Easter Monday, May Day, Ascension Day,
    Midsummer Eve, Independence Day, Christmas Eve, Christmas Day,
    Second Day of Christmas and New Year's Eve.

    The exchange does not close on Maundy Thursday, and there are no
    regularly scheduled half-days: Christmas Eve and New Year's Eve
    are full closures.

    References:
        * [2024](https://web.archive.org/web/20241224082233/https://www.nasdaq.com/european-market-activity/trading-hours)
        * [2025-2027](https://web.archive.org/web/20261130073831/https://www.nasdaq.com/european-market-activity/trading-hours)
    """

    country = None  # type: ignore[assignment]
    market = "XHEL"
    parent_entity = Finland
    subdivisions = ()  # type: ignore[assignment]
    subdivisions_aliases = {}
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2024

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        # New Year's Eve.
        self._add_new_years_eve(tr("Uudenvuodenaatto"))


class XHEL(NasdaqHelsinki):
    pass
