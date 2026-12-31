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

from holidays.calendars import _CustomHinduHolidays, _CustomIslamicHolidays
from holidays.calendars.gregorian import JAN, MAR, APR, MAY, AUG, SEP, OCT, FRI, SAT
from holidays.groups import (
    ChristianHolidays,
    HinduCalendarHolidays,
    InternationalHolidays,
    IslamicHolidays,
    StaticHolidays,
)
from holidays.helpers import tr
from holidays.holiday_base import HolidayBase


class Bangladesh(
    HolidayBase,
    ChristianHolidays,
    HinduCalendarHolidays,
    InternationalHolidays,
    IslamicHolidays,
    StaticHolidays,
):
    """Bangladesh holidays.

    References:
        * <https://web.archive.org/web/20241109215908/https://mopa.gov.bd/sites/default/files/files/mopa.gov.bd/public_holiday/61c35b73_e335_462a_9bcf_4695b23b6d82/reg4-2019-212.PDF>
        * <https://en.wikipedia.org/wiki/Public_holidays_in_Bangladesh>
        * <https://web.archive.org/web/20260427032339/https://cgbdsydney.gov.bd/about-us/holidays/>
        * <https://web.archive.org/web/20251118113843/https://publicholidays.com.bd/>
        * <https://web.archive.org/web/20260613125246/https://www.bb.org.bd/en/index.php/mediaroom/holiday>
        * [2007 Buddha Purnima amendment](https://web.archive.org/web/20190619221508/https://www.bb.org.bd/mediaroom/circulars/dos/apr2907dosl06.pdf)
        * [2008 Buddha Purnima amendment](https://web.archive.org/web/20190619201829/https://www.bb.org.bd/mediaroom/circulars/dos/may142008dosl04.pdf)
        * [2010 Janmashtami amendment](https://web.archive.org/web/20190619224811/https://www.bb.org.bd/mediaroom/circulars/dos/aug262010dosl09.pdf)
        * [2012 Buddha Purnima amendment](https://web.archive.org/web/20190619185833/https://www.bb.org.bd/mediaroom/circulars/dos/apr292012dosl05.pdf)
        * [2015 Durga Puja amendment](https://web.archive.org/web/20190619205523/https://www.bb.org.bd/mediaroom/circulars/dos/oct142015dosl16.pdf)
        * [2024 Aug 15 cancellation](https://web.archive.org/web/20260509172057/https://mopa.gov.bd/pages/public-holiday/১৫-আগস্ট-এর-সাধারণ-ছুটি-বাতিল-d058d4-694139b3a31054345f0e63ec)
        * [2025](https://web.archive.org/web/20260509170842/https://mopa.gov.bd/pages/public-holiday/২০২৫-খ্রিষ্টাব্দের-ছুটির-তালিকার-প্রজ্ঞাপন-db46da-694139b2a31054345f0e63a5)
        * [2025 Prophet's Birthday](https://web.archive.org/web/20260509171151/https://mopa.gov.bd/pages/public-holiday/পবিত্র-ঈদ-ই-মিলাদুন্নবী-সা-উপলক্ষ্যে-সাধারণ-ছুটির-নির্ধারিত-2540c3-694139b2a31054345f0e6348)
        * [2026](https://web.archive.org/web/20260509164251/https://mopa.gov.bd/pages/public-holiday/২০২৬-খ্রিষ্টাব্দের-ছুটির-তালিকার-প্রজ্ঞাপন-2c48e0-694139b2a31054345f0e6346)
        * [2026 National Revolution and Solidarity Day](https://web.archive.org/web/20261129141430/https://www.dhakatimes24.com/2026/10/07/414551)
        * [2026 National Revolution and Solidarity Day (MoPA notice, via Bangladesh Bank)](https://web.archive.org/web/20261129153800/https://www.bb.org.bd/mediaroom/circulars/fid/oct262026fcrpdl18.pdf)
        * [2027](https://web.archive.org/web/20261129141506/https://mopa.gov.bd/pages/public-holiday/২০২৭-খ্রিষ্টাব্দের-ছুটির-তালিকার-প্রজ্ঞাপন-tv7o3x-6aec334aa2673d4aaf272e04)
    """

    country = "BD"
    default_language = "bn"
    # %s (estimated).
    estimated_label = tr("%s (আনুমানিক)")

    supported_languages = ("ar", "bn", "en_BD", "en_US", "hi", "kn", "ur_PK")
    weekend = {FRI, SAT}

    def __init__(self, *args, islamic_show_estimated: bool = True, **kwargs):
        """
        Args:
            islamic_show_estimated:
                Whether to add "estimated" label to Islamic holidays name
                if holiday date is estimated.

        In Bangladesh, the dates of the Islamic calendar usually fall a day later than
        the corresponding dates in the Umm al-Qura calendar.
        """
        ChristianHolidays.__init__(self)
        HinduCalendarHolidays.__init__(self, cls=BangladeshHinduHolidays)
        InternationalHolidays.__init__(self)
        IslamicHolidays.__init__(
            self,
            cls=BangladeshIslamicHolidays,
            show_estimated=islamic_show_estimated,
            calendar_delta_days=+1,
        )
        StaticHolidays.__init__(self, cls=BangladeshStaticHolidays)
        super().__init__(*args, **kwargs)

    def _populate_public_holidays(self):
        # Martyrs' Day and International Mother Language Day.
        self._add_holiday_feb_21(tr("শহীদ দিবস ও আন্তর্জাতিক মাতৃভাষা দিবস"))

        if self._year <= 2024:
            # Sheikh Mujibur Rahman's Birthday.
            self._add_holiday_mar_17(tr("জাতির পিতা বঙ্গবন্ধু শেখ মুজিবুর রহমান এর জন্মদিবস"))

        # Independence Day.
        self._add_holiday_mar_26(tr("স্বাধীনতা দিবস"))

        # Bengali New Year's Day.
        self._add_holiday_apr_14(tr("পহেলা বৈশাখ"))

        # May Day.
        self._add_labor_day(tr("মে দিবস"))

        if self._year >= 2025:
            # July Mass Uprising Day.
            self._add_holiday_aug_5(tr("জুলাই গণ-অভ্যুত্থান দিবস"))

        if self._year <= 2024:
            # National Mourning Day.
            self._add_holiday_aug_15(tr("জাতীয় শোক দিবস"))

        if self._year >= 2026:
            # National Revolution and Solidarity Day.
            self._add_holiday_nov_7(tr("জাতীয় বিপ্লব ও সংহতি দিবস"))

        # Victory Day.
        self._add_holiday_dec_16(tr("বিজয় দিবস"))

        # Christmas Day.
        self._add_christmas_day(tr("বড়দিন"))

        # Ashura.
        self._add_ashura_day(tr("আশুরা"))

        # Prophet's Birthday.
        self._add_mawlid_day(tr("ঈদে মিলাদুন্নবী"))

        # Mid-Sha'ban.
        self._add_mid_shaban_day(tr("শবে বরাত"))

        # Laylat al-Qadr.
        self._add_laylat_al_qadr_day(tr("শবে কদর"))

        # Jumu'atul-Wida.
        self._add_jumuatul_wida(tr("জুমাতুল বিদা"))

        # Eid al-Fitr.
        name = tr("ঈদুল ফিতর")
        self._add_eid_al_fitr_day(name)
        self._add_eid_al_fitr_day_two(name)
        self._add_eid_al_fitr_day_three(name)

        # Eid al-Adha.
        name = tr("ঈদুল আজহা")
        self._add_eid_al_adha_day(name)
        self._add_eid_al_adha_day_two(name)
        self._add_eid_al_adha_day_three(name)

        # Buddha Purnima (Boishakhi Purnima).
        self._add_buddha_purnima(tr("বুদ্ধ পূর্ণিমা (বৈশাখী পূর্ণিমা)"))

        # Janmashtami.
        self._add_janmashtami(tr("জন্মাষ্টমী"))

        if self._year >= 2025:
            # Durga Puja (Nabami).
            self._add_maha_navami(tr("দুর্গাপূজা (নবমী)"))

        # Durga Puja (Bijoya Dashami).
        self._add_dussehra(tr("দুর্গাপূজা (বিজয়া দশমী)"))


class BD(Bangladesh):
    pass


class BGD(Bangladesh):
    pass


class BangladeshHinduHolidays(_CustomHinduHolidays):
    # Official BB circulars (2002, 2005-2027) and MoPA notifications (2020, 2025-2027).
    # 2001, 2003, and 2004 follow Vaisakha Purnima dates where BB circulars are unavailable.
    BUDDHA_PURNIMA_DATES = {
        2001: (MAY, 7),
        2002: (MAY, 25),
        2003: (MAY, 16),
        2004: (MAY, 4),
        2005: (MAY, 22),
        2006: (MAY, 11),
        # Amended from May 20 via DOS Circular Letter No. 04/2008.
        2008: (MAY, 19),
        2009: (MAY, 9),
        2013: (MAY, 23),
        2014: (MAY, 13),
        2015: (MAY, 3),
        2018: (APR, 29),
        2020: (MAY, 6),
        2022: (MAY, 15),
        2023: (MAY, 4),
        2024: (MAY, 22),
        2025: (MAY, 11),
    }

    # Official BB circulars (2005-2024) and MoPA notifications (2020, 2025-2027).
    DUSSEHRA_DATES = {
        2005: (OCT, 13),
        2013: (OCT, 14),
        2014: (OCT, 4),
        # Amended from Oct 23 to Oct 22 via DOS Circular Letter No. 16/2015.
        2015: (OCT, 22),
        2020: (OCT, 26),
        2024: (OCT, 13),
        2026: (OCT, 21),
        2027: (OCT, 10),
    }

    # Official BB circulars (2005-2024) and DOS Circular Letter No. 09/2010.
    JANMASHTAMI_DATES = {
        2005: (AUG, 26),
        2009: (AUG, 13),
        # Amended from Aug 15 to Sep 2 (DOS 05/2010) and then Sep 1 (DOS 09/2010).
        2010: (SEP, 1),
        2012: (AUG, 9),
        2014: (AUG, 17),
        2017: (AUG, 14),
        2018: (SEP, 2),
        2019: (AUG, 23),
        2020: (AUG, 11),
        2022: (AUG, 18),
        2023: (SEP, 6),
    }

    # MoPA public holiday notifications (2025-2027).
    MAHA_NAVAMI_DATES = {
        2026: (OCT, 20),
        2027: (OCT, 9),
    }


class BangladeshIslamicHolidays(_CustomIslamicHolidays):
    # https://web.archive.org/web/20260217084631/https://www.timeanddate.com/holidays/bangladesh/ashura
    ASHURA_DATES_CONFIRMED_YEARS = (2022, 2027)

    # https://web.archive.org/web/20260312222435/https://www.timeanddate.com/holidays/bangladesh/eid-ul-adha-holiday-1
    EID_AL_ADHA_DATES_CONFIRMED_YEARS = (2022, 2027)

    # https://web.archive.org/web/20260306105427/https://www.timeanddate.com/holidays/bangladesh/eid-ul-fitr
    EID_AL_FITR_DATES_CONFIRMED_YEARS = (2022, 2027)
    EID_AL_FITR_DATES = {
        2024: (APR, 10),
    }

    # https://web.archive.org/web/20260211032830/https://www.timeanddate.com/holidays/bangladesh/jumatul-bidah
    JUMUATUL_WIDA_DATES_CONFIRMED_YEARS = (2022, 2027)
    JUMUATUL_WIDA_DATES = {
        2023: (APR, 21),
        2026: (MAR, 20),
    }

    # https://web.archive.org/web/20260212150035/https://www.timeanddate.com/holidays/bangladesh/shab-e-qadr
    LAYLAT_AL_QADR_DATES_CONFIRMED_YEARS = (2022, 2027)

    # https://web.archive.org/web/20260311051126/https://www.timeanddate.com/holidays/bangladesh/eid-e-milad-un-nabi
    MAWLID_DATES_CONFIRMED_YEARS = (2022, 2027)
    MAWLID_DATES = {
        2025: (SEP, 6),
    }

    # https://web.archive.org/web/20251206185532/https://www.timeanddate.com/holidays/bangladesh/shab-e-barat
    IMAM_MAHDI_BIRTHDAY_DATES_CONFIRMED_YEARS = (2022, 2027)


class BangladeshStaticHolidays:
    """Bangladesh special holidays.

    References:
        * [2024 Jan 7 Election Day](https://web.archive.org/web/20260509181553/https://mopa.gov.bd/pages/public-holiday/দ্বাদশ-জাতীয়-সংসদ-নির্বাচন-উপলক্ষ্যে-০৭-জানুয়ারি-২০২৪-তারিখ-331623-694139b3a31054345f0e63e8)
        * [2024 Aug 5-7 holidays](https://web.archive.org/web/20260509180928/https://mopa.gov.bd/pages/public-holiday/০৫-আগস্ট-২০২৪-০৬-আগস্ট-২০২৪-ও-০৭-আগস্ট-২০২৪-তারিখ-নির্বাহী-আদেশে-58d844-694139b3a31054345f0e6400)
        * [2024 Oct 10 Durga Puja](https://web.archive.org/web/20260813160905/https://www.bb.org.bd/mediaroom/circulars/dos/oct082024dosl25.pdf)
        * [2026 Durga Puja workday swap](https://web.archive.org/web/20261218095031/https://www.bb.org.bd/mediaroom/circulars/sdad/oct112026sdadl15.pdf)
    """

    # Date format used for substituted holidays.
    substituted_date_format = tr("%d/%m/%Y")

    # Day off (substituted from %s).
    substituted_label = tr("ছুটির দিন (%s থেকে প্রতিস্থাপিত)")

    # Public Holiday.
    public_holiday_name = tr("সাধারণ ছুটি")

    # Durga Puja.
    durga_puja_name = tr("দুর্গাপূজা")

    special_public_holidays = {
        2024: (
            (JAN, 7, public_holiday_name),
            (AUG, 5, public_holiday_name),
            (AUG, 6, public_holiday_name),
            (AUG, 7, public_holiday_name),
            (OCT, 10, durga_puja_name),
        ),
        2026: (OCT, 22, OCT, 17),
    }
