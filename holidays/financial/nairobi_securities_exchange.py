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
from holidays.countries.kenya import Kenya


class NairobiSecuritiesExchange(Kenya):
    """Nairobi Securities Exchange (NSE) holidays.

    The exchange observes Kenyan public holidays falling on weekdays (Monday to Friday).

    References:
        * <https://www.nse.co.ke/>
        * [Public Holidays Act Cap. 110](https://web.archive.org/web/20250118013422/https://new.kenyalaw.org/akn/ke/act/1912/21/eng@2024-04-26)
        * [Idd-ul-Fitr 2025](https://web.archive.org/web/20250915103001/https://new.kenyalaw.org/akn/ke/officialGazette/2025-03-28/62/eng@2025-03-28)
        * [Idd-ul-Azha 2025](https://web.archive.org/web/20250915100136/https://new.kenyalaw.org/akn/ke/officialGazette/2025-06-04/116/eng@2025-06-04)
        * [Idd-ul-Fitr 2026](https://web.archive.org/web/20260320020632/https://new.kenyalaw.org/akn/ke/officialGazette/2026-03-18/50/eng@2026-03-18)
        * [Idd-ul-Azha 2026](https://new.kenyalaw.org/akn/ke/officialGazette/2026-05-25/90/eng@2026-05-25)
    """

    country = None  # type: ignore[assignment]
    market = "XNAI"
    parent_entity = Kenya
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2020

    def _populate_common_holidays(self):
        existing_dates = set(self.keys())
        super()._populate_common_holidays()

        for dt in tuple(self.keys()):
            if dt not in existing_dates and dt.year == self._year and self._is_weekend(dt):
                self.pop(dt)

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        self._populate_islamic_holidays()


class XNAI(NairobiSecuritiesExchange):
    pass
