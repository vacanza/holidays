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

from holidays.calendars.gregorian import SEP
from holidays.groups import ChristianHolidays, InternationalHolidays, StaticHolidays
from holidays.helpers import tr
from holidays.observed_holiday_base import (
    ObservedHolidayBase,
    SAT_SUN_TO_NEXT_MON,
    SAT_SUN_TO_NEXT_MON_TUE,
)


class Malawi(ObservedHolidayBase, ChristianHolidays, InternationalHolidays, StaticHolidays):
    """Malawi holidays.

    References:
        * <https://web.archive.org/web/20250414071022/https://www.officeholidays.com/countries/malawi>
        * <https://web.archive.org/web/20250213080059/https://www.timeanddate.com/holidays/malawi/>
    """

    country = "MW"
    default_language = "en_MW"
    # %s (observed).
    observed_label = tr("%s (observed)")
    start_year = 2000
    supported_languages = ("en_MW", "en_US", "hi", "ur_PK")

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        StaticHolidays.__init__(self, MalawiStaticHolidays)
        kwargs.setdefault("observed_rule", SAT_SUN_TO_NEXT_MON)
        super().__init__(*args, **kwargs)

    def _populate_public_holidays(self):
        # New Year's Day.
        self._add_observed(self._add_new_years_day(tr("New Year's Day")))

        # John Chilembwe Day.
        self._add_observed(self._add_holiday_jan_15(tr("John Chilembwe Day")))

        # Martyrs' Day.
        self._add_observed(self._add_holiday_mar_3(tr("Martyrs Day")))

        # Good Friday.
        self._add_good_friday(tr("Good Friday"))

        # Easter Monday.
        self._add_easter_monday(tr("Easter Monday"))

        # Labor Day.
        self._add_observed(self._add_labor_day(tr("Labour Day")))

        # Kamuzu Day.
        self._add_observed(self._add_holiday_may_14(tr("Kamuzu Day")))

        # Independence Day.
        self._add_observed(self._add_holiday_jul_6(tr("Independence Day")))

        # Mother's Day.
        self._add_observed(self._add_holiday_oct_15(tr("Mother's Day")))

        self._add_observed(
            # Christmas Day.
            self._add_christmas_day(tr("Christmas Day")),
            rule=SAT_SUN_TO_NEXT_MON_TUE,
        )

        self._add_observed(
            # Boxing Day.
            self._add_christmas_day_two(tr("Boxing Day")),
            rule=SAT_SUN_TO_NEXT_MON_TUE,
        )


class MW(Malawi):
    pass


class MWI(Malawi):
    pass


class MalawiStaticHolidays:
    """Malawi special holidays.

    References:
        * [Presidential, Parliamentary and Local Government Elections Act, 2023](https://web.archive.org/web/20260517204559/https://malawilii.org/akn/mw/act/2023/10/eng@2025-09-05)
        * [2025 General Election Day](https://web.archive.org/web/20260417190724/https://www.maraviexpress.com/september-16-is-public-holiday-for-all-to-vote/)
    """

    special_public_holidays = {
        # General Election Day.
        2025: (SEP, 16, tr("General Election Day")),
    }
