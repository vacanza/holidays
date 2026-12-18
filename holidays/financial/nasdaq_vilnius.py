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
from holidays.countries.lithuania import Lithuania
from holidays.helpers import tr


class NasdaqVilnius(Lithuania):
    """Nasdaq Vilnius (XLIT) holidays.

    Nasdaq Vilnius is closed on weekdays falling on Lithuanian public holidays,
    as well as on Good Friday, Ascension Day, and New Year's Eve.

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
    market = "XLIT"
    parent_entity = Lithuania
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2021

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        # Good Friday.
        self._add_good_friday(tr("Didysis penktadienis"))

        # Ascension Day.
        self._add_ascension_thursday(tr("Šeštinės (Viešpaties žengimo į dangų šventė)"))

        # New Year's Eve.
        self._add_new_years_eve(tr("Naujųjų metų išvakarės"))


class XLIT(NasdaqVilnius):
    pass
