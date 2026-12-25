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
from holidays.countries.nigeria import Nigeria


class NigerianExchange(Nigeria):
    """Nigerian Exchange (NGX) holidays.

    NGX observes Nigerian federal public holidays falling on weekdays (Monday to Friday),
    excluding May 4, 2022 when the exchange remained open.

    References:
        * <https://ngxgroup.com/>
        * <https://web.archive.org/web/20250829030023/https://www.timeanddate.com/holidays/nigeria/2025?hol=9>
        * [2026 Eid al-Fitr](https://web.archive.org/web/20260324033902/https://nigeriahcottawa.ca/public-holidays/)
    """

    country = None  # type: ignore[assignment]
    market = "XNSA"
    parent_entity = Nigeria
    start_year = 2021

    def _populate_common_holidays(self):
        existing_dates = set(self.keys())
        super()._populate_common_holidays()

        if self._year == 2022 and date(2022, MAY, 4) not in existing_dates:
            self.pop(date(2022, MAY, 4), False)

        for dt in tuple(self.keys()):
            if dt not in existing_dates and dt.year == self._year and self._is_weekend(dt):
                self.pop(dt)


class XNSA(NigerianExchange):
    pass


class NGX(NigerianExchange):
    pass
