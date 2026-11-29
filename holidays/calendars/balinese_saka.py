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

from holidays.calendars.gregorian import MAR, APR

NYEPI = "NYEPI"


class _BalineseSakaLunar:
    """
    Balinese Saka lunar calendar.

    The Balinese saka calendar is one of two calendars used on the Indonesian island
    of Bali. Unlike the 210-day pawukon calendar, it is based on the phases of the Moon,
    and is approximately the same length as the tropical year (solar year, Gregorian year).
    https://en.wikipedia.org/wiki/Balinese_saka_calendar
    """

    NYEPI_DATES = {
        1983: (MAR, 15),
        1984: (MAR, 4),
        1985: (MAR, 22),
        1986: (MAR, 12),
        1987: (MAR, 31),
        1988: (MAR, 19),
        1989: (MAR, 9),
        1990: (MAR, 27),
        1991: (MAR, 17),
        1992: (MAR, 5),
        1993: (MAR, 24),
        1994: (MAR, 12),
        1995: (APR, 1),
        1996: (MAR, 21),
        1997: (APR, 9),
        1998: (MAR, 29),
        1999: (MAR, 18),
        2000: (APR, 4),
        2001: (MAR, 25),
        2002: (APR, 13),
        2003: (APR, 2),
        2004: (MAR, 22),
        2005: (MAR, 11),
        2006: (MAR, 30),
        2007: (MAR, 19),
        2008: (MAR, 7),
        2009: (MAR, 26),
        2010: (MAR, 16),
        2011: (MAR, 5),
        2012: (MAR, 23),
        2013: (MAR, 12),
        2014: (MAR, 31),
        2015: (MAR, 21),
        2016: (MAR, 9),
        2017: (MAR, 28),
        2018: (MAR, 17),
        2019: (MAR, 7),
        2020: (MAR, 25),
        2021: (MAR, 14),
        2022: (MAR, 3),
        2023: (MAR, 22),
        2024: (MAR, 11),
        2025: (MAR, 29),
        2026: (MAR, 19),
        2027: (MAR, 8),
        2028: (MAR, 26),
        2029: (MAR, 15),
        2030: (MAR, 5),
        2031: (MAR, 24),
        2032: (MAR, 12),
        2033: (MAR, 31),
        2034: (MAR, 20),
        2035: (MAR, 10),
        2036: (MAR, 28),
        2037: (MAR, 17),
        2038: (MAR, 6),
        2039: (MAR, 25),
        2040: (MAR, 14),
        2041: (MAR, 3),
        2042: (MAR, 22),
        2043: (MAR, 11),
        2044: (MAR, 29),
        2045: (MAR, 19),
        2046: (MAR, 8),
        2047: (MAR, 27),
        2048: (MAR, 15),
        2049: (MAR, 5),
        2050: (MAR, 24),
        2051: (MAR, 13),
        2052: (MAR, 31),
        2053: (MAR, 20),
        2054: (MAR, 10),
        2055: (MAR, 29),
        2056: (MAR, 17),
        2057: (MAR, 6),
        2058: (MAR, 25),
        2059: (MAR, 15),
        2060: (MAR, 3),
        2061: (MAR, 22),
        2062: (MAR, 11),
        2063: (MAR, 30),
        2064: (MAR, 19),
        2065: (MAR, 8),
        2066: (MAR, 27),
        2067: (MAR, 16),
        2068: (MAR, 5),
        2069: (MAR, 23),
        2070: (MAR, 13),
        2071: (APR, 1),
        2072: (MAR, 20),
        2073: (MAR, 9),
        2074: (MAR, 28),
        2075: (MAR, 18),
        2076: (MAR, 6),
        2077: (MAR, 25),
        2078: (MAR, 14),
        2079: (MAR, 4),
        2080: (MAR, 22),
        2081: (MAR, 11),
        2082: (MAR, 30),
        2083: (MAR, 19),
        2084: (MAR, 8),
        2085: (MAR, 27),
        2086: (MAR, 16),
        2087: (MAR, 5),
        2088: (MAR, 23),
        2089: (MAR, 13),
        2090: (APR, 1),
        2091: (MAR, 21),
        2092: (MAR, 9),
        2093: (MAR, 28),
        2094: (MAR, 18),
        2095: (MAR, 7),
        2096: (MAR, 25),
        2097: (MAR, 14),
        2098: (MAR, 4),
        2099: (MAR, 23),
        2100: (MAR, 12),
    }

    def _get_holiday(self, holiday: str, year: int) -> date | None:
        dt = getattr(self, f"{holiday}_DATES", {}).get(year, ())
        return date(year, *dt) if dt else None

    def nyepi_date(self, year: int) -> date | None:
        """
        Data References:
            * [1983-2025](https://id.wikipedia.org/wiki/Indonesia_dalam_tahun_1983)
            * [2020-2050](https://web.archive.org/web/20240718011857/https://www.balitrips.com/balinese-temples-ceremony)
            * 2051-2100: calculated with `scripts/calendar/balinese_saka_generator.py`
        """
        return self._get_holiday(NYEPI, year)
