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
from holidays.countries.estonia import Estonia
from holidays.helpers import tr


class NasdaqTallinn(Estonia):
    """Nasdaq Tallinn (XTAL) holidays.

    Nasdaq Tallinn is closed on weekdays falling on Estonian public holidays,
    as well as on Easter Monday, Ascension Day, and New Year's Eve.

    References:
        * [Trading Day Structure and Phases](https://web.archive.org/web/20261010164412/https://nasdaqbaltic.com/market-information/trading-day/)
        * [2021](https://web.archive.org/web/20211206223540/https://nasdaqbaltic.com/statistics/en/calendar?holidays=1)
        * [2022](https://web.archive.org/web/20221205065109/https://www.nasdaqbaltic.com/statistics/en/calendar?holidays=1)
        * [2023](https://web.archive.org/web/20231210125418/https://www.nasdaqbaltic.com/statistics/en/calendar?holidays=1)
        * [2024](https://web.archive.org/web/20241203052551/https://nasdaqbaltic.com/statistics/en/calendar?holidays=1)
        * [2025](https://web.archive.org/web/20251211024604/https://www.nasdaqbaltic.com/statistics/en/calendar?holidays=1)
        * [2026](https://web.archive.org/web/20261205085920/https://nasdaqbaltic.com/statistics/en/calendar?holidays=1)
    """

    country = None  # type: ignore[assignment]
    market = "XTAL"
    parent_entity = Estonia
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2021

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        # Easter Monday.
        self._add_easter_monday(tr("ülestõusmispühade 2. püha"))

        # Ascension Day.
        self._add_ascension_thursday(tr("taevaminemispüha"))

        # New Year's Eve.
        self._add_new_years_eve(tr("vana-aastaõhtu"))


class XTAL(NasdaqTallinn):
    pass
