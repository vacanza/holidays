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

from holidays.calendars.gregorian import JAN, MAR, JUL, SEP, NOV, DEC
from holidays.constants import HALF_DAY, PUBLIC
from holidays.countries.philippines import Philippines
from holidays.groups import StaticHolidays
from holidays.helpers import tr


class PhilippineStockExchange(Philippines):
    """Philippine Stock Exchange (XPHS) holidays.

    The Philippine Stock Exchange is closed on weekdays falling on Philippine
    regular holidays and special (non-working) days. There is no observed
    shift: a holiday falling on a weekend simply produces no closure.

    References:
        * [Proclamation No. 1006/2025](https://archive.org/details/20250903-proc-1006-frm)
        * [Proclamation No. 1427/2026](https://archive.org/details/20260908-proc-1427)
        * [PSE Memorandum CN-No. 2022-0050](https://web.archive.org/web/20250614031309/https://documents.pse.com.ph/CircularOPSPDF/CN-2022-0050.pdf)
        * [PSE Memorandum CN-No. 2026-0034](https://web.archive.org/web/20261207052445/https://documents.pse.com.ph/CircularOPSPDF/CN-2026-0034.pdf)
        * [PSE Memorandum CN-No. 2026-0052](https://web.archive.org/web/20261207052445/https://documents.pse.com.ph/CircularOPSPDF/CN-2026-0052.pdf)
        * [PSE Memorandum CN-No. 2026-0059](https://web.archive.org/web/20261207052448/https://documents.pse.com.ph/CircularOPSPDF/CN-2026-0059.pdf)
    """

    country = None  # type: ignore[assignment]
    market = "XPHS"
    parent_entity = Philippines
    supported_categories = (HALF_DAY, PUBLIC)  # type: ignore[assignment]
    start_year = 2020

    def __init__(self, *args, **kwargs):
        StaticHolidays.__init__(self, PhilippineStockExchangeStaticHolidays)
        super().__init__(*args, **kwargs)

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)


class XPHS(PhilippineStockExchange):
    pass


class PhilippineStockExchangeStaticHolidays:
    """Philippine Stock Exchange (XPHS) special holidays.

    Trading suspension announcements:
        * [PSE Memorandum CN-No. 2020-0002](https://web.archive.org/web/20250616012124/https://documents.pse.com.ph/CircularOPSPDF/CN-2020-0002.pdf)
        * [PSE Memorandum CN-No. 2020-0021](https://web.archive.org/web/20250614034313/https://documents.pse.com.ph/CircularOPSPDF/CN-2020-0021.pdf)
        * [PSE Memorandum CN-No. 2020-0025](https://web.archive.org/web/20250614034301/https://documents.pse.com.ph/CircularOPSPDF/CN-2020-0025.pdf)
        * [PSE Memorandum CN-No. 2020-0096](https://web.archive.org/web/20250614033415/https://documents.pse.com.ph/CircularOPSPDF/CN-2020-0096.pdf)
        * [PSE Memorandum CN-No. 2022-0002](https://web.archive.org/web/20250614032428/https://documents.pse.com.ph/CircularOPSPDF/CN-2022-0002.pdf)
        * [PSE Memorandum CN-No. 2022-0035](https://web.archive.org/web/20250614031552/https://documents.pse.com.ph/CircularOPSPDF/CN-2022-0035.pdf)
        * [PSE Memorandum CN-No. 2024-0038](https://web.archive.org/web/20261207053358/https://documents.pse.com.ph/CircularOPSPDF/CN-2024-0038.pdf)

    Half-day trading announcements:
        * [PSE Memorandum CN-No. 2021-0063](https://web.archive.org/web/20251017142011/https://documents.pse.com.ph/CircularOPSPDF/CN-2021-0063.pdf)
    """

    # %s (markets close early).
    pause_label = tr("%s (markets close early)")

    # COVID-19 Trading Suspension.
    covid_traging_suspension = tr("COVID-19 Trading Suspension")

    special_public_holidays = {
        2020: (
            # Taal Volcano Trading Suspension.
            (JAN, 13, tr("Taal Volcano Trading Suspension")),
            (MAR, 17, covid_traging_suspension),
            (MAR, 18, covid_traging_suspension),
            # Typhoon Ulysses Trading Suspension.
            (NOV, 12, tr("Typhoon Ulysses Trading Suspension")),
        ),
        2022: (
            # Technical Halt Trading Suspension.
            (JAN, 4, tr("Technical Halt Trading Suspension")),
            # Typhoon Karding Trading Suspension.
            (SEP, 26, tr("Typhoon Karding Trading Suspension")),
        ),
        # Typhoon Carina Trading Suspension.
        2024: (JUL, 24, tr("Typhoon Carina Trading Suspension")),
    }

    special_half_day_holidays = {
        2021: (
            # Christmas Eve.
            (DEC, 24, (pause_label, tr("Christmas Eve"))),
            # Last Day of the Year.
            (DEC, 31, (pause_label, tr("Last Day of the Year"))),
        ),
    }
