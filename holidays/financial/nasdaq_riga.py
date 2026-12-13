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

from datetime import date

from holidays.calendars.gregorian import MAY
from holidays.countries.latvia import Latvia
from holidays.helpers import tr


class NasdaqRiga(Latvia):
    """Nasdaq Riga (XRIS) holidays.

    Nasdaq Riga is closed on weekdays falling on Latvian public holidays
    (including observed Mondays and government-decreed substituted rest days),
    as well as on Ascension Day. The exchange did not close on the 2023
    emergency ice hockey bronze medal holiday, and Latvian Saturday make-up
    workdays are also non-trading days on the exchange.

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
    market = "XRIS"
    parent_entity = Latvia
    start_year = 2021

    def _populate_common_holidays(self):
        super()._populate_common_holidays()

        if self._year == 2023:
            self.pop(date(2023, MAY, 29), None)

        for dt in tuple(self.keys()):
            if dt.year == self._year and self._is_weekend(dt):
                self.pop(dt)

        # Nasdaq Riga keeps national Saturday make-up workdays closed.
        self.weekend_workdays.clear()

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        # Ascension Day.
        self._add_ascension_thursday(tr("Debesbraukšanas diena"))


class XRIS(NasdaqRiga):
    pass
