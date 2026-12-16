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

from datetime import date

from holidays.calendars import _CustomIslamicHolidays
from holidays.calendars.gregorian import (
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
    THU,
    FRI,
    SAT,
    _timedelta,
)
from holidays.groups import IslamicHolidays, StaticHolidays
from holidays.helpers import tr
from holidays.holiday_base import HolidayBase


class Oman(HolidayBase, IslamicHolidays, StaticHolidays):
    """Oman holidays.

    References:
        * <https://en.wikipedia.org/wiki/Public_holidays_in_Oman>
        * [Independence](https://web.archive.org/web/20250211055127/https://omaninfo.om/pages/175/show/572)
        * [Weekend](https://web.archive.org/web/20250213121638/https://abnnews.com/the-sultanate-of-oman-changes-weekend-days-from-01-may-2013/)
        * [Decree 56/2020](https://web.archive.org/web/20240522150742/https://decree.om/2020/rd20200056/)
        * [Decree 88/2022](https://web.archive.org/web/20221207194900/https://decree.om/2022/rd20220088/)
        * [Decree 15/2025 (National day is moved)](https://web.archive.org/web/20250121132446/https://decree.om/2025/rd20250015/)
        * National Day:
            * [2020](https://web.archive.org/web/20211123045753/https://timesofoman.com/article/95138-oman-national-day-holidays-announced-1)
            * [2021](https://web.archive.org/web/20251110081526/https://timesofoman.com/article/109053-official-holiday-for-51st-national-day-announced)
            * [2022](https://web.archive.org/web/20221116155610/https://www.omanobserver.om/ampArticle/1128563)
            * [2023](https://web.archive.org/web/20231119124812/https://timesofoman.com/article/138473-53rd-national-day-holidays-announced-in-oman)
            * [2024](https://web.archive.org/web/20241112225931/https://timesofoman.com/article/151930-holiday-declared-in-oman-for-national-day)
            * [2025](https://web.archive.org/web/20251215170354/https://timesofoman.com/article/164821-national-day-holidays-announced-in-oman-2)
        * 2020:
            * [Islamic New Year](https://web.archive.org/web/20261213115715/https://timesofoman.com/article/90788-muharram-holiday-announced-in-oman)
        * 2021:
            * [Eid al-Fitr](https://web.archive.org/web/20210520163344/https://www.omanobserver.om/article/1100376/oman/community/eid-al-fitr-holidays-announced-in-oman)
        * 2022:
            * [Islamic New Year](https://web.archive.org/web/20261213115717/https://www.omanobserver.om/article/1122522/oman/community/holy-prophet-hijra-holiday-on-july-31)
        * 2023:
            * [Accession Day](https://web.archive.org/web/20261213115717/https://www.omanobserver.om/article/1130767/oman/his-majesty/hm-the-sultans-accession-day-holiday-declared-in-oman)
        * 2025:
            * [Accession Day](https://web.archive.org/web/20250720023522/https://www.omanobserver.om/article/1164410/oman/his-majesty/holiday-for-hms-accession-day-announced-in-oman)
            * [Isra' and Mi'raj](https://web.archive.org/web/20250120105626/https://gulfnews.com/world/gulf/oman/isra-wal-miraj-oman-announces-holiday-for-public-private-sectors-1.500019263)
            * [Eid al-Adha](https://web.archive.org/web/20260211144313/https://www.omanobserver.om/article/1171265/oman/community/oman-announces-eid-al-adha-holidays)
            * [Islamic New Year](https://web.archive.org/web/20260312103204/https://www.omanobserver.om/article/1172199/oman/community/holiday-announced-for-hijri-new-year)
            * [Prophet's Birthday](https://web.archive.org/web/20260112172726/https://www.omanobserver.om/article/1175844/oman/community/holiday-declared-on-occasion-of-prophets-birthday)
        * 2026:
            * [Holidays](https://web.archive.org/web/20260103125455/https://www.omanobserver.om/article/1181777/oman/labour/except-for-eids-oman-announces-public-holidays-for-2026)
            * [Eid al-Fitr](https://web.archive.org/web/20260312222356/https://timesofoman.com/article/169350-eid-al-fitr-holidays-announced-in-oman-1)
            * [Eid al-Adha](https://web.archive.org/web/20260615230939/https://www.omanobserver.om/article/1189816/oman/community/eid-al-adha-holidays-announced-in-oman)
    """

    country = "OM"
    default_language = "ar"
    # %s (estimated).
    estimated_label = tr("%s (تقديري)")
    start_year = 1970
    supported_languages = ("ar", "en_US", "hi", "kn", "ml", "ur_PK")
    weekend = {FRI, SAT}

    def __init__(self, *args, islamic_show_estimated: bool = True, **kwargs):
        """
        Args:
            islamic_show_estimated:
                Whether to add "estimated" label to Islamic holidays name
                if holiday date is estimated.
        """
        IslamicHolidays.__init__(
            self, cls=OmanIslamicHolidays, show_estimated=islamic_show_estimated
        )
        StaticHolidays.__init__(self, OmanStaticHolidays)
        super().__init__(*args, **kwargs)

    def _add_eid_friday_compensation(self, name, eid_dates):
        # Friday is compensated if it falls on the first day of either Eid.
        self._add_islamic_calendar_holiday_set(
            name,
            (
                (dt, is_estimated)
                for dt, is_estimated in eid_dates(self._year)
                if self._is_friday(dt)
            ),
            days_delta=+3,
        )

    def _get_weekend(self, dt: date) -> set[int]:
        # Oman switches from THU-FRI to FRI-SAT on May 1, 2013.
        return {FRI, SAT} if dt >= date(2013, MAY, 1) else {THU, FRI}

    def _populate_public_holidays(self):
        if self._year >= 2023:
            dates_obs = {
                2023: (JAN, 12),
                2025: (JAN, 12),
                2026: (JAN, 15),
            }
            self._add_holiday(
                # Sultan's Accession Day.
                tr("اليوم الوطني لتولي السلطان"),
                dates_obs.get(self._year, (JAN, 11)),
            )

        if self._year <= 2019:
            self._add_holiday_jul_23(OmanStaticHolidays.renaissance_day)

        if self._year >= 2020:
            name = OmanStaticHolidays.national_day
            dates_obs = {
                2020: (NOV, 25),
                2021: (NOV, 28),
                2022: (NOV, 30),
                2023: (NOV, 22),
                2025: (NOV, 26),
                2026: (NOV, 25),
            }
            dt = self._add_holiday(name, dates_obs.get(self._year, (NOV, 20)))
            self._add_holiday(name, _timedelta(dt, +1))

        self._add_islamic_new_year_day(OmanStaticHolidays.islamic_new_year)

        self._add_mawlid_day(OmanStaticHolidays.mawlid)

        self._add_isra_and_miraj_day(OmanStaticHolidays.isra_and_miraj)

        name = OmanStaticHolidays.eid_al_fitr
        self._add_eid_al_fitr_multiday(name, start_29_ramadan=True, fixed_end=True)
        if self._year >= 2020:
            self._add_eid_friday_compensation(name, self._islamic_calendar.eid_al_fitr_dates)

        name = OmanStaticHolidays.eid_al_adha
        self._add_arafah_day(name)
        self._add_eid_al_adha_day(name)
        self._add_eid_al_adha_day_two(name)
        self._add_eid_al_adha_day_three(name)
        if self._year >= 2020:
            self._add_eid_friday_compensation(name, self._islamic_calendar.eid_al_adha_dates)


class OM(Oman):
    pass


class OMN(Oman):
    pass


class OmanIslamicHolidays(_CustomIslamicHolidays):
    # https://web.archive.org/web/20240911084650/https://www.timeanddate.com/holidays/oman/muharram-new-year
    HIJRI_NEW_YEAR_DATES_CONFIRMED_YEARS = (2018, 2026)
    HIJRI_NEW_YEAR_DATES = {
        2019: (SEP, 1),
        2020: (AUG, 23),
        2021: (AUG, 10),
        2022: (JUL, 31),
        2023: (JUL, 20),
        2025: (JUN, 29),
        2026: (JUN, 18),
    }

    # https://web.archive.org/web/20240810230306/https://www.timeanddate.com/holidays/oman/prophet-birthday
    MAWLID_DATES_CONFIRMED_YEARS = (2018, 2026)
    MAWLID_DATES = {
        2021: (OCT, 19),
        2022: (OCT, 9),
        2023: (SEP, 28),
        2025: (SEP, 7),
        2026: (AUG, 27),
    }

    # https://web.archive.org/web/20241231191036/https://www.timeanddate.com/holidays/oman/isra-miraj
    ISRA_AND_MIRAJ_DATES_CONFIRMED_YEARS = (2018, 2026)
    ISRA_AND_MIRAJ_DATES = {
        2022: (MAR, 1),
        2023: (FEB, 19),
        2025: (JAN, 30),
        2026: (JAN, 18),
    }

    # https://web.archive.org/web/20240913230603/https://www.timeanddate.com/holidays/oman/eid-al-adha
    EID_AL_ADHA_DATES_CONFIRMED_YEARS = (2019, 2026)
    EID_AL_ADHA_DATES = {
        2024: (JUN, 17),
    }

    # https://web.archive.org/web/20241231191036/https://www.timeanddate.com/holidays/oman/eid-al-fitr
    EID_AL_FITR_DATES_CONFIRMED_YEARS = (2019, 2026)
    EID_AL_FITR_DATES = {
        2023: (APR, 22),
        2025: (MAR, 31),
    }

    # https://web.archive.org/web/20240814104839/https://www.timeanddate.com/holidays/oman/ramadan-begins
    RAMADAN_BEGINNING_DATES_CONFIRMED_YEARS = (2023, 2026)
    RAMADAN_BEGINNING_DATES = {
        2021: (APR, 14),
        2022: (APR, 3),
        2024: (MAR, 12),
        2026: (FEB, 19),
    }


class OmanStaticHolidays:
    """Oman special holidays.

    References:
        * 2020:
            * [Official Mourning](https://web.archive.org/web/20261213122352/https://timesofoman.com/article/84029-government-issues-statement-on-official-mourning-in-oman-1)
            * [Eid al-Adha](https://web.archive.org/web/20261213104707/https://timesofoman.com/article/92636-hm-greets-people-on-eid-al-adha-extends-holidays-in-oman)
            * [Official Mourning](https://web.archive.org/web/20261213122354/https://www.omanobserver.om/article/9679/1/as-per-royal-orders-of-hm-sultanate-declares-three-day-mourning)
        * 2021:
            * [Eid al-Adha](https://web.archive.org/web/20261213115717/https://www.omanobserver.om/article/1103690/oman/community/eid-al-adha-1442-ah-holiday-for-public-private-sectors-announced)
        * 2022:
            * [Eid al-Fitr](https://web.archive.org/web/20261213104728/https://timesofoman.com/article/115960-eid-holidays-announced-in-oman-3)
            * [Eid al-Adha](https://web.archive.org/web/20261213115732/https://www.omanobserver.om/article/1121576/oman/community/eid-al-adha-holiday-announced-in-oman)
        * 2024:
            * [Eid al-Adha](https://web.archive.org/web/20261213104749/https://timesofoman.com/article/146466-eid-al-adha-holidays-announced-in-oman-3)
        * 2023:
            * [Official Mourning](https://web.archive.org/web/20261213122352/https://timesofoman.com/article/139808-government-private-offices-to-remain-closed-during-mourning-period-for-kuwati-emir)
        * 2025:
            * [Eid al-Fitr](https://web.archive.org/web/20261213104811/https://timesofoman.com/article/156216-eid-holidays-announced-in-oman-5)
    """

    # Renaissance Day.
    renaissance_day = tr("يوم النهضة")

    # National Day.
    national_day = tr("يوم وطني")

    # Islamic New Year.
    islamic_new_year = tr("رأس السنة الهجرية")

    # Prophet's Birthday.
    mawlid = tr("مولد النبي")

    # Isra' and Mi'raj.
    isra_and_miraj = tr("الإسراء والمعراج")

    # Eid al-Fitr.
    eid_al_fitr = tr("عيد الفطر")

    # Eid al-Adha.
    eid_al_adha = tr("عيد الأضحى")

    # Official Mourning.
    official_mourning = tr("حداد رسمي")

    special_public_holidays = {
        2020: (
            (JAN, 12, official_mourning),
            (JAN, 13, official_mourning),
            (JAN, 14, official_mourning),
            (AUG, 4, eid_al_adha),
            (AUG, 5, eid_al_adha),
            (AUG, 6, eid_al_adha),
            (SEP, 30, official_mourning),
            (OCT, 1, official_mourning),
            (OCT, 2, official_mourning),
        ),
        2021: (JUL, 18, eid_al_adha),
        2022: (
            (MAY, 5, eid_al_fitr),
            (JUL, 12, eid_al_adha),
        ),
        2023: (
            (DEC, 16, official_mourning),
            (DEC, 17, official_mourning),
            (DEC, 18, official_mourning),
        ),
        2024: (JUN, 20, eid_al_adha),
        2025: (APR, 3, eid_al_fitr),
    }
