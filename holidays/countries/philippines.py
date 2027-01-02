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

from holidays.calendars import _CustomChineseHolidays, _CustomIslamicHolidays
from holidays.calendars.gregorian import JAN, FEB, APR, MAY, JUN, JUL, AUG, SEP, OCT, NOV, DEC
from holidays.constants import PUBLIC, WORKDAY
from holidays.groups import (
    ChineseCalendarHolidays,
    ChristianHolidays,
    InternationalHolidays,
    IslamicHolidays,
    StaticHolidays,
)
from holidays.helpers import tr
from holidays.holiday_base import HolidayBase


class Philippines(
    HolidayBase,
    ChineseCalendarHolidays,
    ChristianHolidays,
    InternationalHolidays,
    IslamicHolidays,
    StaticHolidays,
):
    """Philippines holidays.

    References:
        * <https://en.wikipedia.org/wiki/Public_holidays_in_the_Philippines>
        * [Revised Administrative Code of 1987](https://web.archive.org/web/20241203234427/https://www.officialgazette.gov.ph/1987/07/25/executive-order-no-292-book-ichapter-7-regular-holidays-and-nationwide-special-days/)
        * [Nationwide holidays 2018-2025](https://web.archive.org/web/20240515022447/https://www.officialgazette.gov.ph/nationwide-holidays/2018/)
        * [Republic Act No. 9177](https://web.archive.org/web/20230930164310/https://www.officialgazette.gov.ph/2002/11/13/republic-act-no-9177/)
        * [Republic Act No. 9256](https://web.archive.org/web/20240706140401/https://www.officialgazette.gov.ph/2004/02/25/republic-act-no-9256/)
        * [Republic Act No. 9492](https://web.archive.org/web/20250413180041/http://www.officialgazette.gov.ph/2007/07/24/republic-act-no-9492/)
        * [Republic Act No. 9645](https://web.archive.org/web/20231014172648/https://www.officialgazette.gov.ph/2009/06/12/republic-act-no-9645/)
        * [Republic Act No. 9849](https://web.archive.org/web/20250424053703/http://officialgazette.gov.ph/2009/12/11/republic-act-no-9849/)
        * [Republic Act No. 10966](https://web.archive.org/web/20250419183417/http://www.officialgazette.gov.ph/2017/12/28/republic-act-no-10966/)
        * [Republic Act No. 11370](https://web.archive.org/web/20230915093809/https://www.officialgazette.gov.ph/2019/08/08/republic-act-no-11370/)
        * [Republic Act No. 12228](https://archive.org/details/20250709-ra-12228)
        * [Proclamation No. 1462/2008](https://web.archive.org/web/20250525144045/https://lawphil.net/executive/proc/proc2008/proc_1462_2008.html)
        * [Proclamation No. 1471/2008](https://web.archive.org/web/20250525153525/https://lawphil.net/executive/proc/proc2008/proc_1471_2008.html)
        * [Proclamation No. 1695/2008](https://web.archive.org/web/20250525145156/https://lawphil.net/executive/proc/proc2008/proc_1695_2008.html)
        * [Proclamation No. 1752/2009](https://web.archive.org/web/20250525144858/https://lawphil.net/executive/proc/proc2009/proc_1752_2009.html)
        * [Proclamation No. 1851/2009](https://web.archive.org/web/20250525151707/https://lawphil.net/executive/proc/proc2009/proc_1851_2009.html)
        * [Proclamation No. 1874-B/2009](https://web.archive.org/web/20260211071711/https://legaldex.com/laws/declaring-september-7-2009-the-day-of-interment-of-ka-1)
        * [Proclamation No. 2020/2010](https://web.archive.org/web/20220104135423/https://www.officialgazette.gov.ph/2010/03/01/proclamation-no-2020-s-2010/)
        * [Proclamation No. 2029/2010](https://web.archive.org/web/20250525151530/https://lawphil.net/executive/proc/proc2010/proc_2029_2010.html)
        * [Proclamation No. 2043/2010](https://web.archive.org/web/20250525150115/https://lawphil.net/executive/proc/proc2010/proc_2043_2010.html)
        * [Proclamation No. 2085/2010](https://web.archive.org/web/20250525144411/https://lawphil.net/executive/proc/proc2010/proc_2085_2010.html)
        * [Proclamation No. 13/2010](https://web.archive.org/web/20250525152811/https://lawphil.net/executive/proc/proc2010/proc_13_2010.html)
        * [Proclamation No. 48/2010](https://web.archive.org/web/20250525151840/https://lawphil.net/executive/proc/proc2010/proc_48_2010.html)
        * [Proclamation No. 60/2010](https://web.archive.org/web/20180811222523/http://www.officialgazette.gov.ph/2010/11/09/proclamation-no-60-s-2010/)
        * [Proclamation No. 150/2011](https://web.archive.org/web/20170707175542/http://www.officialgazette.gov.ph/2011/04/18/proclamation-no-150-s-2011/)
        * [Proclamation No. 154/2011](https://web.archive.org/web/20230915093802/https://www.officialgazette.gov.ph/2011/04/26/proclamation-no-154-s-2011/)
        * [Proclamation No. 265/2011](https://web.archive.org/web/20170724020811/http://www.officialgazette.gov.ph/2011/10/10/proclamation-no-265-s-2011/)
        * [Proclamation No. 360/2012](https://web.archive.org/web/20220625173349/https://www.officialgazette.gov.ph/2012/03/29/proclamation-no-360-s-2012/)
        * [Proclamation No. 361/2012](https://web.archive.org/web/20220625161137/https://www.officialgazette.gov.ph/2012/03/29/proclamation-no-361-s-2012/)
        * [Proclamation No. 459/2012](https://web.archive.org/web/20230302044640/https://www.officialgazette.gov.ph/2012/08/16/proclamation-no-459-s-2012/)
        * [Proclamation No. 571/2013](https://web.archive.org/web/20170929074535/http://www.officialgazette.gov.ph/2013/04/23/proclamation-no-571-s-2013/)
        * [Proclamation No. 656/2013](https://web.archive.org/web/20170929074128/http://www.officialgazette.gov.ph/2013/09/25/proclamation-no-656-s-2013/)
        * [Proclamation No. 1254/2016](https://web.archive.org/web/20180915150714/http://www.officialgazette.gov.ph/2016/04/25/proclamation-no-1254-s-2016/)
        * [Proclamation No. 6/2016](https://web.archive.org/web/20170708064549/http://www.officialgazette.gov.ph/2016/07/04/proclamation-no-6-s-2016/)
        * [Proclamation No. 50/2016](https://web.archive.org/web/20230902111237/https://www.officialgazette.gov.ph/2016/08/16/proclamation-no-50-s-2016/)
        * [Proclamation No. 56/2016](https://web.archive.org/web/20181212100545/http://www.officialgazette.gov.ph/2016/09/05/proclamation-no-56-s-2016/)
        * [Proclamation No. 117/2016](https://web.archive.org/web/20210911142920/https://www.officialgazette.gov.ph/2016/12/13/proclamation-no-117-s-2016/)
        * [Proclamation No. 297/2017](https://web.archive.org/web/20180814200556/http://www.officialgazette.gov.ph/2017/08/29/proclamation-no-297-s-2017/)
        * [Proclamation No. 944/2020](https://web.archive.org/web/20250428055016/https://www.officialgazette.gov.ph/2020/05/19/proclamation-no-944-s-2020/)
        * [Proclamation No. 985/2020](https://web.archive.org/web/20230901112559/https://www.officialgazette.gov.ph/2020/07/29/proclamation-no-985-s-2020/)
        * [Proclamation No. 90/2022](https://web.archive.org/web/20231026052921/https://www.officialgazette.gov.ph/2022/11/09/proclamation-no-90-s-2022/)
        * [Proclamation No. 115/2022](https://web.archive.org/web/20230323173335/https://www.officialgazette.gov.ph/2022/12/22/proclamation-no-115-s-2022/)
        * [Proclamation No. 665/2024](https://archive.org/details/20241015-proc-665-frm)
        * [Proclamation No. 727/2024](https://archive.org/details/20241030-proc-727)
        * [Proclamation No. 729/2024](https://archive.org/details/20241030-proc-729-frm)
        * [Proclamation No. 839/2025](https://archive.org/details/20250320-proc-839-frm_202506)
        * [Proclamation No. 878/2025](https://archive.org/details/20250506-proc-878-frm_202506)
        * [Proclamation No. 911/2025](https://archive.org/details/20250521-proc-911-frm_20250606_1800)
        * [Proclamation No. 1006/2025](https://archive.org/details/20250903-proc-1006-frm)
        * [Proclamation No. 1189/2026](https://archive.org/details/20260312-proc-1189)
        * [Proclamation No. 1264/2026](https://archive.org/details/20260521-proc-1264)
        * [Proclamation No. 1427/2026](https://archive.org/details/20260908-proc-1427)
    """

    country = "PH"
    supported_categories = (PUBLIC, WORKDAY)
    default_language = "en_PH"
    # %s (estimated).
    estimated_label = tr("%s (estimated)")
    supported_languages = ("en_PH", "en_US", "fil", "kn", "th")
    start_year = 1988

    def __init__(self, *args, islamic_show_estimated: bool = True, **kwargs):
        """
        Args:
            islamic_show_estimated:
                Whether to add "estimated" label to Islamic holidays name
                if holiday date is estimated.
        """
        ChineseCalendarHolidays.__init__(self, cls=PhilippinesChineseHolidays)
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        IslamicHolidays.__init__(
            self, cls=PhilippinesIslamicHolidays, show_estimated=islamic_show_estimated
        )
        StaticHolidays.__init__(self, cls=PhilippinesStaticHolidays)
        super().__init__(*args, **kwargs)

    def _populate_public_holidays(self):
        # New Year's Day.
        self._add_new_years_day(tr("New Year's Day"))

        if self._year >= 2012 and self._year not in {2013, 2023}:
            # Chinese New Year.
            self._add_chinese_new_years_day(tr("Chinese New Year"))

        if self._year == 2008 or 2016 <= self._year <= 2023:
            dates_obs = {
                2023: (FEB, 24),
            }
            self._add_holiday(
                # EDSA People Power Revolution Anniversary.
                tr("EDSA People Power Revolution Anniversary"),
                dates_obs.get(self._year, (FEB, 25)),
            )

        # Maundy Thursday.
        self._add_holy_thursday(tr("Maundy Thursday"))

        # Good Friday.
        self._add_good_friday(tr("Good Friday"))

        if self._year >= 2008:
            # Black Saturday.
            self._add_holy_saturday(tr("Black Saturday"))

        dates_obs = {
            2008: (APR, 7),
            2009: (APR, 6),
            2023: (APR, 10),
        }
        # Day of Valor.
        self._add_holiday(tr("Araw ng Kagitingan"), dates_obs.get(self._year, (APR, 9)))

        dates_obs = {
            2010: (MAY, 3),
        }
        # Labor Day.
        self._add_holiday(tr("Labor Day"), dates_obs.get(self._year, (MAY, 1)))

        dates_obs = {
            2007: (JUN, 11),
            2008: (JUN, 9),
            2010: (JUN, 14),
        }
        # Independence Day.
        self._add_holiday(tr("Independence Day"), dates_obs.get(self._year, (JUN, 12)))

        if self._year >= 2004:
            dates_obs = {
                2007: (AUG, 20),
                2008: (AUG, 18),
                2024: (AUG, 23),
            }
            # Ninoy Aquino Day.
            self._add_holiday(tr("Ninoy Aquino Day"), dates_obs.get(self._year, (AUG, 21)))

        # National Heroes Day.
        name = tr("National Heroes Day")
        if self._year >= 2007:
            self._add_holiday_last_mon_of_aug(name)
        else:
            self._add_holiday_last_sun_of_aug(name)

        # All Saints' Day.
        self._add_all_saints_day(tr("All Saints' Day"))

        dates_obs = {
            2008: (DEC, 1),
            2010: (NOV, 29),
            2023: (NOV, 27),
        }
        # Bonifacio Day.
        self._add_holiday(tr("Bonifacio Day"), dates_obs.get(self._year, (NOV, 30)))

        if self._year >= 2018:
            # Immaculate Conception.
            self._add_immaculate_conception_day(tr("Feast of the Immaculate Conception of Mary"))

        # Christmas Day.
        self._add_christmas_day(tr("Christmas Day"))

        dates_obs = {
            2010: (DEC, 27),
        }
        # Rizal Day.
        self._add_holiday(tr("Rizal Day"), dates_obs.get(self._year, (DEC, 30)))

        if self._year not in {2021, 2022}:
            # New Year's Eve.
            self._add_new_years_eve(tr("Last Day of the Year"))

        if self._year >= 2002:
            # Eid al-Fitr.
            self._add_eid_al_fitr_day(tr("Eid'l Fitr"))

        if self._year >= 2010:
            # Eid al-Adha.
            self._add_eid_al_adha_day(tr("Eid'l Adha"))

    def _populate_workday_holidays(self):
        # Added from 2025 onwards as first decreed in Proclamation No. 727/2024.
        if self._year >= 2025:
            # EDSA People Power Revolution Anniversary.
            self._add_holiday_feb_25(tr("EDSA People Power Revolution Anniversary"))

        # Added by Republic Act No. 9645 in 2009.
        # Declared as special non-working day in 2025 by Proclamation No. 729/2024.
        if self._year >= 2009 and self._year != 2025:
            # Founding Anniversary of Iglesia ni Cristo.
            self._add_holiday_jul_27(tr("Founding Anniversary of Iglesia ni Cristo"))

        # Republic Act No. 11370.
        if self._year >= 2019:
            # Nativity Of Mary.
            self._add_nativity_of_mary_day(tr("Feast of the Nativity of the Blessed Virgin Mary"))

        # Republic Act No. 12228.
        if self._year >= 2025:
            # Sheikh Karim'ul Makhdum Day.
            self._add_holiday_nov_7(tr("Sheikh Karim'ul Makhdum Day"))


class PH(Philippines):
    pass


class PHL(Philippines):
    pass


class PhilippinesChineseHolidays(_CustomChineseHolidays):
    LUNAR_NEW_YEAR_DATES_CONFIRMED_YEARS = (2012, 2026)


class PhilippinesIslamicHolidays(_CustomIslamicHolidays):
    EID_AL_ADHA_DATES_CONFIRMED_YEARS = (2010, 2026)
    EID_AL_ADHA_DATES = {
        2011: (NOV, 7),
        2014: (OCT, 6),
        2015: (SEP, 25),
        2016: (SEP, 12),
        2019: (AUG, 12),
        2024: (JUN, 17),
    }

    EID_AL_FITR_DATES_CONFIRMED_YEARS = (2002, 2026)
    EID_AL_FITR_DATES = {
        2002: (DEC, 6),
        2003: (NOV, 26),
        2005: (NOV, 4),
        2006: (OCT, 24),
        2007: (OCT, 12),
        2009: (SEP, 21),
        2012: (AUG, 20),
        2013: (AUG, 9),
        2014: (JUL, 29),
        2017: (JUN, 26),
        2019: (JUN, 5),
        2020: (MAY, 25),
        2022: (MAY, 3),
        2025: (APR, 1),
    }


class PhilippinesStaticHolidays:
    # Additional special (non-working) day.
    additional_special = tr("Additional special (non-working) day")

    # Elections special (non-working) day.
    election_special = tr("Elections special (non-working) day")

    # All Souls' Day.
    all_souls_day = tr("All Souls' Day")

    # Christmas Eve.
    christmas_eve = tr("Christmas Eve")

    special_public_holidays = {
        2008: (
            (DEC, 26, additional_special),
            (DEC, 29, additional_special),
        ),
        2009: (
            (JAN, 2, additional_special),
            (AUG, 5, additional_special),
            (SEP, 7, additional_special),
            (NOV, 2, additional_special),
            (DEC, 24, additional_special),
        ),
        2010: (
            (MAY, 10, election_special),
            (JUN, 30, additional_special),
            (OCT, 25, election_special),
            (DEC, 24, additional_special),
        ),
        2011: (
            (JUN, 20, additional_special),
            (OCT, 31, additional_special),
        ),
        2012: (
            (NOV, 2, additional_special),
            (DEC, 24, additional_special),
        ),
        2013: (
            (MAY, 13, election_special),
            (OCT, 28, election_special),
            (NOV, 2, additional_special),
            (DEC, 24, additional_special),
        ),
        2014: (
            (DEC, 24, additional_special),
            (DEC, 26, additional_special),
        ),
        2015: (
            (JAN, 2, additional_special),
            (DEC, 24, additional_special),
        ),
        2016: (
            (JAN, 2, additional_special),
            (MAY, 9, election_special),
            (OCT, 31, additional_special),
            (DEC, 24, additional_special),
            (DEC, 26, additional_special),
        ),
        2017: (
            (JAN, 2, additional_special),
            (OCT, 31, additional_special),
        ),
        2018: (
            (MAY, 14, election_special),
            (NOV, 2, additional_special),
            (DEC, 24, additional_special),
        ),
        2019: (
            (MAY, 13, election_special),
            (NOV, 2, additional_special),
            (DEC, 24, additional_special),
        ),
        2020: (
            (NOV, 2, additional_special),
            (DEC, 24, additional_special),
        ),
        2022: (
            (MAY, 9, election_special),
            (OCT, 31, additional_special),
            (DEC, 26, additional_special),
        ),
        2023: (
            (JAN, 2, additional_special),
            (OCT, 30, election_special),
            (NOV, 2, additional_special),
            (DEC, 26, additional_special),
        ),
        2024: (
            (FEB, 9, additional_special),
            (NOV, 2, additional_special),
            (DEC, 24, additional_special),
        ),
        2025: (
            (MAY, 12, election_special),
            (JUL, 27, additional_special),
            # All Saints' Eve.
            (OCT, 31, tr("All Saints' Day Eve")),
            (DEC, 24, christmas_eve),
        ),
        2026: (
            (NOV, 2, all_souls_day),
            (DEC, 24, christmas_eve),
        ),
        2027: (
            (NOV, 2, all_souls_day),
            (DEC, 24, christmas_eve),
        ),
    }
