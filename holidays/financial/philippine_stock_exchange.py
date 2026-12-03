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

from holidays.calendars.gregorian import MAR
from holidays.constants import PUBLIC
from holidays.countries.philippines import Philippines
from holidays.helpers import tr


class PhilippineStockExchange(Philippines):
    """Philippine Stock Exchange (XPHS) holidays.

    The Philippine Stock Exchange is closed on weekdays falling on Philippine
    regular holidays and special (non-working) days. There is no observed
    shift: a holiday falling on a weekend simply produces no closure. The
    EDSA People Power Revolution Anniversary is a special working day, so the
    market stays open on February 25. The exchange has no half-days: a day
    is either a full session or a full closure.

    References:
        * [Proclamation No. 1006/2025](https://archive.org/details/20250903-proc-1006-frm)
        * [Proclamation No. 1427/2026](https://archive.org/details/20260908-proc-1427)
        * [PSE Memorandum CN-No. 2026-0034](https://documents.pse.com.ph/CircularOPSPDF/CN-2026-0034.pdf)
        * [PSE Memorandum CN-No. 2026-0052](https://documents.pse.com.ph/CircularOPSPDF/CN-2026-0052.pdf)
        * [PSE Memorandum CN-No. 2026-0059](https://documents.pse.com.ph/CircularOPSPDF/CN-2026-0059.pdf)
        * [PSE Memorandum CN-No. 2020-0021](https://documents.pse.com.ph/CircularOPSPDF/CN-2020-0021.pdf)
        * [PSE Memorandum CN-No. 2020-0025](https://documents.pse.com.ph/CircularOPSPDF/CN-2020-0025.pdf)
    """

    country = None  # type: ignore[assignment]
    market = "XPHS"
    parent_entity = Philippines
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    start_year = 2020

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        if self._year == 2020:
            # COVID-19 lockdown: trading suspended Tue 17 and Wed 18 Mar 2020
            # (PSE Memoranda CN-No. 2020-0021 and CN-No. 2020-0025).
            # Trading resumed Thu 19 Mar 2020 on shortened hours.
            self._add_holiday(
                # COVID-19 Trading Suspension.
                tr("COVID-19 Trading Suspension"),
                MAR,
                17,
            )
            self._add_holiday(
                # COVID-19 Trading Suspension.
                tr("COVID-19 Trading Suspension"),
                MAR,
                18,
            )

        if self._year > 2026:
            # Eid'l Fitr and Eid'l Adha are only confirmed through 2026.
            # Beyond that the dates are estimates, and the PSE only closes
            # once they are proclaimed, so they are not closures here.
            for dates in (
                self._islamic_calendar.eid_al_fitr_dates(self._year),
                self._islamic_calendar.eid_al_adha_dates(self._year),
            ):
                for dt, _is_estimated in dates:
                    # The Islamic calendar methods return dates spanning
                    # the year boundary; only drop this year's dates, and
                    # only when present (a weekend date was never added).
                    if dt.year == self._year and dt in self:
                        self.pop(dt)


class XPHS(PhilippineStockExchange):
    pass


class PSE(PhilippineStockExchange):
    pass
