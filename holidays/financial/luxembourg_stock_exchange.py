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

from holidays.constants import HALF_DAY, PUBLIC
from holidays.groups import ChristianHolidays, InternationalHolidays
from holidays.helpers import tr
from holidays.holiday_base import HolidayBase


class LuxembourgStockExchange(HolidayBase, ChristianHolidays, InternationalHolidays):
    """Luxembourg Stock Exchange (LuxSE) holidays.

    The Luxembourg Stock Exchange is closed on weekdays falling on New Year's Day,
    Good Friday, Easter Monday, Labor Day, Christmas Day, and Saint Stephen's Day,
    while remaining open on other Luxembourg public holidays (Europe Day, Ascension Day,
    Pentecost Monday, National Day, Assumption Day, and All Saints' Day). Trading
    sessions close early at 14:05 CET on Christmas Eve and New Year's Eve when they
    fall on weekdays.

    References:
        * [2023](https://web.archive.org/web/20230202112049/https://www.luxse.com/trading/opening-hours-and-closing-days)
        * [2023-2024](https://web.archive.org/web/20231202125637/https://www.luxse.com/trading/opening-hours-and-closing-days)
        * [2025-2026](https://web.archive.org/web/20251210234743/https://www.luxse.com/trading/opening-hours-and-closing-days)
        * [2026-2027](https://web.archive.org/web/20261203213224/https://www.luxse.com/trading/opening-hours-and-closing-days)
    """

    market = "XLUX"
    default_language = "lb"
    supported_categories = (HALF_DAY, PUBLIC)
    supported_languages = ("de", "en_US", "fr", "lb", "uk")
    start_year = 2023

    # %s (markets close at 14:05 CET).
    begin_time_label = tr("%s (Mäert schléissen um 14:05 CET)")

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        super().__init__(*args, **kwargs)

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)

    def _populate_public_holidays(self):
        # New Year's Day.
        self._add_new_years_day(tr("Neijoerschdag"))

        # Good Friday.
        self._add_good_friday(tr("Karfreideg"))

        # Easter Monday.
        self._add_easter_monday(tr("Ouschterméindeg"))

        # Labor Day.
        self._add_labor_day(tr("Dag vun der Aarbecht"))

        # Christmas Day.
        self._add_christmas_day(tr("Chrëschtdag"))

        # Saint Stephen's Day.
        self._add_christmas_day_two(tr("Stiefesdag"))

    def _populate_half_day_holidays(self):
        self._add_christmas_eve(
            # Christmas Eve.
            self._format_holiday_name(self.begin_time_label, tr("Hellegowend"))
        )

        self._add_new_years_eve(
            # New Year's Eve.
            self._format_holiday_name(self.begin_time_label, tr("Silvester"))
        )


class XLUX(LuxembourgStockExchange):
    pass


class LuxSE(LuxembourgStockExchange):
    pass
