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
            * [2014](https://web.archive.org/web/20261219173952/https://alwatan.om/details/39193)
            * [2015](https://web.archive.org/web/20261219174124/https://alroya.om/post/149337/%D8%A5%D8%AC%D8%A7%D8%B2%D8%A9-%D8%A7%D9%84%D8%B9%D9%8A%D8%AF-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A-%D8%A7%D9%84%D9%8045-%D8%A7%D9%84%D9%85%D8%AC%D9%8A%D8%AF-%D9%8A%D9%88%D9%85%D9%8A-2%D9%883-%D8%AF%D9%8A%D8%B3%D9%85%D8%A8%D8%B1-%D8%A7%D9%84%D9%85%D9%82%D8%A8%D9%84)
            * [2016](https://web.archive.org/web/20261219174048/https://alwatan.om/details/152691)
            * [2017](https://web.archive.org/web/20261218144113/https://www.omanobserver.om/ampArticle/68565)
            * [2018](https://web.archive.org/web/20261218144049/https://www.omanobserver.om/ampArticle/43818)
            * [2019](https://web.archive.org/web/20261219174201/https://www.omanobserver.om/ampArticle/20962)
            * [2020](https://web.archive.org/web/20211123045753/https://timesofoman.com/article/95138-oman-national-day-holidays-announced-1)
            * [2021](https://web.archive.org/web/20251110081526/https://timesofoman.com/article/109053-official-holiday-for-51st-national-day-announced)
            * [2022](https://web.archive.org/web/20221116155610/https://www.omanobserver.om/ampArticle/1128563)
            * [2023](https://web.archive.org/web/20231119124812/https://timesofoman.com/article/138473-53rd-national-day-holidays-announced-in-oman)
            * [2024](https://web.archive.org/web/20241112225931/https://timesofoman.com/article/151930-holiday-declared-in-oman-for-national-day)
            * [2025](https://web.archive.org/web/20251215170354/https://timesofoman.com/article/164821-national-day-holidays-announced-in-oman-2)
        * 2014:
            * [Prophet's Birthday](https://web.archive.org/web/20261219173857/https://alwatan.om/details/723)
            * [Isra' and Mi'raj](https://web.archive.org/web/20261219155508/https://alwatan.om/details/17600)
            * [Renaissance Day, Eid al-Fitr](https://web.archive.org/web/20261219155548/https://alwatan.om/details/25339)
            * [Islamic New Year](https://web.archive.org/web/20261219173924/https://alwatan.om/details/35952)
        * 2015:
            * [Prophet's Birthday](https://web.archive.org/web/20261219174020/https://alwatan.om/details/43197)
            * [Isra' and Mi'raj](https://web.archive.org/web/20261219174233/https://www.omaninfo.om/images/library/file/watan-15-05-11.pdf)
            * [Ramadan](https://web.archive.org/web/20261219174427/https://www.omaninfo.om/images/library/file/watan-15-06-18.pdf)
            * [Eid al-Fitr](https://web.archive.org/web/20261219174251/https://www.omaninfo.om/images/library/file/watan-15-07-21.pdf)
            * [Eid al-Adha](https://web.archive.org/web/20261219155651/https://alroya.om/post/143938/%D8%A5%D8%AC%D8%A7%D8%B2%D8%A9-%D8%B9%D9%8A%D8%AF-%D8%A7%D9%84%D8%A3%D8%B6%D8%AD%D9%89-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B1%D9%83-%D9%84%D9%84%D9%82%D8%B7%D8%A7%D8%B9%D9%8A%D9%86-%D8%A7%D9%84%D8%B9%D8%A7%D9%85-%D9%88-%D8%A7%D9%84%D8%AE%D8%A7%D8%B5)
            * [Islamic New Year](https://web.archive.org/web/20261219155726/https://alroya.om/post/145583/%D8%AA%D8%AD%D8%AF%D9%8A%D8%AF-%D8%A5%D8%AC%D8%A7%D8%B2%D8%A9-%D8%B1%D8%A3%D8%B3-%D8%A7%D9%84%D8%B3%D9%86%D8%A9-%D8%A7%D9%84%D9%87%D8%AC%D8%B1%D9%8A%D8%A9-%D9%84%D9%84%D9%82%D8%B7%D8%A7%D8%B9%D9%8A%D9%86-%D8%A7%D9%84%D8%B9%D8%A7%D9%85-%D9%88%D8%A7%D9%84%D8%AE%D8%A7%D8%B5)
            * [Islamic New Year](https://web.archive.org/web/20261219174306/https://www.omaninfo.om/images/library/file/watan-15-10-15.pdf)
            * [Prophet's Birthday](https://web.archive.org/web/20261219155758/https://alroya.om/post/151604/%D8%A5%D8%B9%D9%84%D8%A7%D9%86-%D8%A5%D8%AC%D8%A7%D8%B2%D8%A9-%D8%A7%D9%84%D9%85%D9%88%D9%84%D8%AF-%D8%A7%D9%84%D9%86%D8%A8%D9%88%D9%8A-%D8%A7%D9%84%D8%B4%D8%B1%D9%8A%D9%81-%D9%84%D9%84%D9%82%D8%B7%D8%A7%D8%B9%D9%8A%D9%86-%D8%A7%D9%84%D8%B9%D8%A7%D9%85-%D9%88%D8%A7%D9%84%D8%AE%D8%A7%D8%B5)
        * 2016:
            * [Isra' and Mi'raj](https://web.archive.org/web/20261219155921/https://alroya.om/post/161435/%D8%A5%D8%AC%D8%A7%D8%B2%D8%A9-%D8%A7%D9%84%D8%A5%D8%B3%D8%B1%D8%A7%D8%A1-%D9%88%D8%A7%D9%84%D9%85%D8%B9%D8%B1%D8%A7%D8%AC-5-%D9%85%D8%A7%D9%8A%D9%88-%D8%A7%D9%84%D9%85%D9%82%D8%A8%D9%84)
            * [Eid al-Fitr](https://web.archive.org/web/20261219174321/https://www.omaninfo.om/images/library/file/watan-16-06-28.pdf)
            * [Renaissance Day](https://web.archive.org/web/20261219155956/https://alroya.om/post/166846/%D8%A5%D8%AC%D8%A7%D8%B2%D8%A9-%D9%8A%D9%88%D9%85-%D8%A7%D9%84%D9%86%D9%87%D8%B6%D8%A9-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B1%D9%83%D8%A9-%D9%84%D9%84%D9%82%D8%B7%D8%A7%D8%B9%D9%8A%D9%86-%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D9%8A-%D9%88%D8%A7%D9%84%D8%AE%D8%A7%D8%B5)
            * [Islamic New Year](https://web.archive.org/web/20261219174343/https://www.omaninfo.om/images/library/file/watan-16-09-26.pdf)
            * [Islamic New Year](https://web.archive.org/web/20261219175923/https://www.omaninfo.om/images/library/file/watan-16-10-03.pdf)
            * [Prophet's Birthday](https://web.archive.org/web/20261219160140/https://www.omanobserver.om/article/92808/LATEST%20NEWS/oman-declares-holiday-for-prophet-muhammads-birthday)
        * 2017:
            * [Isra' and Mi'raj](https://web.archive.org/web/20261219160944/https://www.omanobserver.om/ampArticle/83835)
            * [Islamic New Year](https://web.archive.org/web/20261219160240/https://shabiba.com/a/72968)
            * [Islamic New Year](https://web.archive.org/web/20261219174412/https://www.omaninfo.om/images/library/file/watan-17-09-22.pdf)
            * [Prophet's Birthday](https://web.archive.org/web/20261218144030/https://www.omanobserver.om/ampArticle/68491)
        * 2018:
            * [Isra' and Mi'raj](https://web.archive.org/web/20261219160311/https://shabiba.com/article/id/94022)
            * [Ramadan](https://web.archive.org/web/20261219174449/https://www.omaninfo.om/images/library/file/watan-18-05-17.pdf)
            * [Prophet's Birthday](https://web.archive.org/web/20261218144049/https://www.omanobserver.om/ampArticle/43818)
        * 2019:
            * [Eid al-Fitr](https://web.archive.org/web/20261218143333/https://www.omanobserver.om/ampArticle/31210)
            * [Prophet's Birthday](https://web.archive.org/web/20261216152506/https://www.omanobserver.om/article/21733/Front%20Stories/holiday-for-holy-prophets-birthday-announced)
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
            dates_obs = {
                2014: (JUL, 24),
                2016: (JUL, 24),
            }
            self._add_holiday(
                # Renaissance Day.
                tr("يوم النهضة"),
                dates_obs.get(self._year, (JUL, 23)),
            )

        if self._year >= 2014:
            # National Day.
            name = tr("يوم وطني")
            dates_obs = {
                2014: (NOV, 26),
                2015: (DEC, 2),
                2016: (NOV, 23),
                2017: (DEC, 3),
                2018: (NOV, 21),
                2019: (NOV, 27),
                2020: (NOV, 25),
                2021: (NOV, 28),
                2022: (NOV, 30),
                2023: (NOV, 22),
                2025: (NOV, 26),
                2026: (NOV, 25),
            }
            dt = self._add_holiday(name, dates_obs.get(self._year, (NOV, 20)))
            self._add_holiday(name, _timedelta(dt, +1))

        # Islamic New Year.
        self._add_islamic_new_year_day(tr("رأس السنة الهجرية"))

        # Prophet's Birthday.
        self._add_mawlid_day(tr("مولد النبي"))

        # Isra' and Mi'raj.
        self._add_isra_and_miraj_day(tr("الإسراء والمعراج"))

        # Eid al-Fitr.
        name = tr("عيد الفطر")
        self._add_eid_al_fitr_multiday(name, start_29_ramadan=True, fixed_end=True)
        if self._year >= 2020:
            self._add_eid_friday_compensation(name, self._islamic_calendar.eid_al_fitr_dates)

        # Eid al-Adha.
        name = tr("عيد الأضحى")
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
    HIJRI_NEW_YEAR_DATES_CONFIRMED_YEARS = (2014, 2026)
    HIJRI_NEW_YEAR_DATES = {
        2015: (OCT, 15),
        2016: (OCT, 3),
        2017: (SEP, 24),
        2019: (SEP, 1),
        2020: (AUG, 23),
        2021: (AUG, 10),
        2022: (JUL, 31),
        2023: (JUL, 20),
        2025: (JUN, 29),
        2026: (JUN, 18),
    }

    # https://web.archive.org/web/20240810230306/https://www.timeanddate.com/holidays/oman/prophet-birthday
    MAWLID_DATES_CONFIRMED_YEARS = (2014, 2026)
    MAWLID_DATES = {
        2014: (JAN, 14),
        2015: ((JAN, 3), (DEC, 24)),
        2016: (DEC, 12),
        2017: (DEC, 5),
        2019: (NOV, 10),
        2021: (OCT, 19),
        2022: (OCT, 9),
        2023: (SEP, 28),
        2025: (SEP, 7),
        2026: (AUG, 27),
    }

    # https://web.archive.org/web/20241231191036/https://www.timeanddate.com/holidays/oman/isra-miraj
    ISRA_AND_MIRAJ_DATES_CONFIRMED_YEARS = (2014, 2026)
    ISRA_AND_MIRAJ_DATES = {
        2014: (MAY, 27),
        2015: (MAY, 17),
        2016: (MAY, 5),
        2017: (APR, 25),
        2018: (APR, 15),
        2022: (MAR, 1),
        2023: (FEB, 19),
        2025: (JAN, 30),
        2026: (JAN, 18),
    }

    # https://web.archive.org/web/20240913230603/https://www.timeanddate.com/holidays/oman/eid-al-adha
    EID_AL_ADHA_DATES_CONFIRMED_YEARS = (2014, 2026)
    EID_AL_ADHA_DATES = {
        2015: (SEP, 24),
        2016: (SEP, 12),
        2024: (JUN, 17),
    }

    # https://web.archive.org/web/20241231191036/https://www.timeanddate.com/holidays/oman/eid-al-fitr
    EID_AL_FITR_DATES_CONFIRMED_YEARS = (2014, 2026)
    EID_AL_FITR_DATES = {
        2014: (JUL, 29),
        2015: (JUL, 18),
        2017: (JUN, 26),
        2019: (JUN, 5),
        2023: (APR, 22),
        2025: (MAR, 31),
    }

    # https://web.archive.org/web/20240814104839/https://www.timeanddate.com/holidays/oman/ramadan-begins
    RAMADAN_BEGINNING_DATES_CONFIRMED_YEARS = (2023, 2026)
    RAMADAN_BEGINNING_DATES = {
        2014: (JUN, 29),
        2015: (JUN, 18),
        2016: (JUN, 7),
        2018: (MAY, 17),
        2019: (MAY, 7),
        2021: (APR, 14),
        2022: (APR, 3),
        2024: (MAR, 12),
        2026: (FEB, 19),
    }


class OmanStaticHolidays:
    """Oman special holidays.

    References:
        * 2014:
            * [Eid al-Adha](https://web.archive.org/web/20261219173830/https://alwatan.om/details/32861)
        * 2015:
            * [Official Mourning](https://web.archive.org/web/20261219155617/https://alwatan.om/details/46983)
        * 2016:
            * [Eid al-Adha](https://web.archive.org/web/20261219160029/https://www.argaam.com/ar/article/articledetail/id/1169582)
        * 2017:
            * [Eid al-Fitr](https://web.archive.org/web/20261219161038/https://www.omanobserver.om/ampArticle/79248)
            * [Eid al-Fitr](https://web.archive.org/web/20261219180226/https://www.omaninfo.om/images/library/file/watan-17-07-02.pdf)
            * [Eid al-Adha](https://web.archive.org/web/20261219161107/https://www.omanobserver.om/ampArticle/74482)
        * 2018:
            * [Eid al-Fitr](https://web.archive.org/web/20250115170503/https://gulfbusiness.com/oman-announces-eid-al-fitr-holidays-public-private-sector/)
            * [Eid al-Adha](https://web.archive.org/web/20261219161137/https://www.omanobserver.om/ampArticle/50451)
        * 2019:
            * [Isra' and Mi'raj](https://web.archive.org/web/20200716064856/https://www.atheer.om/archives/494727/%D8%B9%D8%A7%D8%AC%D9%84-%D8%AA%D8%AD%D8%AF%D9%8A%D8%AF-%D8%A5%D8%AC%D8%A7%D8%B2%D8%A9-%D8%A7%D9%84%D8%A5%D8%B3%D8%B1%D8%A7%D8%A1-%D9%88%D8%A7%D9%84%D9%85%D8%B9%D8%B1%D8%A7%D8%AC-2/)
            * [Eid al-Adha](https://web.archive.org/web/20200728160125/https://www.atheer.om/archives/504119/%D8%AA%D8%AD%D8%AF%D9%8A%D8%AF-%D8%A5%D8%AC%D8%A7%D8%B2%D8%A9-%D8%B9%D9%8A%D8%AF-%D8%A7%D9%84%D8%A3%D8%B6%D8%AD%D9%89-%D8%A7%D9%84%D9%85%D8%A8%D8%A7%D8%B1%D9%83-2/)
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

    # Eid al-Fitr.
    eid_al_fitr = tr("عيد الفطر")

    # Eid al-Adha.
    eid_al_adha = tr("عيد الأضحى")

    # Isra' and Mi'raj.
    isra_and_miraj = tr("الإسراء والمعراج")

    # Official Mourning.
    official_mourning = tr("حداد رسمي")

    special_public_holidays = {
        2014: (
            (OCT, 7, eid_al_adha),
            (OCT, 8, eid_al_adha),
            (OCT, 9, eid_al_adha),
        ),
        2015: (
            (JAN, 23, official_mourning),
            (JAN, 24, official_mourning),
            (JAN, 25, official_mourning),
        ),
        2016: (SEP, 15, eid_al_adha),
        2017: (
            (JUN, 29, eid_al_fitr),
            (SEP, 4, eid_al_adha),
        ),
        2018: (
            (JUN, 18, eid_al_fitr),
            (AUG, 19, eid_al_adha),
        ),
        2019: (
            (APR, 4, isra_and_miraj),
            (AUG, 14, eid_al_adha),
            (AUG, 15, eid_al_adha),
        ),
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
