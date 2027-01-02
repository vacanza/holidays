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
from holidays.countries.egypt import Egypt
from holidays.helpers import tr


class EgyptianExchange(Egypt):
    """The Egyptian Exchange (EGX) holidays.

    EGX follows Egyptian public holidays (excluding Friday-Saturday weekends),
    plus the January 1 Bank Holiday (end of financial year) and Coptic Easter Sunday.

    References:
        * <https://web.archive.org/web/20230513122107/https://www.egx.com.eg/en/Trading_Calendar.aspx>
    """

    country = None  # type: ignore[assignment]
    market = "XCAI"
    parent_entity = Egypt
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2020

    def _populate_common_holidays(self):
        super()._populate_common_holidays()

        for dt in tuple(self.keys()):
            if self._is_weekend(dt):
                self.pop(dt)

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        # Bank Holiday.
        self._add_new_years_day(tr("عطلة البنوك"))

        # Coptic Easter Sunday.
        self._add_easter_sunday(tr("عيد القيامة المجيد"))


class XCAI(EgyptianExchange):
    pass


class EGX(EgyptianExchange):
    pass
