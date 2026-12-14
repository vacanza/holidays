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
from holidays.calendars.gregorian import JAN, MAR, APR, MAY, OCT, NOV, _timedelta
from holidays.constants import HALF_DAY, PUBLIC
from holidays.groups import (
    ChristianHolidays,
    HinduCalendarHolidays,
    IslamicHolidays,
    StaticHolidays,
)
from holidays.helpers import tr
from holidays.observed_holiday_base import ObservedHolidayBase, SAT_SUN_TO_NONE


class MultiCommodityExchangeOfIndia(
    ObservedHolidayBase, HinduCalendarHolidays, ChristianHolidays, IslamicHolidays, StaticHolidays
):
    """Multi Commodity Exchange of India (MCX) holidays.

    MCX trades in two sessions: Morning Session (09:00-17:00 IST) and Evening Session
    (17:00-23:30/23:55 IST). Full-day closures (both sessions closed) are mapped to `PUBLIC`,
    while single-session closures (morning or evening session closed) are mapped to `HALF_DAY`.

    References:
        * <https://www.mcxindia.com/market-operations/trading-surveillance/trading-holidays>
        * [Circular MCX/TRD/814/2024 (2025)](https://www.mcxindia.com/circulars/all-circulars)
        * [Circular MCX/TRD/636/2025 (2026)](https://www.mcxindia.com/circulars/all-circulars)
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
        kwargs.setdefault("observed_rule", SAT_SUN_TO_NONE)
        super().__init__(*args, **kwargs)

    def _populate_public_holidays(self):
        # Republic Day.
        self._move_holiday(self._add_holiday_jan_26(tr("Republic Day")))

        # Good Friday.
        self._add_good_friday(tr("Good Friday"))

        # Independence Day.
        self._move_holiday(self._add_holiday_aug_15(tr("Independence Day")))

        # Mahatma Gandhi Jayanti.
        self._move_holiday(self._add_holiday_oct_2(tr("Mahatma Gandhi Jayanti")))

        # In 2025, Dussehra coincided with Mahatma Gandhi Jayanti (both sessions closed).
        if self._year == 2025:
            # Dussehra.
            self._move_holiday(self._add_dussehra(tr("Dussehra")))

        # In 2024 only the morning session closed; from 2025 both sessions close
        # (apart from special Muhurat trading).
        if self._year >= 2025:
            # Diwali Laxmi Pujan.
            self._move_holiday(self._add_diwali_india(tr("Diwali Laxmi Pujan")))

        # Christmas.
        self._move_holiday(self._add_christmas_day(tr("Christmas")))

    def _populate_half_day_holidays(self):
        # %s (Evening Session Closed).
        evening_closed_label = tr("%s (Evening Session Closed)")
        # %s (Morning Session Closed).
        morning_closed_label = tr("%s (Morning Session Closed)")

        self._move_holiday(
            self._add_holiday_jan_1(
                self._format_holiday_name(
                    evening_closed_label,
                    # New Year's Day.
                    tr("New Year's Day"),
                )
            )
        )

        self._move_holiday(
            self._add_maha_shivaratri(
                self._format_holiday_name(
                    morning_closed_label,
                    # Maha Shivaratri.
                    tr("Maha Shivaratri"),
                )
            )
        )

        self._move_holiday(
            self._add_holi(
                self._format_holiday_name(
                    morning_closed_label,
                    # Holi.
                    tr("Holi"),
                )
            )
        )

        self._move_holiday(
            self._add_ram_navami(
                self._format_holiday_name(
                    morning_closed_label,
                    # Ram Navami.
                    tr("Ram Navami"),
                )
            )
        )

        self._move_holiday(
            self._add_mahavir_jayanti(
                self._format_holiday_name(
                    morning_closed_label,
                    # Mahavir Jayanti.
                    tr("Mahavir Jayanti"),
                )
            )
        )

        good_friday = _timedelta(self._easter_sunday, -2)
        if (good_friday.month, good_friday.day) != (APR, 14):
            self._move_holiday(
                self._add_holiday_apr_14(
                    self._format_holiday_name(
                        morning_closed_label,
                        # Dr. B. R. Ambedkar Jayanti.
                        tr("Dr. Baba Saheb Ambedkar Jayanti"),
                    )
                )
            )

        self._move_holiday(
            self._add_holiday_may_1(
                self._format_holiday_name(
                    morning_closed_label,
                    # Maharashtra Day.
                    tr("Maharashtra Day"),
                )
            )
        )

        self._move_holiday(
            self._add_ganesh_chaturthi(
                self._format_holiday_name(
                    morning_closed_label,
                    # Ganesh Chaturthi.
                    tr("Ganesh Chaturthi"),
                )
            )
        )

        if self._year != 2025:
            self._move_holiday(
                self._add_dussehra(
                    self._format_holiday_name(
                        morning_closed_label,
                        # Dussehra.
                        tr("Dussehra"),
                    )
                )
            )

        if self._year == 2024:
            self._move_holiday(
                self._add_diwali_india(
                    self._format_holiday_name(
                        morning_closed_label,
                        # Diwali Laxmi Pujan.
                        tr("Diwali Laxmi Pujan"),
                    )
                )
            )

        self._move_holiday(
            self._add_govardhan_puja(
                self._format_holiday_name(
                    morning_closed_label,
                    # Diwali Balipratipada.
                    tr("Diwali Balipratipada"),
                )
            )
        )

        self._move_holiday(
            self._add_guru_nanak_jayanti(
                self._format_holiday_name(
                    morning_closed_label,
                    # Guru Nanak Jayanti.
                    tr("Guru Nanak Jayanti"),
                )
            )
        )

        for dt in self._add_ashura_day(
            self._format_holiday_name(
                morning_closed_label,
                # Ashura.
                tr("Muharram"),
            )
        ):
            self._move_holiday(dt)

        for dt in self._add_eid_al_fitr_day(
            self._format_holiday_name(
                morning_closed_label,
                # Eid al-Fitr.
                tr("Id-Ul-Fitr (Ramadan Eid)"),
            )
        ):
            self._move_holiday(dt)

        for dt in self._add_eid_al_adha_day(
            self._format_holiday_name(
                morning_closed_label,
                # Eid al-Adha.
                tr("Bakri Id"),
            )
        ):
            self._move_holiday(dt)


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

    special_half_day_holidays = {
        2024: (
            # Ram Mandir Pran Pratishtha.
            (JAN, 22, tr("Ram Mandir Pran Pratishtha (Morning Session Closed)")),
            # Parliamentary General Election.
            (MAY, 20, tr("Parliamentary General Election (Morning Session Closed)")),
            # Maharashtra Assembly Election.
            (NOV, 20, tr("Maharashtra Assembly Election (Morning Session Closed)")),
        ),
        2026: (
            # Maharashtra Municipal Corporation Election.
            (JAN, 15, tr("Maharashtra Municipal Corporation Election (Morning Session Closed)")),
        ),
    }
