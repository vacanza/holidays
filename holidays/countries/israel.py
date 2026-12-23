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

from holidays.calendars.gregorian import (
    _timedelta,
    FRI,
    SAT,
    JAN,
    FEB,
    MAR,
    APR,
    MAY,
    JUN,
    JUL,
    AUG,
    SEP,
    OCT,
    NOV,
    DEC,
)
from holidays.constants import OPTIONAL, PUBLIC, SCHOOL
from holidays.groups import HebrewCalendarHolidays, StaticHolidays
from holidays.helpers import tr
from holidays.observed_holiday_base import (
    ObservedHolidayBase,
    MON_TO_NEXT_TUE,
    THU_TO_PREV_WED,
    FRI_TO_PREV_WED,
    FRI_TO_PREV_THU,
    SAT_TO_PREV_THU,
    SAT_TO_NEXT_SUN,
    SUN_TO_NEXT_MON,
)


class Israel(ObservedHolidayBase, HebrewCalendarHolidays, StaticHolidays):
    """Israel holidays.

    References:
        * <https://en.wikipedia.org/wiki/Public_holidays_in_Israel>
        * <https://ar.wikipedia.org/wiki/أعياد_يهودية>
        * [Kol Zchut (Jewish holidays)](https://web.archive.org/web/20260513033759/https://www.kolzchut.org.il/ar/أعياد_يهوديّة)
        * <https://web.archive.org/web/20190923042619/https://www.knesset.gov.il/laws/special/heb/jerusalem_day_law.htm>
    """

    country = "IL"
    default_language = "he"
    # %s (observed).
    observed_label = tr("%s (נצפה)")
    supported_categories = (OPTIONAL, PUBLIC, SCHOOL)
    supported_languages = ("ar", "en_US", "he", "th", "uk")
    weekend = {FRI, SAT}
    start_year = 1948

    def __init__(self, *args, **kwargs):
        HebrewCalendarHolidays.__init__(self)
        StaticHolidays.__init__(self, IsraelStaticHolidays)
        kwargs.setdefault("observed_rule", FRI_TO_PREV_THU + SAT_TO_PREV_THU)
        super().__init__(*args, **kwargs)

    def _add_observed(self, dt, name, rule):
        is_observed, _ = super()._add_observed(dt, name, rule=rule)
        if not is_observed:
            self._add_holiday(name, dt)

    def _populate_public_holidays(self):
        # Rosh Hashanah (New Year).
        self._add_rosh_hashanah(tr("ראש השנה"), range(2))

        # Yom Kippur (Day of Atonement).
        self._add_yom_kippur(tr("יום כיפור"))

        # Sukkot (Feast of Tabernacles).
        self._add_sukkot(tr("סוכות"))
        # Simchat Torah / Shemini Atzeret.
        self._add_sukkot(tr("שמחת תורה/שמיני עצרת"), +7)

        # Pesach (Passover).
        self._add_passover(tr("פסח"))
        # Shvi'i shel Pesach (Seventh day of Passover)
        self._add_passover(tr("שביעי של פסח"), +6)

        rule = FRI_TO_PREV_THU + SAT_TO_PREV_THU
        if self._year >= 2004:
            rule += MON_TO_NEXT_TUE
        self._add_observed(
            self._hebrew_calendar.israel_independence_date(self._year),
            # Yom Ha-Atzmaut (Independence Day).
            tr("יום העצמאות"),
            rule,
        )

        # Shavuot.
        self._add_shavuot(tr("שבועות"))

    def _populate_optional_holidays(self):
        # Chol HaMoed Sukkot (Feast of Tabernacles holiday).
        self._add_sukkot(tr("חול המועד סוכות"), range(1, 6))

        if self._year >= 2008:
            # Sigd.
            self._add_yom_kippur(tr("סיגד"), +49)

        # Purim.
        self._add_purim(tr("פורים"))

        # Chol HaMoed Pesach (Passover holiday).
        self._add_passover(tr("חול המועד פסח"), range(1, 6))

        if self._year >= 1963:
            rule = THU_TO_PREV_WED + FRI_TO_PREV_WED
            if self._year >= 2004:
                rule += SUN_TO_NEXT_MON
            self._add_observed(
                _timedelta(self._hebrew_calendar.israel_independence_date(self._year), -1),
                # Yom Hazikaron (Fallen Soldiers and Victims of Terrorism Remembrance Day).
                tr("יום הזיכרון לחללי מערכות ישראל ונפגעי פעולות האיבה"),
                rule,
            )

        if self._year >= 1998:
            # Yom Yerushalayim (Jerusalem Day).
            self._add_lag_baomer(tr("יום ירושלים"), +10)

        self._add_observed(
            self._hebrew_calendar.tisha_bav_date(self._year),
            # Tisha B'Av (Tisha B'Av, fast).
            tr("תשעה באב"),
            SAT_TO_NEXT_SUN,
        )

    def _populate_school_holidays(self):
        # Chol HaMoed Sukkot (Feast of Tabernacles holiday).
        self._add_sukkot(tr("חול המועד סוכות"), range(1, 6))

        # Hanukkah.
        self._add_hanukkah(tr("חנוכה"), range(8))

        self._add_observed(
            _timedelta(self._hebrew_calendar.purim_date(self._year), -1),
            # Ta'anit Ester (Fast of Esther).
            tr("תענית אסתר"),
            SAT_TO_PREV_THU,
        )

        # Purim.
        self._add_purim(tr("פורים"))

        # Chol HaMoed Pesach (Passover holiday).
        self._add_passover(tr("חול המועד פסח"), range(1, 6))

        # Lag Ba'omer (Lag BaOmer).
        self._add_lag_baomer(tr("ל״ג בעומר"))


class IL(Israel):
    pass


class ISR(Israel):
    pass


class IsraelStaticHolidays:
    """Israel special holidays.

    Election day is a day of rest by law. General elections since 1951 and the 2001 election
    for Prime Minister are listed.

    References:
        * [Second Knesset Elections Law, 1951, section 7](https://web.archive.org/web/20261223143935/https://fs.knesset.gov.il/1/law/1_lsr_208018.pdf)
        * [Knesset Elections Law, 1955, section 8](https://web.archive.org/web/20261223143940/https://fs.knesset.gov.il/2/law/2_lsr_311000.pdf)
        * [Basic Law: The Knesset, 1958, section 10](https://web.archive.org/web/20261221070524/https://main.knesset.gov.il/EN/activity/Documents/BasicLawsPDF/BasicLawTheKnesset.pdf)
        * [2001 Prime Minister election](https://web.archive.org/web/20261223144617/https://jewishvirtuallibrary.org/the-2001-elections)
        * [Election dates, 1949-2022](https://web.archive.org/web/20251102171443/https://www.gov.il/en/pages/election-committee-history)
        * [2026 election](https://web.archive.org/web/20261223144631/https://fs.knesset.gov.il/globaldocs/MMM/5f2a04f4-df63-f111-a13e-005056aa7c52/2_5f2a04f4-df63-f111-a13e-005056aa7c52_11_21813.pdf)

    The Central Elections Committee list has two typos in its Gregorian dates. The Hebrew dates
    next to them, 11 Shevat 5773 and 4 Nisan 5779, are January 22, 2013 and April 9, 2019.
    """

    # Election Day.
    election_day = tr("יום הבחירות")

    special_public_holidays = {
        1951: (JUL, 30, election_day),
        1955: (JUL, 26, election_day),
        1959: (NOV, 3, election_day),
        1961: (AUG, 15, election_day),
        1965: (NOV, 2, election_day),
        1969: (OCT, 28, election_day),
        1973: (DEC, 31, election_day),
        1977: (MAY, 17, election_day),
        1981: (JUN, 30, election_day),
        1984: (JUL, 23, election_day),
        1988: (NOV, 1, election_day),
        1992: (JUN, 23, election_day),
        1996: (MAY, 29, election_day),
        1999: (MAY, 17, election_day),
        2001: (FEB, 6, election_day),
        2003: (JAN, 28, election_day),
        2006: (MAR, 28, election_day),
        2009: (FEB, 10, election_day),
        2013: (JAN, 22, election_day),
        2015: (MAR, 17, election_day),
        2019: (
            (APR, 9, election_day),
            (SEP, 17, election_day),
        ),
        2020: (MAR, 2, election_day),
        2021: (MAR, 23, election_day),
        2022: (NOV, 1, election_day),
        2026: (OCT, 27, election_day),
    }
