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
from holidays.calendars.gregorian import JAN, MAR, APR, MAY, AUG, OCT, NOV, DEC, _timedelta
from holidays.constants import HALF_DAY, PUBLIC
from holidays.groups import (
    ChristianHolidays,
    HinduCalendarHolidays,
    IslamicHolidays,
    StaticHolidays,
)
from holidays.helpers import tr
from holidays.holiday_base import HolidayBase


class MultiCommodityExchangeOfIndia(
    HolidayBase, HinduCalendarHolidays, ChristianHolidays, IslamicHolidays, StaticHolidays
):
    """Multi Commodity Exchange of India (MCX) holidays.

    MCX trades in two sessions: Morning Session (09:00-17:00 IST) and Evening Session
    (17:00-23:30/23:55 IST). Full-day closures (both sessions closed) are mapped to `PUBLIC`,
    while single-session closures (morning or evening session closed) are mapped to `HALF_DAY`.

    References:
        * <https://www.mcxindia.com/market-operations/trading-surveillance/trading-holidays>
        * <https://www.mcxindia.com/circulars/all-circulars>
    """

    market = "XIMC"
    default_language = "en_IN"
    # %s (estimated).
    estimated_label = tr("%s (estimated)")
    supported_categories = (HALF_DAY, PUBLIC)
    supported_languages = ("en_IN", "en_US", "hi")
    start_year = 2024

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
        HinduCalendarHolidays.__init__(self, cls=MultiCommodityExchangeOfIndiaHinduHolidays)
        IslamicHolidays.__init__(
            self,
            cls=MultiCommodityExchangeOfIndiaIslamicHolidays,
            show_estimated=islamic_show_estimated,
            calendar_delta_days=+1,
        )
        StaticHolidays.__init__(self, cls=MultiCommodityExchangeOfIndiaStaticHolidays)
        super().__init__(*args, **kwargs)

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)

    def _populate_public_holidays(self):
        # Republic Day.
        self._add_holiday_jan_26(tr("Republic Day"))

        # Good Friday.
        self._add_good_friday(tr("Good Friday"))

        # Independence Day.
        self._add_holiday_aug_15(tr("Independence Day"))

        # Mahatma Gandhi Jayanti.
        self._add_holiday_oct_2(tr("Mahatma Gandhi Jayanti"))

        # In 2024 only the morning session closed; from 2025 both sessions close
        # (apart from special Muhurat trading).
        if self._year >= 2025:
            # Diwali Laxmi Pujan.
            self._add_diwali_india(tr("Diwali Laxmi Pujan"))

        # Christmas.
        self._add_christmas_day(tr("Christmas"))

    def _populate_half_day_holidays(self):
        # %s (Evening Session Closed).
        evening_closed_label = tr("%s (Evening Session Closed)")
        # %s (Morning Session Closed).
        morning_closed_label = tr("%s (Morning Session Closed)")

        self._add_holiday_jan_1(
            # New Year's Day.
            self._format_holiday_name(evening_closed_label, tr("New Year's Day"))
        )

        self._add_maha_shivaratri(
            # Maha Shivaratri.
            self._format_holiday_name(morning_closed_label, tr("Maha Shivaratri"))
        )

        self._add_holi(
            # Holi.
            self._format_holiday_name(morning_closed_label, tr("Holi"))
        )

        self._add_ram_navami(
            # Ram Navami.
            self._format_holiday_name(morning_closed_label, tr("Ram Navami"))
        )

        self._add_mahavir_jayanti(
            # Mahavir Jayanti.
            self._format_holiday_name(morning_closed_label, tr("Mahavir Jayanti"))
        )

        good_friday = _timedelta(self._easter_sunday, -2)
        if (good_friday.month, good_friday.day) != (APR, 14):
            self._add_holiday_apr_14(
                self._format_holiday_name(
                    morning_closed_label,
                    # Dr. B. R. Ambedkar Jayanti.
                    tr("Dr. Baba Saheb Ambedkar Jayanti"),
                )
            )

        self._add_holiday_may_1(
            # Maharashtra Day.
            self._format_holiday_name(morning_closed_label, tr("Maharashtra Day"))
        )

        self._add_ganesh_chaturthi(
            # Ganesh Chaturthi.
            self._format_holiday_name(morning_closed_label, tr("Ganesh Chaturthi"))
        )

        if self._year != 2025:
            self._add_dussehra(
                # Dussehra.
                self._format_holiday_name(morning_closed_label, tr("Dussehra"))
            )

        self._add_govardhan_puja(
            # Diwali Balipratipada.
            self._format_holiday_name(morning_closed_label, tr("Diwali Balipratipada"))
        )

        self._add_guru_nanak_jayanti(
            # Guru Nanak Jayanti.
            self._format_holiday_name(morning_closed_label, tr("Guru Nanak Jayanti"))
        )

        full_closure_dates = {
            date(self._year, JAN, 26),
            good_friday,
            date(self._year, AUG, 15),
            date(self._year, OCT, 2),
            date(self._year, DEC, 25),
        }
        existing_full_closures = {dt: self[dt] for dt in full_closure_dates if dt in self}

        self._add_ashura_day(
            # Ashura.
            self._format_holiday_name(morning_closed_label, tr("Muharram"))
        )

        self._add_eid_al_fitr_day(
            # Eid al-Fitr.
            self._format_holiday_name(morning_closed_label, tr("Id-Ul-Fitr (Ramadan Eid)"))
        )

        self._add_eid_al_adha_day(
            # Eid al-Adha.
            self._format_holiday_name(morning_closed_label, tr("Bakri Id"))
        )

        for dt in full_closure_dates:
            if dt in existing_full_closures:
                self[dt] = existing_full_closures[dt]
            else:
                self.pop(dt, False)


class XIMC(MultiCommodityExchangeOfIndia):
    pass


class MCX(MultiCommodityExchangeOfIndia):
    pass


class MultiCommodityExchangeOfIndiaHinduHolidays(_CustomHinduHolidays):
    DIWALI_INDIA_DATES = {
        2024: (NOV, 1),
        2025: (OCT, 21),
    }

    HOLI_DATES = {
        2026: (MAR, 3),
    }


class MultiCommodityExchangeOfIndiaIslamicHolidays(_CustomIslamicHolidays):
    ASHURA_DATES_CONFIRMED_YEARS = (2024, 2026)
    EID_AL_ADHA_DATES_CONFIRMED_YEARS = (2024, 2026)
    EID_AL_FITR_DATES_CONFIRMED_YEARS = (2024, 2026)


class MultiCommodityExchangeOfIndiaStaticHolidays:
    """Multi Commodity Exchange of India (MCX) special holidays."""

    # %s (Morning Session Closed).
    morning_closed_label = tr("%s (Morning Session Closed)")

    special_public_holidays = {
        # Dussehra.
        2025: (OCT, 2, tr("Dussehra")),
    }

    special_half_day_holidays = {
        2024: (
            # Ram Mandir Pran Pratishtha.
            (JAN, 22, (morning_closed_label, tr("Ram Mandir Pran Pratishtha"))),
            # Parliamentary General Election.
            (MAY, 20, (morning_closed_label, tr("Parliamentary General Election"))),
            # Diwali Laxmi Pujan.
            (NOV, 1, (morning_closed_label, tr("Diwali Laxmi Pujan"))),
            # Maharashtra Assembly Election.
            (NOV, 20, (morning_closed_label, tr("Maharashtra Assembly Election"))),
        ),
        2026: (
            # Maharashtra Municipal Corporation Election.
            (JAN, 15, (morning_closed_label, tr("Maharashtra Municipal Corporation Election"))),
        ),
    }
