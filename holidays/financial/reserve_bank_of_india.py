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

from holidays.calendars import _CustomHinduHolidays, _CustomIslamicHolidays
from holidays.calendars.gregorian import (
    JAN,
    FEB,
    MAR,
    APR,
    MAY,
    JUL,
    SEP,
    OCT,
    NOV,
    _timedelta,
    SAT,
    SUN,
)
from holidays.groups import (
    ChristianHolidays,
    HinduCalendarHolidays,
    IslamicHolidays,
    StaticHolidays,
)
from holidays.helpers import tr
from holidays.holiday_base import HolidayBase


class ReserveBankOfIndia(
    HolidayBase, ChristianHolidays, HinduCalendarHolidays, IslamicHolidays, StaticHolidays
):
    """Reserve Bank of India (RBI) holidays.

    Bank holidays in Mumbai under the Negotiable Instruments Act, 1881, as published by the RBI.
    These are bank holidays, not payment system closures: NEFT and RTGS operate around the clock
    since December 2019 and December 2020 respectively.

    Holidays falling on a Saturday are included, those falling on a Sunday are not. The recurring
    second and fourth Saturday bank holidays (since September 2015) are treated as weekend days,
    other Saturdays are working days.

    References:
        * [RBI Holiday Matrix](https://web.archive.org/web/20261208234306/https://www.rbi.org.in/Scripts/HolidayMatrixDisplay.aspx)
        * [Second and fourth Saturdays](https://web.archive.org/web/20260615011737/https://rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=34844)
        * [February 7, 2022](https://web.archive.org/web/20260116201039/https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=53229)
        * [Bakri Id 2023](https://web.archive.org/web/20230627132547/https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=55931)
        * [Id-E-Milad 2023](https://web.archive.org/web/20261103135333/https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=56455)
        * [January 22, 2024](https://web.archive.org/web/20250810032520/https://www.rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=57166)
        * [Id-E-Milad 2024](https://web.archive.org/web/20260211093704/https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=58712)
        * [Id-E-Milad 2025](https://web.archive.org/web/20250916011820/https://rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=61158)
        * [January 15, 2026](https://web.archive.org/web/20260218002952/https://www.ccilindia.com/documents/d/ccil/unscheduled-holiday-notification-january-15-2026-pdf)
    """

    market = "XRBI"
    default_language = "en_IN"
    # %s (estimated).
    estimated_label = tr("%s (estimated)")
    supported_languages = ("en_IN", "en_US", "hi")
    start_year = 2011

    def __init__(self, *args, islamic_show_estimated: bool = True, **kwargs):
        """
        Args:
            islamic_show_estimated:
                Whether to add "estimated" label to Islamic holidays name
                if holiday date is estimated.

        In India, the dates of the Islamic calendar usually fall a day later than
        the corresponding dates in the Umm al-Qura calendar.
        """
        ChristianHolidays.__init__(self)
        HinduCalendarHolidays.__init__(self, cls=ReserveBankOfIndiaHinduHolidays)
        IslamicHolidays.__init__(
            self,
            cls=ReserveBankOfIndiaIslamicHolidays,
            show_estimated=islamic_show_estimated,
            calendar_delta_days=+1,
        )
        StaticHolidays.__init__(self, cls=ReserveBankOfIndiaStaticHolidays)
        super().__init__(*args, **kwargs)

    def _get_weekend(self, dt: date) -> set[int]:
        # Sundays, and the 2nd & 4th Saturday of each month since September 1, 2015.
        if dt >= date(2015, SEP, 1) and dt.weekday() == SAT and (dt.day - 1) // 7 + 1 in {2, 4}:
            return {SAT, SUN}
        return {SUN}

    def _add_holiday(self, name, *args):
        if self._is_sunday(*args):
            return None

        return super()._add_holiday(name, *args)

    def _add_closing_day(self, name: str, dt: date) -> date | None:
        """Add closing of accounts day, moved to Monday if it falls on a Sunday."""
        return self._add_holiday(name, _timedelta(dt, +1) if self._is_sunday(dt) else dt)

    def _populate_public_holidays(self):
        # Republic Day.
        self._add_holiday_jan_26(tr("Republic Day"))

        # Chhatrapati Shivaji Maharaj Jayanti.
        self._add_holiday_feb_19(tr("Chhatrapati Shivaji Maharaj Jayanti"))

        # Annual Closing of Bank Accounts.
        self._add_closing_day(tr("Annual Closing of Bank Accounts"), date(self._year, APR, 1))

        # Good Friday.
        self._add_good_friday(tr("Good Friday"))

        # Dr. B. R. Ambedkar Jayanti.
        self._add_holiday_apr_14(tr("Dr. Baba Saheb Ambedkar Jayanti"))

        # Maharashtra Day.
        self._add_holiday_may_1(tr("Maharashtra Day"))

        if self._year <= 2018:
            # Annual Closing of RBI.
            self._add_closing_day(tr("Annual Closing of RBI"), date(self._year, JUL, 1))

        # Independence Day.
        self._add_holiday_aug_15(tr("Independence Day"))

        # Mahatma Gandhi Jayanti.
        self._add_holiday_oct_2(tr("Mahatma Gandhi Jayanti"))

        # Christmas.
        self._add_christmas_day(tr("Christmas"))

        # Hindu Calendar Holidays.

        # Maha Shivaratri.
        self._add_maha_shivaratri(tr("Maha Shivaratri"))

        # Holi.
        self._add_holi(tr("Holi"))

        # Gudi Padwa.
        self._add_gudi_padwa(tr("Gudi Padwa"))

        # Ram Navami.
        self._add_ram_navami(tr("Ram Navami"))

        # Mahavir Jayanti.
        self._add_mahavir_jayanti(tr("Mahavir Jayanti"))

        # Buddha Purnima.
        self._add_buddha_purnima(tr("Buddha Purnima"))

        # Parsi New Year (Shahenshahi).
        self._add_parsi_new_year(tr("Parsi New Year (Shahenshahi)"))

        # Ganesh Chaturthi.
        self._add_ganesh_chaturthi(tr("Ganesh Chaturthi"))

        # Dussehra.
        self._add_dussehra(tr("Dussehra"))

        # Diwali Laxmi Pujan.
        self._add_diwali_india(tr("Diwali Laxmi Pujan"))

        # Diwali Balipratipada.
        self._add_govardhan_puja(tr("Diwali Balipratipada"))

        # Guru Nanak Jayanti.
        self._add_guru_nanak_jayanti(tr("Guru Nanak Jayanti"))

        # Islamic Calendar Holidays.

        # Ashura.
        self._add_ashura_day(tr("Muharram"))

        # Prophet's Birthday.
        self._add_mawlid_day(tr("Id-E-Milad"))

        # Eid al-Fitr.
        self._add_eid_al_fitr_day(tr("Id-Ul-Fitr (Ramadan Eid)"))

        # Eid al-Adha.
        self._add_eid_al_adha_day(tr("Bakri Id"))


class XRBI(ReserveBankOfIndia):
    pass


class RBI(ReserveBankOfIndia):
    pass


class ReserveBankOfIndiaHinduHolidays(_CustomHinduHolidays):
    DIWALI_INDIA_DATES = {
        2024: (NOV, 1),
        2025: (OCT, 21),
    }

    DUSSEHRA_DATES = {
        2018: (OCT, 18),
    }

    GOVARDHAN_PUJA_DATES = {
        2020: (NOV, 16),
        2022: (OCT, 26),
        2023: (NOV, 14),
    }

    HOLI_DATES = {
        2023: (MAR, 7),
        2026: (MAR, 3),
    }

    MAHAVIR_JAYANTI_DATES = {
        2016: (APR, 19),
        2027: (APR, 19),
    }


class ReserveBankOfIndiaIslamicHolidays(_CustomIslamicHolidays):
    ASHURA_DATES_CONFIRMED_YEARS = (2011, 2027)
    ASHURA_DATES = {
        2013: (NOV, 15),
        2018: (SEP, 20),
    }

    EID_AL_ADHA_DATES_CONFIRMED_YEARS = (2011, 2027)
    EID_AL_ADHA_DATES = {
        2012: (OCT, 26),
        2014: (OCT, 6),
        2015: (SEP, 25),
        2016: (SEP, 13),
    }

    EID_AL_FITR_DATES_CONFIRMED_YEARS = (2011, 2027)
    EID_AL_FITR_DATES = {
        2016: (JUL, 6),
        2021: (MAY, 13),
    }

    MAWLID_DATES_CONFIRMED_YEARS = (2011, 2027)
    MAWLID_DATES = {
        2023: (SEP, 29),
        2024: (SEP, 18),
        2025: (SEP, 8),
    }


class ReserveBankOfIndiaStaticHolidays:
    # Half-Yearly Closing of Bank Accounts.
    half_yearly_closing = tr("Half-Yearly Closing of Bank Accounts")

    # Parliamentary General Election.
    parliamentary_general_election = tr("Parliamentary General Election")

    # Maharashtra Assembly Election.
    maharashtra_assembly_election = tr("Maharashtra Assembly Election")

    # Maharashtra Municipal Corporation Election.
    municipal_corporation_election = tr("Maharashtra Municipal Corporation Election")

    special_public_holidays = {
        2011: (SEP, 30, half_yearly_closing),
        2012: (
            (FEB, 16, municipal_corporation_election),
            (SEP, 29, half_yearly_closing),
        ),
        2014: (
            (APR, 24, parliamentary_general_election),
            (OCT, 15, maharashtra_assembly_election),
        ),
        2017: (FEB, 21, municipal_corporation_election),
        2019: (
            (APR, 29, parliamentary_general_election),
            (OCT, 21, maharashtra_assembly_election),
        ),
        # Day of Mourning for Lata Mangeshkar.
        2022: (FEB, 7, tr("Day of Mourning for Lata Mangeshkar")),
        2024: (
            # Ram Mandir Pran Pratishtha.
            (JAN, 22, tr("Ram Mandir Pran Pratishtha")),
            (MAY, 20, parliamentary_general_election),
            (NOV, 20, maharashtra_assembly_election),
        ),
        2026: (JAN, 15, municipal_corporation_election),
    }
