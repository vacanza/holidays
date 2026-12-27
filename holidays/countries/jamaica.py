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

from holidays.calendars.gregorian import DEC
from holidays.groups import ChristianHolidays, InternationalHolidays, StaticHolidays
from holidays.helpers import tr
from holidays.observed_holiday_base import (
    ObservedHolidayBase,
    SUN_TO_NEXT_MON,
    SUN_TO_NEXT_TUE,
    SAT_SUN_TO_NEXT_MON,
)


class Jamaica(ObservedHolidayBase, ChristianHolidays, InternationalHolidays, StaticHolidays):
    """Jamaica holidays.

    References:
        * [The Holidays (Public General) Act](https://web.archive.org/web/20261109211742/https://lipj.gov.jm/cms/uploads/The_Holidays_Public_General_Act_5bc73f5ff4.pdf)
    """

    country = "JM"
    default_language = "en_JM"
    # %s (observed).
    observed_label = tr("%s (observed)")
    supported_languages = ("en_JM", "en_US", "hi", "ur_PK")

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        StaticHolidays.__init__(self, JamaicaStaticHolidays)
        kwargs.setdefault("observed_rule", SUN_TO_NEXT_MON)
        super().__init__(*args, **kwargs)

    def _populate_public_holidays(self):
        # New Year's Day.
        self._add_observed(self._add_new_years_day(tr("New Year's Day")))

        # Ash Wednesday.
        self._add_ash_wednesday(tr("Ash Wednesday"))

        # Good Friday.
        self._add_good_friday(tr("Good Friday"))

        # Easter Monday.
        self._add_easter_monday(tr("Easter Monday"))

        self._add_observed(
            # National Labor Day.
            self._add_holiday_may_23(tr("National Labour Day")),
            rule=SAT_SUN_TO_NEXT_MON,
        )

        if self._year >= 1998:
            # Emancipation Day.
            self._add_observed(self._add_holiday_aug_1(tr("Emancipation Day")))

        # Independence Day.
        self._add_observed(self._add_holiday_aug_6(tr("Independence Day")))

        # National Heroes Day.
        self._add_holiday_3rd_mon_of_oct(tr("National Heroes Day"))

        # Christmas Day.
        self._add_observed(self._add_christmas_day(tr("Christmas Day")), rule=SUN_TO_NEXT_TUE)

        # Boxing Day.
        self._add_christmas_day_two(tr("Boxing Day"))


class JM(Jamaica):
    pass


class JAM(Jamaica):
    pass


class JamaicaStaticHolidays:
    """Jamaica special holidays.

    References:
        * <https://web.archive.org/web/20250916013746/https://jis.gov.jm/monday-december-27-is-a-public-holiday-2/>
        * <https://web.archive.org/web/20220529082149/https://jis.gov.jm/calendar/boxing-day-observed-on-december-27/>
    """

    # Boxing Day.
    boxing_day = tr("Boxing Day")

    special_public_holidays_observed = {
        2010: (DEC, 27, boxing_day),
        2021: (DEC, 27, boxing_day),
    }
