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

from holidays.calendars.gregorian import MAY, SEP, OCT
from holidays.groups import ChristianHolidays, InternationalHolidays, StaticHolidays
from holidays.helpers import tr
from holidays.holiday_base import HolidayBase


class Lesotho(HolidayBase, ChristianHolidays, InternationalHolidays, StaticHolidays):
    """Lesotho holidays.

    References:
        * <https://en.wikipedia.org/wiki/Public_holidays_in_Lesotho>
        * [Act No. 7 of 1995](https://web.archive.org/web/20220508094900/https://www.ilo.org/dyn/travail/docs/2093/Public%20Holidays%20Act%201995.pdf)
        * <https://web.archive.org/web/20250317192347/https://www.timeanddate.com/holidays/lesotho/>
    """

    country = "LS"
    default_language = "en_LS"
    start_year = 1996
    supported_languages = ("en_LS", "en_US", "kn", "ur_PK")

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        StaticHolidays.__init__(self, LesothoStaticHolidays)
        super().__init__(*args, **kwargs)

    def _populate_public_holidays(self):
        # New Year's Day.
        self._add_new_years_day(tr("New Year's Day"))

        # Moshoeshoe's Day.
        self._add_holiday_mar_11(tr("Moshoeshoe's Day"))

        if self._year <= 2002:
            # Heroes Day.
            self._add_holiday_apr_4(tr("Heroes Day"))

        if self._year >= 2003:
            # Africa/Heroes Day.
            self._add_africa_day(tr("Africa/Heroes Day"))

        # Good Friday.
        self._add_good_friday(tr("Good Friday"))

        # Easter Monday.
        self._add_easter_monday(tr("Easter Monday"))

        # Workers' Day.
        self._add_labor_day(tr("Workers' Day"))

        # Ascension Day.
        self._add_ascension_thursday(tr("Ascension Day"))

        # King's Birthday.
        name = tr("King's Birthday")
        # https://en.wikipedia.org/wiki/Letsie_III
        if self._year >= 1998:
            self._add_holiday_jul_17(name)
        else:
            self._add_holiday_may_2(name)

        # Independence Day.
        self._add_holiday_oct_4(tr("Independence Day"))

        # Christmas Day.
        self._add_christmas_day(tr("Christmas Day"))

        # Boxing Day.
        self._add_christmas_day_two(tr("Boxing Day"))


class LS(Lesotho):
    pass


class LSO(Lesotho):
    pass


class LesothoStaticHolidays:
    """Lesotho special holidays.

    References:
        * [2022 General Election Day](https://web.archive.org/web/20260610033247/https://www.gov.ls/download/7th-october-2022-is-a-public-holiday-home-affairs/)
        * [2023 Local Government Election Day](https://web.archive.org/web/20260711020808/https://www.lena.gov.ls/local-govt-day-appointed-public-holiday/)
    """

    special_public_holidays = {
        # Africa Day.
        2002: (MAY, 25, tr("Africa Day")),
        # General Election Day.
        2022: (OCT, 7, tr("General Election Day")),
        # Local Government Election Day.
        2023: (SEP, 29, tr("Local Government Election Day")),
    }
