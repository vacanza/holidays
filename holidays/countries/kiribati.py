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

from holidays.groups import ChristianHolidays, InternationalHolidays
from holidays.helpers import tr
from holidays.observed_holiday_base import (
    ObservedHolidayBase,
    SAT_SUN_TO_NEXT_MON,
    SAT_SUN_TO_NEXT_MON_TUE,
)


class Kiribati(ObservedHolidayBase, ChristianHolidays, InternationalHolidays):
    """Kiribati holidays.

    References:
        * [Public Holidays Ordinance](https://web.archive.org/web/20250130150749/https://www.paclii.org/ki/legis/consol_act/pho216/)
        * [Public Holidays (Amendment) Act 2002](https://web.archive.org/web/20250130161614/https://www.paclii.org/ki/legis/num_act/pha2002243/)
        * [Public Holidays Act Consolidated](https://web.archive.org/web/20250404213705/https://www.paclii.org/ki/legis/consol_act/pho216.pdf)

    Note:
        The 2025 holidays list for Kiribati
        (http://web.archive.org/web/20250808191339/https://www.pso.gov.ki/kiribati-national-public-holidays-2025/)
        mentions the following holidays even though they do not appear in the law:
        Labor Day, National Culture and Senior Citizens Day, National Police Day, and World
        Teachers' Day.

        Additionally, the list shows that traditional holidays (International Women's Day,
        Labor Day, Gospel Day, and Human Rights and Peace Day) were celebrated on different
        dates than usual, seemingly shifting Thursday/Saturday holidays to the adjacent Friday.
        No legal provision or start year was cited for this adjustment.
    """

    country = "KI"
    default_language = "en_KI"
    # %s (observed).
    observed_label = tr("%s (observed)")
    start_year = 1980
    supported_languages = ("en_KI", "en_US")

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        kwargs.setdefault("observed_rule", SAT_SUN_TO_NEXT_MON)
        super().__init__(*args, **kwargs)

    def _populate_public_holidays(self):
        # New Year's Day.
        self._add_observed(self._add_new_years_day(tr("New Year's Day")))

        if self._year >= 2003:
            # International Women's Day.
            self._add_observed(self._add_womens_day(tr("International Women's Day")))

        # Good Friday.
        self._add_good_friday(tr("Good Friday"))

        if self._year <= 2002:
            # Holy Saturday.
            self._add_holy_saturday(tr("Holy Saturday"))

        # Easter Monday.
        self._add_easter_monday(tr("Easter Monday"))

        if self._year >= 2003:
            # National Health Day.
            self._add_observed(self._add_holiday_apr_19(tr("National Health Day")))

        if 1993 <= self._year <= 2002:
            # Public Holiday.
            self._add_observed(self._add_holiday_may_9(tr("Public Holiday")))

        if self._year >= 2002:
            # Gospel Day.
            self._add_holiday_jul_11(tr("Gospel Day"))

        if self._year >= 1993:
            self._add_observed(
                # National Day - Independence Anniversary.
                self._add_holiday_jul_12(tr("National Day - Independence Anniversary"))
            )

        if self._year >= 2002:
            # National Day (in honor of Unimwane).
            self._add_holiday_jul_15(tr("National Day (in honor of Unimwane)"))
            # National Day (in honor of Unaine).
            self._add_observed(self._add_holiday_jul_16(tr("National Day (in honor of Unaine)")))

        if self._year <= 2002:
            # Public Holiday.
            self._add_holiday_1st_mon_of_aug(tr("Public Holiday"))
        else:
            # Youth Day.
            self._add_observed(self._add_holiday_aug_5(tr("Youth Day")))

        if self._year <= 1992:
            # Public Holiday.
            self._add_observed(self._add_holiday_nov_10(tr("Public Holiday")))

        if self._year >= 1993:
            # Human Rights and Peace Day.
            name = tr("Human Rights and Peace Day")
            self._add_observed(
                self._add_holiday_dec_9(name)
                if self._year >= 2003
                else self._add_holiday_dec_10(name)
            )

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


class KI(Kiribati):
    pass


class KIR(Kiribati):
    pass
