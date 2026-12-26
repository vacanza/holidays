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

from holidays.calendars.gregorian import DEC, _timedelta
from holidays.calendars.julian_revised import JULIAN_REVISED_CALENDAR
from holidays.constants import HALF_DAY, PUBLIC
from holidays.groups import ChristianHolidays, InternationalHolidays, StaticHolidays
from holidays.helpers import tr
from holidays.mixins.child_entity import ChildEntity
from holidays.observed_holiday_base import (
    ObservedHolidayBase,
    SAT_SUN_TO_PREV_FRI,
    SAT_SUN_TO_NEXT_MON,
    SAT_SUN_TO_NEXT_MON_TUE,
    SAT_SUN_TO_NONE,
)


class Euronext(ObservedHolidayBase, ChristianHolidays, InternationalHolidays, StaticHolidays):
    """Euronext holidays.

    Euronext cash and derivatives markets (Amsterdam, Athens, Brussels, Dublin, Lisbon,
    Milan, Oslo and Paris) share a common holiday calendar with a small number of
    market-specific closures.

    References:
        * [2019-2020](https://web.archive.org/web/20191229072655/https://www.euronext.com/en/trade/trading-hours-holidays)
        * [Oslo 2019-2020](https://web.archive.org/web/20191214032113/https://www.oslobors.no/ob_eng/Oslo-Boers/About-Oslo-Boers/Opening-hours)
        * [Milan 2019-2020](https://web.archive.org/web/20201116162745/https://www.borsaitaliana.it/borsaitaliana/calendario-e-orari-di-negoziazione/calendario-borsa-orari-di-negoziazione.htm)
        * [Milan 2021](https://web.archive.org/web/20210731183820/https://www.borsaitaliana.it/borsaitaliana/calendario-e-orari-di-negoziazione/calendario-borsa-orari-di-negoziazione.htm)
        * [Milan 2022](https://web.archive.org/web/20220117042810/https://www.borsaitaliana.it/borsaitaliana/calendario-e-orari-di-negoziazione/calendario-borsa-orari-di-negoziazione.en.htm)
        * [2021-2026](https://web.archive.org/web/20261014184052/https://www.euronext.com/en/trading/trading-hours-holidays)
        * [2027 Euronext holiday calendar](https://web.archive.org/web/20261207042619/https://www.euronext.com/en/media/16439/download)
        * [Athens](https://web.archive.org/web/20260529145754/https://athens.euronext.com/en/trade/trading-model/calendar)
    """

    # Euronext N.V. stock ticker.
    market = "ENX"
    default_language = "en_GB"
    # Substitute for %s.
    observed_label = tr("Substitute for %s")
    supported_languages = ("el", "en_GB", "en_US", "fr", "it", "nl", "no", "pt_PT", "uk", "zh_CN")
    supported_categories = (HALF_DAY, PUBLIC)
    subdivisions: tuple[str, ...] = (
        "XAMS",  # Amsterdam.
        "XATH",  # Athens.
        "XBRU",  # Brussels.
        "XDUB",  # Dublin.
        "XLIS",  # Lisbon.
        "XMIL",  # Milan.
        "XOSL",  # Oslo.
        "XPAR",  # Paris.
    )
    start_year = 2019

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        StaticHolidays.__init__(self, EuronextStaticHolidays)
        kwargs.setdefault("observed_rule", SAT_SUN_TO_NONE)
        super().__init__(*args, **kwargs)

    def _populate_public_holidays(self):
        # New Year's Day.
        self._move_holiday_forced(self._add_new_years_day(tr("New Year's Day")))

        # Good Friday.
        self._add_good_friday(tr("Good Friday"))

        # Easter Monday.
        self._add_easter_monday(tr("Easter Monday"))

        # Labor Day.
        self._move_holiday_forced(self._add_labor_day(tr("Labour Day")))

        # Christmas Day.
        self._move_holiday_forced(self._add_christmas_day(tr("Christmas Day")))

        # Saint Stephen's Day.
        self._move_holiday_forced(self._add_christmas_day_two(tr("Saint Stephen's Day")))

    def _populate_half_day_holidays(self):
        if self.subdiv is None or self.subdiv in {"XMIL", "XOSL", "XATH"}:
            return None

        is_xdub = self.subdiv == "XDUB"
        close_label = (
            # %s (markets close at 2:00pm CET).
            tr("%s (markets close at 14:00 CET)")
            if is_xdub
            # %s (markets close at 2:05pm CET).
            else tr("%s (markets close at 14:05 CET)")
        )
        rule = SAT_SUN_TO_PREV_FRI if is_xdub else SAT_SUN_TO_NONE

        self._move_holiday_forced(
            # Christmas Eve.
            self._add_christmas_eve(self._format_holiday_name(close_label, tr("Christmas Eve"))),
            rule=rule,
        )

        self._move_holiday_forced(
            # New Year's Eve.
            self._add_new_years_eve(self._format_holiday_name(close_label, tr("New Year's Eve"))),
            rule=rule,
        )

    def _populate_subdiv_xath_public_holidays(self):
        if self._year <= 2025:
            return None

        # Epiphany.
        self._move_holiday_forced(self._add_epiphany_day(tr("Epiphany")))

        # National Holiday.
        self._move_holiday_forced(self._add_holiday_mar_25(tr("National Holiday")))

        # Ash Monday.
        ash_monday = self._add_ash_monday(tr("Ash Monday"), calendar=JULIAN_REVISED_CALENDAR)

        # Orthodox Easter (Ash Monday + 48 days), for the coincidence check below.
        orthodox_easter = _timedelta(ash_monday, +48)

        # Good Friday (Orthodox) and Easter Monday (Orthodox), unless Orthodox
        # Easter coincides with Catholic Easter.
        if orthodox_easter != self._easter_sunday:
            # Good Friday (Orthodox).
            self._add_good_friday(tr("Good Friday (Orthodox)"), calendar=JULIAN_REVISED_CALENDAR)

            self._add_easter_monday(
                # Easter Monday (Orthodox).
                tr("Easter Monday (Orthodox)"),
                calendar=JULIAN_REVISED_CALENDAR,
            )

        # Pentecost Monday.
        self._add_pentecost_monday(tr("Whit Monday"), calendar=JULIAN_REVISED_CALENDAR)

        # Assumption Day.
        self._move_holiday_forced(self._add_assumption_of_mary_day(tr("Assumption Day")))

        # National Holiday.
        self._move_holiday_forced(self._add_holiday_oct_28(tr("National Holiday")))

        # Christmas Eve.
        self._move_holiday_forced(self._add_christmas_eve(tr("Christmas Eve")))

        if self._year >= 2027:
            # New Year's Eve.
            self._move_holiday_forced(self._add_new_years_eve(tr("New Year's Eve")))

    def _populate_subdiv_xdub_public_holidays(self):
        if self._year >= 2021:
            # Irish May Bank Holiday.
            self._add_holiday_1st_mon_of_may(tr("Irish May Bank Holiday"))

        self._move_holiday(
            # New Year's Day.
            self._add_new_years_day(tr("New Year's Day")),
            rule=SAT_SUN_TO_NEXT_MON,
            force_observed=True,
            show_observed_label=True,
        )

        self._move_holiday(
            # Christmas Day.
            self._add_christmas_day(tr("Christmas Day")),
            rule=SAT_SUN_TO_NEXT_MON_TUE,
            force_observed=True,
            show_observed_label=True,
        )

        self._move_holiday(
            # Saint Stephen's Day.
            self._add_christmas_day_two(tr("Saint Stephen's Day")),
            rule=SAT_SUN_TO_NEXT_MON_TUE,
            force_observed=True,
            show_observed_label=True,
        )

    def _populate_subdiv_xmil_public_holidays(self):
        # Assumption Day.
        self._move_holiday_forced(self._add_assumption_of_mary_day(tr("Assumption Day")))

        if self._year != 2027:
            # Christmas Eve.
            self._move_holiday_forced(self._add_christmas_eve(tr("Christmas Eve")))

            # New Year's Eve.
            self._move_holiday_forced(self._add_new_years_eve(tr("New Year's Eve")))

    def _populate_subdiv_xosl_public_holidays(self):
        # Maundy Thursday.
        self._add_holy_thursday(tr("Maundy Thursday"))

        # Ascension Day.
        self._add_ascension_thursday(tr("Ascension Day"))

        # Constitution Day.
        self._move_holiday_forced(self._add_holiday_may_17(tr("Constitution Day")))

        # Pentecost Monday.
        self._add_pentecost_monday(tr("Whit Monday"))

        # Christmas Eve.
        self._move_holiday_forced(self._add_christmas_eve(tr("Christmas Eve")))

        # New Year's Eve.
        self._move_holiday_forced(self._add_new_years_eve(tr("New Year's Eve")))

    def _populate_subdiv_xosl_half_day_holidays(self):
        # %s (markets close at 1:00pm CET).
        close_1pm_label = tr("%s (markets close at 13:00 CET)")

        self._add_holiday_4_days_prior_easter(
            # Wednesday before Easter.
            self._format_holiday_name(close_1pm_label, tr("Wednesday before Easter"))
        )


class EuronextStaticHolidays:
    special_xmil_half_day_holidays = {
        2027: (
            # Christmas Eve.
            (DEC, 24, tr("Christmas Eve")),
            # New Year's Eve.
            (DEC, 31, tr("New Year's Eve")),
        ),
    }


class ENX(Euronext):
    pass


class XAMS(ChildEntity, Euronext):
    parent_entity = Euronext
    parent_entity_subdivision_code = "XAMS"


class XATH(ChildEntity, Euronext):
    parent_entity = Euronext
    parent_entity_subdivision_code = "XATH"


class XBRU(ChildEntity, Euronext):
    parent_entity = Euronext
    parent_entity_subdivision_code = "XBRU"


class XDUB(ChildEntity, Euronext):
    parent_entity = Euronext
    parent_entity_subdivision_code = "XDUB"


class XLIS(ChildEntity, Euronext):
    parent_entity = Euronext
    parent_entity_subdivision_code = "XLIS"


class XMIL(ChildEntity, Euronext):
    parent_entity = Euronext
    parent_entity_subdivision_code = "XMIL"


class XOSL(ChildEntity, Euronext):
    parent_entity = Euronext
    parent_entity_subdivision_code = "XOSL"


class XPAR(ChildEntity, Euronext):
    parent_entity = Euronext
    parent_entity_subdivision_code = "XPAR"
