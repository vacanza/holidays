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

from holidays.calendars.gregorian import JUL, NOV
from holidays.groups import ChristianHolidays, InternationalHolidays, StaticHolidays
from holidays.helpers import tr
from holidays.observed_holiday_base import ObservedHolidayBase


class Liberia(ObservedHolidayBase, ChristianHolidays, InternationalHolidays, StaticHolidays):
    """Liberia holidays.

    References:
        * [Patriotic and Cultural Observances Law 1956](http://archive.today/2026.01.22-053103/http://www.liberlii.org/lr/legis/codes/pacolt25lcolr654/)

    Inauguration Day is celebrated on the first Monday of January in the year after the
    Presidential elections.
    """

    country = "LR"
    default_language = "en_LR"
    # %s (observed).
    observed_label = tr("%s (observed)")
    start_year = 1957
    supported_languages = ("en_LR", "en_US", "ur_PK")

    def __init__(
        self,
        years=None,
        expand=True,  # noqa: FBT002 - Preserve HolidayBase positional compatibility.
        observed=True,  # noqa: FBT002 - Preserve HolidayBase positional compatibility.
        subdiv=None,
        prov=None,
        state=None,
        language=None,
        categories=None,
        **kwargs,
    ):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        StaticHolidays.__init__(self, LiberiaStaticHolidays)
        super().__init__(
            years=years,
            expand=expand,
            observed=observed,
            subdiv=subdiv,
            prov=prov,
            state=state,
            language=language,
            categories=categories,
            **kwargs,
        )

    def _populate_public_holidays(self):
        # New Year's Day.
        self._add_new_years_day(tr("New Year's Day"))

        if self._year in {1960, 1964, 1968, 1972, 1976, 1986, 1998, 2006, 2012, 2018, 2024}:
            # Inauguration Day.
            self._add_holiday_1st_mon_of_jan(tr("Inauguration Day"))

        # Armed Forces Day.
        self._add_holiday_feb_11(tr("Armed Forces Day"))

        # Decoration Day.
        self._add_holiday_2nd_wed_of_mar(tr("Decoration Day"))

        # J. J. Roberts Memorial Birthday.
        self._add_holiday_mar_15(tr("J. J. Roberts Memorial Birthday"))

        # Fasting and Prayer Day.
        self._add_holiday_2nd_fri_of_apr(tr("Fasting and Prayer Day"))

        if self._year >= 1960:
            # National Unification and Integration Day.
            self._add_holiday_may_14(tr("National Unification and Integration Day"))

        # Independence Day.
        self._add_holiday_jul_26(tr("Independence Day"))

        # National Flag Day.
        self._add_holiday_aug_24(tr("National Flag Day"))

        # Thanksgiving Day.
        self._add_holiday_1st_thu_of_nov(tr("Thanksgiving Day"))

        # Tubman Administration Goodwill Day.
        self._add_holiday_nov_29(tr("Tubman Administration Goodwill Day"))

        # Christmas Day.
        self._add_christmas_day(tr("Christmas Day"))


class LR(Liberia):
    pass


class LBR(Liberia):
    pass


class LiberiaStaticHolidays:
    """Liberia special holidays.

    References:
        * [2026 Independence Day observance](https://mofa.gov.lr/media/press-releases/president-boakai-declares-sunday-july-26-2026-179-independence-day)
        * [2026 Tubman birthday observance](https://mofa.gov.lr/media/press-releases/president-boakai-declares-november-29-2026-former-president-tubman-131st-birth)
    """

    special_public_holidays_observed = {
        2026: (
            # Independence Day.
            (JUL, 27, tr("Independence Day")),
            # Tubman Administration Goodwill Day.
            (NOV, 30, tr("Tubman Administration Goodwill Day")),
        ),
    }
