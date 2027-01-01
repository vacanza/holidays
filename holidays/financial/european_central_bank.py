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

from holidays.calendars.gregorian import DEC
from holidays.groups import ChristianHolidays, InternationalHolidays, StaticHolidays
from holidays.helpers import tr
from holidays.holiday_base import HolidayBase


class EuropeanCentralBank(HolidayBase, ChristianHolidays, InternationalHolidays, StaticHolidays):
    """European Central Bank holidays.

    References:
        * <https://en.wikipedia.org/wiki/TARGET2>
        * <https://web.archive.org/web/20240615220009/https://www.ecb.europa.eu/press/pr/date/1998/html/pr980903.en.html>
        * <https://web.archive.org/web/20250403115031/https://www.ecb.europa.eu/ecb/contacts/working-hours/html/index.en.html>
        * <https://web.archive.org/web/20261108094621/https://www.ecb.europa.eu/ecb/contacts/working-hours/html/index.de.html>
        * <https://web.archive.org/web/20261019194314/https://www.ecb.europa.eu/ecb/contacts/working-hours/html/index.es.html>
        * <https://web.archive.org/web/20260929201317/https://www.ecb.europa.eu/ecb/contacts/working-hours/html/index.fr.html>
        * <https://web.archive.org/web/20260814041112/https://www.ecb.europa.eu/ecb/contacts/working-hours/html/index.it.html>
        * <https://web.archive.org/web/20260819010101/https://www.ecb.europa.eu/ecb/contacts/working-hours/html/index.nl.html>
        * <https://web.archive.org/web/20260902074257/https://www.ecb.europa.eu/ecb/contacts/working-hours/html/index.pl.html>
        * <https://web.archive.org/web/20261023101756/https://www.ecb.europa.eu/ecb/contacts/working-hours/html/index.pt.html>
        * <https://web.archive.org/web/20241109145056/https://www.ecb.europa.eu/press/pr/date/1999/html/pr990715_1.en.html>
        * <https://web.archive.org/web/20241202213944/https://www.ecb.europa.eu/press/pr/date/2000/html/pr001214_4.en.html>
        * <https://web.archive.org/web/20251216040542/https://www.ecb.europa.eu/press/pr/date/2000/html/pr000525_2.en.html>
    """

    market = "XECB"
    default_language = "en_GB"
    supported_languages = (
        "de",
        "en_GB",
        "en_US",
        "es",
        "fr",
        "it",
        "nl",
        "pl",
        "pt_PT",
        "uk",
        "ur_PK",
        "zh_CN",
    )
    start_year = 1999

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        StaticHolidays.__init__(self, EuropeanCentralBankStaticHolidays)
        super().__init__(*args, **kwargs)

    def _populate_public_holidays(self):
        # New Year's Day.
        self._add_new_years_day(tr("New Year's Day"))

        # Christmas Day.
        self._add_christmas_day(tr("Christmas Day"))

        if self._year >= 2000:
            # Good Friday.
            self._add_good_friday(tr("Good Friday"))

            # Easter Monday.
            self._add_easter_monday(tr("Easter Monday"))

            # Labor Day.
            self._add_labor_day(tr("Labour Day"))

            # Christmas Holiday.
            self._add_christmas_day_two(tr("Christmas Holiday"))


class XECB(EuropeanCentralBank):
    pass


class ECB(EuropeanCentralBank):
    pass


class TAR(EuropeanCentralBank):
    pass


class EuropeanCentralBankStaticHolidays:
    # Additional closing day.
    additional_closing_day = tr("Additional closing day")

    special_public_holidays = {
        1999: (DEC, 31, additional_closing_day),
        2001: (DEC, 31, additional_closing_day),
    }
