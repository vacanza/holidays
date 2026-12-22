#!/usr/bin/env python3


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

"""Generate Gregorian dates for Poya days based on the Sinhala lunisolar calendar.

Lunar months run from new moon to new moon and are named after the sidereal sign
(Lahiri ayanamsa) the Sun is in when the month begins. A month that begins and ends
with the Sun in the same sign is an Adhi month and takes the name of the next month.
Adhi Nikini is observed as Adhi Esala followed by Esala (as in 2023).

The Poya day is the day in which the Purnima tithi begins, with days counted from
18:00 Sri Lanka time. This rule was derived from the official 2003-2027 calendars and
gives the official date for 307 of 309 Poya days.

Prerequisites:
    This script requires the `skyfield` library (included in the `dev` dependency group).
    On the first run, Skyfield will automatically download the NASA `de440s.bsp`
    ephemeris file (~32 MB) to the current directory to perform the planetary math.

Run with:

    python -m scripts.calendar.sinhala_generator

Alternatively, run with uv:

    uv run -m scripts.calendar.sinhala_generator

This generates the file `holidays/calendars/sinhala_dates.py`,
whose data can then be copied to `holidays/calendars/sinhala.py`.

References:
    * [R.A.C.R. Rupesinghe, N. de Silva, "Occurrence of the extra full moon day or adhi poya"](http://repository.kln.ac.lk/server/api/core/bitstreams/90201122-cb73-40a4-a9bc-d8e93f93b374/content)
    * [2005-2025 calendars](https://web.archive.org/web/20241120204015/https://documents.gov.lk/en/calendar.php)
    * [Lahiri ayanamsa](https://en.wikipedia.org/wiki/Ayanamsa#Lahiri_ayanamsa)
"""

from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

import numpy as np
from skyfield import almanac
from skyfield.api import Loader
from skyfield.framelib import ecliptic_frame

from .generator import CalendarGenerator

START_YEAR = 1901
END_YEAR = 2100

MONTH_NAMES = (
    "BAK",
    "VESAK",
    "POSON",
    "ESALA",
    "NIKINI",
    "BINARA",
    "VAP",
    "IL",
    "UNDUVAP",
    "DURUTHU",
    "NAWAM",
    "MEDIN",
)

# UTC+05:30, plus 6 hours since the day starts at 18:00.
POYA_DAY_OFFSET = timedelta(hours=11, minutes=30)

PURNIMA_TITHI = 14


def lahiri_ayanamsa(jd_tt):
    # 23°15'00.658" at 1950-01-01 plus general precession.
    t = (jd_tt - 2433282.42346) / 36525.0
    return 23.250182778 + (5029.0966 * t + 1.11113 * t * t) / 3600.0


class _SinhalaLunar:
    def __init__(self) -> None:
        loader = Loader(Path(__file__).parent)
        self.ts = loader.timescale()
        self.eph = loader("de440s.bsp")
        self.earth = self.eph["earth"]
        self.sun = self.eph["sun"]

    def sun_sign(self, t):
        _, lon, _ = self.earth.at(t).observe(self.sun).apparent().frame_latlon(ecliptic_frame)
        return ((lon.degrees - lahiri_ayanamsa(t.tt)) % 360 // 30).astype(int)

    def tithi_changes(self):
        def tithi(t):
            return (almanac.moon_phase(self.eph, t).degrees // 12).astype(int)

        tithi.step_days = 0.25  # type: ignore[attr-defined]

        # Year by year, to avoid running out of memory.
        times, tithis = [], []
        for year in range(START_YEAR - 1, END_YEAR + 2):
            t, v = almanac.find_discrete(self.ts.utc(year), self.ts.utc(year + 1), tithi)
            times.extend(t.tt)
            tithis.extend(v)

        return self.ts.tt_jd(np.array(times)), np.array(tithis)

    def get_poya_days(self) -> list[tuple[date, str, bool]]:
        times, tithis = self.tithi_changes()
        new_moons = times[tithis == 0]
        purnimas = times[tithis == PURNIMA_TITHI]
        purnima_idx = np.searchsorted(purnimas.tt, new_moons.tt)
        signs = self.sun_sign(new_moons)

        poya_days = []
        for i in range(len(new_moons) - 1):
            # The month that begins with the Sun in Pisces (11) is Bak.
            name = MONTH_NAMES[(signs[i] + 1) % 12]
            is_adhi = signs[i] == signs[i + 1]
            dt = (purnimas[purnima_idx[i]].utc_datetime() + POYA_DAY_OFFSET).date()
            poya_days.append((dt, name, is_adhi))

        for i, (dt, name, is_adhi) in enumerate(poya_days):
            if is_adhi and name == "NIKINI":
                poya_days[i - 1] = (poya_days[i - 1][0], "ESALA", True)
                poya_days[i] = (dt, "ESALA", False)

        return poya_days


def generate_data() -> None:
    dates: dict[str, dict[int, list[date]]] = defaultdict(lambda: defaultdict(list))
    for dt, name, is_adhi in _SinhalaLunar().get_poya_days():
        if START_YEAR <= dt.year <= END_YEAR:
            dates[f"ADHI_{name}_POYA" if is_adhi else f"{name}_POYA"][dt.year].append(dt)

    cal_gen = CalendarGenerator("sinhala", "_SinhalaLunar")
    cal_gen.generate(dates)


if __name__ == "__main__":
    generate_data()
