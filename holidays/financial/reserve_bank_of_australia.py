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

from holidays.calendars.gregorian import APR, SEP
from holidays.groups import ChristianHolidays, InternationalHolidays, StaticHolidays
from holidays.helpers import tr
from holidays.observed_holiday_base import (
    ObservedHolidayBase,
    SAT_SUN_TO_NONE,
    SAT_SUN_TO_NEXT_MON,
    SAT_SUN_TO_NEXT_MON_TUE,
)


class ReserveBankOfAustralia(
    ObservedHolidayBase, ChristianHolidays, InternationalHolidays, StaticHolidays
):
    """Reserve Bank of Australia (RITS) holidays.

    The Reserve Bank Information and Transfer System (RITS) is closed for standard
    settlement on weekends and on public holidays observed in both New South Wales
    and Victoria. State-specific holidays (such as NSW Bank Holiday, NSW Labour Day,
    or additional ANZAC Day holidays not observed in both states) are excluded.

    References:
        * [RITS Business Hours](https://web.archive.org/web/20261214071330/https://www.rba.gov.au/payments-and-infrastructure/rits/business-hours.html)
        * [RBA Public & Bank Holidays 2011](https://web.archive.org/web/20110514232355/https://www.rba.gov.au/schedules-events/bank-holidays/)
        * [RBA Public & Bank Holidays 2022](https://web.archive.org/web/20220928132709/https://www.rba.gov.au/schedules-events/bank-holidays/)
        * [RBA Public & Bank Holidays 2026](https://web.archive.org/web/20261214071330/https://www.rba.gov.au/schedules-events/bank-holidays/)
        * [RBA Public & Bank Holidays 2027](https://web.archive.org/web/20261213070936/https://www.rba.gov.au/schedules-events/bank-holidays-2027.html)
    """

    market = "XRBA"
    default_language = "en_AU"
    supported_languages = ("en_AU",)
    start_year = 2011

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        StaticHolidays.__init__(self, ReserveBankOfAustraliaStaticHolidays)
        super().__init__(*args, **kwargs)

    def _populate_public_holidays(self):
        # New Year's Day.
        self._move_holiday(self._add_new_years_day(tr("New Year's Day")), rule=SAT_SUN_TO_NEXT_MON)

        # Australia Day.
        self._move_holiday(self._add_holiday_jan_26(tr("Australia Day")), rule=SAT_SUN_TO_NEXT_MON)

        # Good Friday.
        self._add_good_friday(tr("Good Friday"))

        if not (self.observed and self._year == 2011):
            # Easter Monday.
            self._add_easter_monday(tr("Easter Monday"))

        # ANZAC Day.
        self._move_holiday(self._add_anzac_day(tr("ANZAC Day")), rule=SAT_SUN_TO_NONE)

        self._add_holiday_2nd_mon_of_jun(
            # King's Birthday.
            tr("King's Birthday")
            if self._year >= 2023
            # Queen's Birthday.
            else tr("Queen's Birthday")
        )

        self._move_holiday(
            # Christmas Day.
            self._add_christmas_day(tr("Christmas Day")),
            rule=SAT_SUN_TO_NEXT_MON_TUE,
        )

        self._move_holiday(
            # Boxing Day.
            self._add_christmas_day_two(tr("Boxing Day")),
            rule=SAT_SUN_TO_NEXT_MON_TUE,
        )


class XRBA(ReserveBankOfAustralia):
    pass


class RBA(ReserveBankOfAustralia):
    pass


class RITS(ReserveBankOfAustralia):
    pass


class ReserveBankOfAustraliaStaticHolidays:
    special_public_holidays = {
        # National Day of Mourning for Queen Elizabeth II.
        2022: (SEP, 22, tr("National Day of Mourning for Queen Elizabeth II")),
    }

    special_public_holidays_observed = {
        # In 2011 both ANZAC Day and Easter Monday fell on Monday, 25 April.
        # Easter Monday.
        2011: (APR, 26, tr("Easter Monday")),
    }
