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
from holidays.countries.denmark import Denmark
from holidays.helpers import tr


class NasdaqCopenhagen(Denmark):
    """Nasdaq Copenhagen (XCSE) holidays.

    Nasdaq Copenhagen is closed on weekdays falling on New Year's Day,
    Maundy Thursday, Good Friday, Easter Monday, Ascension Day, the day
    after Ascension Day, Whit Monday, Constitution Day, Christmas Eve,
    Christmas Day, Second Day of Christmas and New Year's Eve.

    The exchange does not close on Workers' Day (May 1) or on Great Prayer
    Day, which was abolished as a public holiday from 2024. Unlike Nasdaq
    Stockholm, there are no regularly scheduled half-days: Constitution
    Day, Christmas Eve and New Year's Eve are full closures.

    References:
        * [2024-2027](https://web.archive.org/web/20261130073831/https://www.nasdaq.com/european-market-activity/trading-hours)
    """

    country = None  # type: ignore[assignment]
    market = "XCSE"
    parent_entity = Denmark
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2024

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        # Day after Ascension Day.
        self._add_holiday_40_days_past_easter(tr("Dag efter Kristi himmelfartsdag"))

        # Constitution Day.
        self._add_holiday_jun_5(tr("Grundlovsdag"))

        # Christmas Eve.
        self._add_christmas_eve(tr("Juleaftensdag"))

        # New Year's Eve.
        self._add_new_years_eve(tr("Nytårsaften"))


class XCSE(NasdaqCopenhagen):
    pass
