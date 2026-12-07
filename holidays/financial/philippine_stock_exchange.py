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

from holidays.calendars.gregorian import DEC, JAN, JUL, MAR, NOV, SEP
from holidays.constants import HALF_DAY, PUBLIC
from holidays.countries.philippines import Philippines
from holidays.groups import StaticHolidays
from holidays.helpers import tr


class PhilippineStockExchange(Philippines):
    """Philippine Stock Exchange (XPHS) holidays.

    The Philippine Stock Exchange is closed on weekdays falling on Philippine
    regular holidays and special (non-working) days. There is no observed
    shift: a holiday falling on a weekend simply produces no closure. The
    EDSA People Power Revolution Anniversary is a special working day, so the
    market stays open on February 25. The exchange has no regularly scheduled
    half-days: most days are either a full session or a full closure. The
    shortened sessions of 24 and 31 December 2021 are listed as half-day
    holidays. Trading hours were shortened through the COVID-19 pandemic
    (16 March 2020 to 3 December 2021); those days were full trading days
    on a shorter schedule, not half-day holidays.

    References:
        * [Proclamation No. 1006/2025](https://archive.org/details/20250903-proc-1006-frm)
        * [Proclamation No. 1427/2026](https://archive.org/details/20260908-proc-1427)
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
    """Philippine Stock Exchange special holidays.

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
    covid_label = tr("COVID-19 Trading Suspension")

    # Taal Volcano Trading Suspension.
    taal_label = tr("Taal Volcano Trading Suspension")

    # Technical Halt Trading Suspension.
    technical_halt_label = tr("Technical Halt Trading Suspension")

    # Typhoon Ulysses Trading Suspension.
    typhoon_ulysses_label = tr("Typhoon Ulysses Trading Suspension")

    # Typhoon Karding Trading Suspension.
    typhoon_karding_label = tr("Typhoon Karding Trading Suspension")

    # Typhoon Carina Trading Suspension.
    typhoon_carina_label = tr("Typhoon Carina Trading Suspension")

    special_public_holidays = {
        2020: (
            # Trading suspended due to the Taal Volcano eruption
            # (PSE Memorandum CN-No. 2020-0002).
            (JAN, 13, taal_label),
            # COVID-19 lockdown: trading suspended Tue 17 and Wed 18 Mar 2020
            # (PSE Memoranda CN-No. 2020-0021 and CN-No. 2020-0025).
            # Trading resumed Thu 19 Mar 2020 on shortened hours.
            (MAR, 17, covid_label),
            (MAR, 18, covid_label),
            # Trading suspended by Typhoon Ulysses (Vamco)
            # (PSE Memorandum CN-No. 2020-0096).
            (NOV, 12, typhoon_ulysses_label),
        ),
        2022: (
            # Trading cancelled due to technical problems
            # (PSE Memorandum CN-No. 2022-0002).
            (JAN, 4, technical_halt_label),
            # Trading suspended by Super Typhoon Karding (Noru)
            # (PSE Memorandum CN-No. 2022-0035).
            (SEP, 26, typhoon_karding_label),
        ),
        # Trading suspended by Super Typhoon Carina (Gaemi)
        # (PSE Memorandum CN-No. 2024-0038).
        2024: (JUL, 24, typhoon_carina_label),
    }

    special_half_day_holidays = {
        # Shortened sessions ahead of Christmas and New Year's Eve.
        2021: (
            # Christmas Eve.
            (DEC, 24, (pause_label, tr("Christmas Eve"))),
            # Last Day of the Year.
            (DEC, 31, (pause_label, tr("Last Day of the Year"))),
        ),
    }
