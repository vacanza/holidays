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

from holidays.calendars.gregorian import OCT, FRI, SAT, SUN
from holidays.groups import InternationalHolidays, IslamicHolidays
from holidays.helpers import tr
from holidays.holiday_base import HolidayBase


class Mauritania(HolidayBase, InternationalHolidays, IslamicHolidays):
    """Mauritania holidays.

    References:
        * <https://en.wikipedia.org/wiki/Public_holidays_in_Mauritania>
        * <https://web.archive.org/web/20250408205543/https://www.timeanddate.com/holidays/mauritania/>
        * <https://web.archive.org/web/20261130042809/https://www.mauritanie.fr/culture/jours-feries.html>
        * <https://web.archive.org/web/20260606111703/https://www.comptoirdesvoyages.fr/guide/mauritanie/quand-partir-en-mauritanie/les-jours-feries-en-mauritanie/4830>
        * [Weekend change, September 2014](https://web.archive.org/web/20261218111512/https://www.voaafrique.com/a/en-mauritanie-le-weekend-va-changer/2447189.html)
    """

    country = "MR"
    default_language = "ar"
    # %s (estimated).
    estimated_label = tr("%s (تقديري)")
    supported_languages = ("ar", "bn", "en_US", "fr", "hi", "ur_PK")
    weekend = {FRI, SAT}

    def __init__(self, *args, islamic_show_estimated: bool = True, **kwargs):
        """
        Args:
            islamic_show_estimated:
                Whether to add "estimated" label to Islamic holidays name
                if holiday date is estimated.
        """
        InternationalHolidays.__init__(self)
        IslamicHolidays.__init__(self, show_estimated=islamic_show_estimated)
        super().__init__(*args, **kwargs)

    def _get_weekend(self, dt: date) -> set[int]:
        # The weekend moved from Friday-Saturday to Saturday-Sunday on October 1st, 2014.
        return {SAT, SUN} if dt >= date(2014, OCT, 1) else {FRI, SAT}

    def _populate_public_holidays(self):
        # New Year's Day.
        self._add_new_years_day(tr("رأس السنة الميلادية"))

        # Labor Day.
        self._add_labor_day(tr("عيد العمال"))

        # Africa Day.
        self._add_africa_day(tr("يوم أفريقيا"))

        if self._year >= 1960:
            # Independence Day.
            self._add_holiday_nov_28(tr("عيد الاستقلال"))

        # Islamic holidays.

        # Islamic New Year.
        self._add_islamic_new_year_day(tr("رأس السنة الهجرية"))

        # Prophet's Birthday.
        self._add_mawlid_day(tr("المولد النبوي الشريف"))

        # Eid al-Fitr.
        name = tr("عيد الفطر")
        self._add_eid_al_fitr_day(name)
        self._add_eid_al_fitr_day_two(name)

        # Eid al-Adha.
        name = tr("عيد الأضحى")
        self._add_eid_al_adha_day(name)
        self._add_eid_al_adha_day_two(name)


class MR(Mauritania):
    pass


class MRT(Mauritania):
    pass
