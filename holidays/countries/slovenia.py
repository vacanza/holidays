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

from holidays.calendars.gregorian import (
    JAN,
    FEB,
    APR,
    MAY,
    JUN,
    AUG,
    OCT,
    DEC,
    MON,
    _get_nth_weekday_from,
    _get_nth_weekday_of_month,
    _timedelta,
)
from holidays.constants import PUBLIC, SCHOOL, WORKDAY
from holidays.groups import ChristianHolidays, InternationalHolidays, StaticHolidays
from holidays.helpers import tr
from holidays.holiday_base import HolidayBase


class Slovenia(HolidayBase, ChristianHolidays, InternationalHolidays, StaticHolidays):
    """Slovenia holidays.

    References:
        * <https://en.wikipedia.org/wiki/Public_holidays_in_Slovenia>
        * <https://sl.wikipedia.org/wiki/Državni_prazniki_v_Sloveniji>
        * <https://web.archive.org/web/20250429081020/https://www.uradni-list.si/glasilo-uradni-list-rs/vsebina/1991-01-1091/zakon-o-praznikih-in-dela-prostih-dnevih-v-republiki-sloveniji>
        * <https://web.archive.org/web/20250414154423/https://www.gov.si/teme/drzavni-prazniki-in-dela-prosti-dnevi>
        * [Act on Holidays and Non-Working Days in the Republic of Slovenia (ZPDPD)](https://web.archive.org/web/20261128143239/https://pisrs.si/pregledPredpisa?id=ZAKO865)
        * [ZPDPD-F](https://web.archive.org/web/20261128190630/https://pisrs.si/pregledPredpisa?sop=2024-01-2871)
        * [ZPDPD-G](https://web.archive.org/web/20261128191229/https://pisrs.si/pregledPredpisa?sop=2025-01-0865)
        * [ZPDPD-H](https://web.archive.org/web/20261128145003/https://pisrs.si/pregledPredpisa?sop=2026-01-0459)
        * [ZPDPD-I](https://web.archive.org/web/20261128145028/https://pisrs.si/pregledPredpisa?sop=2026-01-2227)
        * School holidays:
            * [Pravilnik o šolskem koledarju za osnovne šole](https://web.archive.org/web/20230330042030/http://www.pisrs.si/Pis.web/pregledPredpisa?id=PRAV11347)
            * [Šolski koledar za osnovne šole (MVI)](https://web.archive.org/web/20261011163218/https://www.gov.si/teme/solski-koledar-za-osnovne-sole/)
            * [Podrobnejša navodila o šolskem koledarju 2019/2020](https://web.archive.org/web/20220628000630/https://www.gov.si/assets/ministrstva/MIZS/Dokumenti/Osnovna-sola/Solski-koledar/Koledar_OS_prvi_del_2019-20.pdf)
            * [Podrobnejša navodila o šolskem koledarju 2020/2021](https://web.archive.org/web/20240603023229/https://www.gov.si/assets/ministrstva/MIZS/Dokumenti/Osnovna-sola/Solski-koledar/2020_21/podrobnejsa_navodila_solski_koledar_1.pdf)
            * [Podrobnejša navodila o šolskem koledarju 2021/2022 (sprememba)](https://web.archive.org/web/20240330011543/https://www.gov.si/assets/ministrstva/MIZS/Dokumenti/Osnovna-sola/Solski-koledar/2021-22/Koledar_OS_prvi_del_2021_22_sprememba.pdf)
            * [Podrobnejša navodila o šolskem koledarju 2022/2023 (sprememba)](https://web.archive.org/web/20221207172252/https://www.gov.si/assets/ministrstva/MIZS/Dokumenti/Osnovna-sola/Solski-koledar/2022_23/Koledar-_OS_prvi_del_2022_23_sprememba.pdf)
            * [Podrobnejša navodila o šolskem koledarju 2023/2024](https://web.archive.org/web/20250729200029/https://www.gov.si/assets/ministrstva/MVI/Dokumenti/Osnovna-sola/Solski-koledar/2023_24/15267_Podrobnejsa_navodila_2023_2024_20230425_P.pdf)
            * [Podrobnejša navodila o šolskem koledarju 2024/2025](https://web.archive.org/web/20261012163533/https://www.gov.si/assets/ministrstva/MVI/Dokumenti/Osnovna-sola/Solski-koledar/2024_2025/NAVODILA_KOLEDAR_OS_1._del_P.pdf)
            * [Podrobnejša navodila o šolskem koledarju 2025/2026](https://web.archive.org/web/20261012163532/https://www.gov.si/assets/ministrstva/MVI/Dokumenti/Osnovna-sola/Solski-koledar/2025_2026/Navodila_SK_OS_25_26.pdf)
            * [Podrobnejša navodila o šolskem koledarju 2026/2027](https://web.archive.org/web/20260807192043/https://www.gov.si/assets/ministrstva/MVI/Dokumenti/Osnovna-sola/Solski-koledar/2026_2027/Podrobnejsa-navodila-o-solskem-koledarju-za-OS-za-sol-leto-2026-2027.pdf)

    !!! note "School holidays"
        Slovenian school holidays (*šolske počitnice*) are regulated by the Rules on the School
        Calendar for Primary Schools (*Pravilnik o šolskem koledarju za osnovne šole*, Articles
        3, 7, 8, and 18.a) and published annually by the Ministry of Education from 2020 (the
        first full calendar year covered by the 2019 amendments and the ministry's schedules on
        `gov.si`). Public holidays are nationwide; subdivisions are the two school holiday regions
        used for `SCHOOL` holidays, as the one-week Winter Break (*zimske počitnice*) alternates
        annually between `Vzhodna` (Jugovzhodna Slovenija [except the municipalities of Ribnica,
        Sodražica, Loški Potok, Kočevje, Osilnica, and Kostel], Koroška, Podravska, Pomurska,
        Posavska, and Savinjska statistical regions) and `Zahodna` (Gorenjska, Goriška,
        Obalno-kraška, Osrednjeslovenska, Primorsko-notranjska, and Zasavska statistical regions,
        plus the municipalities of Ribnica, Sodražica, Loški Potok, Kočevje, Osilnica, and Kostel).
    """

    country = "SI"
    default_language = "sl"
    subdivisions = (
        "Vzhodna",  # Eastern region.
        "Zahodna",  # Western region.
    )
    subdivisions_aliases = {
        "East": "Vzhodna",
        "Vzhodna Slovenija": "Vzhodna",
        "West": "Zahodna",
        "Zahodna Slovenija": "Zahodna",
    }
    supported_categories = (PUBLIC, SCHOOL, WORKDAY)
    supported_languages = ("en_US", "sl", "uk")
    # Act on Holidays and Non-Working Days in the Republic of Slovenia, 1991-11-21.
    start_year = 1992

    def __init__(self, *args, **kwargs):
        ChristianHolidays.__init__(self)
        InternationalHolidays.__init__(self)
        StaticHolidays.__init__(self, SloveniaStaticHolidays)
        super().__init__(*args, **kwargs)

    def _add_multiday_holiday(
        self, start_date: date, duration_days: int, *, name: str | None = None
    ) -> set[date]:
        """Add a multi-day holiday starting from `start_date` (inclusive)."""
        return super()._add_multiday_holiday(
            _timedelta(start_date, -1), duration_days=duration_days, name=name
        )

    def _populate_public_holidays(self):
        # Work-free national holidays and other work-free days.

        # New Year's Day.
        name = tr("novo leto")
        self._add_new_years_day(name)
        if self._year <= 2012 or self._year >= 2017:
            self._add_new_years_day_two(name)

        # Prešeren's Day, the Slovenian Cultural Holiday.
        self._add_holiday_feb_8(tr("Prešernov dan, slovenski kulturni praznik"))

        # Easter Sunday.
        self._add_easter_sunday(tr("velikonočna nedelja"))

        # Easter Monday.
        self._add_easter_monday(tr("velikonočni ponedeljek"))

        # Day of Uprising Against Occupation.
        self._add_holiday_apr_27(tr("dan upora proti okupatorju"))

        # Labor Day.
        name = tr("praznik dela")
        self._add_labor_day(name)
        self._add_labor_day_two(name)

        # Pentecost.
        self._add_pentecost(tr("binkoštna nedelja"))

        # Statehood Day.
        self._add_holiday_jun_25(tr("dan državnosti"))

        # Assumption Day.
        self._add_assumption_of_mary_day(tr("Marijino vnebovzetje"))

        # Reformation Day.
        self._add_holiday_oct_31(tr("dan reformacije"))

        # Day of Remembrance for the Dead.
        self._add_all_saints_day(tr("dan spomina na mrtve"))

        # Christmas Day.
        self._add_christmas_day(tr("božič"))

        self._add_holiday_dec_26(
            # Independence and Unity Day.
            tr("dan samostojnosti in enotnosti")
            if self._year >= 2005
            # Independence Day.
            else tr("dan samostojnosti")
        )

    def _populate_workday_holidays(self):
        # Not work-free national holidays.

        if self._year >= 2011:
            # Primož Trubar Day.
            self._add_holiday_jun_8(tr("dan Primoža Trubarja"))

        if self._year >= 2027:
            # Triglav Day.
            self._add_holiday_aug_7(tr("dan Triglava"))

        if self._year >= 2006:
            # Name changed by ZPDPD-H of Mar 4, 2026.
            # Name restored by ZPDPD-I of Oct 17, 2026.
            self._add_holiday_aug_17(
                # Annexation of Prekmurje and Unification of Prekmurje Slovenes
                # with the Mother Nation.
                tr("priključitev Prekmurja in združitev prekmurskih Slovencev z matičnim narodom")
                if self._year == 2026
                # Unification of Prekmurje Slovenes with the Mother Nation.
                else tr("združitev prekmurskih Slovencev z matičnim narodom")
            )

            # Name changed by ZPDPD-F of Nov 23, 2024.
            # Name restored by ZPDPD-I of Oct 17, 2026.
            self._add_holiday_sep_15(
                # Integration of Primorska into the Homeland.
                tr("priključitev Primorske k matični domovini")
                if 2025 <= self._year <= 2026
                # Return of Primorska into the Homeland.
                else tr("vrnitev Primorske k matični domovini")
            )

        if self._year >= 2020:
            # Slovenian Sport's Day.
            self._add_holiday_sep_23(tr("dan slovenskega športa"))

        if self._year >= 2015:
            # Sovereignty Day.
            self._add_holiday_oct_25(tr("dan suverenosti"))

        # Established by ZPDPD-G of Apr 23, 2025.
        if self._year >= 2025:
            # Science Day.
            self._add_holiday_nov_10(tr("dan znanosti"))

        if self._year >= 2005:
            # Rudolf Maister Day.
            self._add_holiday_nov_23(tr("dan Rudolfa Maistra"))

    def _populate_school_holidays(self):
        # 2020 is the first full calendar year covered by the 2019 amendments
        # (Uradni list RS, št. 20/19 and 36/19) and the archived MIZŠ/MVI schedules.
        if self.subdiv is None or self._year <= 2019:
            return None

        # New Year Break.
        new_year_break_name = tr("novoletne počitnice")

        # Art. 8(3): Jan 1 → Jan 2 (the tail of the break that started in the previous year).
        self._add_multiday_holiday(date(self._year, JAN, 1), 2, name=new_year_break_name)

        # Art. 8(3): Dec 25 (following Monday when Dec 25 falls on a weekend) → Dec 31.
        dec_25 = date(self._year, DEC, 25)
        new_year_break_start = (
            _get_nth_weekday_from(1, MON, dec_25) if self._is_weekend(dec_25) else dec_25
        )
        self._add_multiday_holiday(
            new_year_break_start,
            (date(self._year, DEC, 31) - new_year_break_start).days + 1,
            name=new_year_break_name,
        )

        # Art. 8(4)-(6) & Art. 18.a(2): One-week Winter Break (Mon-Fri) starting from the 3rd
        # Monday of February (Jan 30 in 2023 due to the FIS Nordic World Ski Championships in
        # Planica), alternating annually between Vzhodna and Zahodna.
        winter_break_start = (
            date(2023, JAN, 30)
            if self._year == 2023
            else _get_nth_weekday_of_month(3, MON, FEB, self._year)
        )
        if (self._year % 2 == 0) == (self._normalized_subdiv == "Vzhodna"):
            winter_break_start = _timedelta(winter_break_start, 7)
        # Winter Break.
        self._add_multiday_holiday(winter_break_start, 5, name=tr("zimske počitnice"))

        # Art. 8(7): Apr 27 → May 2 (May 1 when May 2 falls on a Saturday).
        self._add_multiday_holiday(
            date(self._year, APR, 27),
            5 if self._is_saturday(date(self._year, MAY, 2)) else 6,
            # May Day Break.
            name=tr("prvomajske počitnice"),
        )

        # Art. 3 & Art. 8(8): Jun 26 (following Monday when Jun 26 falls on a weekend) → Aug 31.
        jun_26 = date(self._year, JUN, 26)
        summer_break_start = (
            _get_nth_weekday_from(1, MON, jun_26) if self._is_weekend(jun_26) else jun_26
        )
        self._add_multiday_holiday(
            summer_break_start,
            (date(self._year, AUG, 31) - summer_break_start).days + 1,
            # Summer Break.
            name=tr("poletne počitnice"),
        )

        # Art. 8(2): One-week Autumn Break (Mon-Fri) around Oct 31 and Nov 1 (extended through
        # Nov 8 in 2020 by ministerial decision and through Nov 1 in the 2021/2022 MIZŠ schedule).
        autumn_break_start = _get_nth_weekday_from(-1, MON, date(self._year, OCT, 31))
        autumn_break_length = {
            2020: 14,
            2021: 8,
        }
        self._add_multiday_holiday(
            autumn_break_start,
            autumn_break_length.get(self._year, 5),
            # Autumn Break.
            name=tr("jesenske počitnice"),
        )


class SI(Slovenia):
    pass


class SVN(Slovenia):
    pass


class SloveniaStaticHolidays:
    """Slovenia special holidays."""

    # School-Free Day.
    school_free_day = tr("pouka prost dan")

    special_public_holidays = {
        # Solidarity Day.
        2023: (AUG, 14, tr("dan solidarnosti")),
    }

    # Art. 7(2): Additional school-free days designated by the Minister in the annual
    # instructions. In 2023, Apr 26 was granted only to Zahodna because Feb 8 (Prešeren's Day)
    # fell during Zahodna's winter break.
    special_vzhodna_school_holidays = {
        2020: (JAN, 3, school_free_day),
        2021: (APR, 26, school_free_day),
        2022: (FEB, 7, school_free_day),
        2024: (MAY, 3, school_free_day),
        2025: (JAN, 3, school_free_day),
        2027: (APR, 26, school_free_day),
    }

    special_zahodna_school_holidays = {
        2020: (JAN, 3, school_free_day),
        2021: (APR, 26, school_free_day),
        2022: (FEB, 7, school_free_day),
        2023: (APR, 26, school_free_day),
        2024: (MAY, 3, school_free_day),
        2025: (JAN, 3, school_free_day),
        2027: (APR, 26, school_free_day),
    }
