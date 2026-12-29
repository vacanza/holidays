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

# mypy: disable-error-code=attr-defined

import warnings
from calendar import isleap
from collections.abc import Iterable
from unittest import TestCase

from holidays.constants import GOVERNMENT, OPTIONAL, PUBLIC
from holidays.countries.india import India
from tests.common import CommonCountryTests


class TestIndia(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        warnings.simplefilter("ignore", category=UserWarning)
        cls.hindu_start_year = 2001
        cls.hindu_end_year = 2035
        cls.hindu_full_range = range(cls.hindu_start_year, cls.hindu_end_year + 1)
        super().setUpClass(India, with_subdiv_categories=True)

    def setUp(self):
        super().setUp()
        warnings.simplefilter("ignore", category=DeprecationWarning)

    def test_subdiv_deprecation(self):
        self.assertDeprecatedSubdivisions("This subdivision is deprecated and will be removed")

    def test_deprecated(self):
        # Deprecated Code, Remapped Code.
        for subdiv1, subdiv2 in (
            ("DD", "DH"),
            ("OR", "OD"),
        ):
            self.assertEqual(
                India(subdiv=subdiv1, years=2023).keys(),
                India(subdiv=subdiv2, years=2023).keys(),
            )

    def test_telangana_2027_telugu_translations(self):
        holidays = India(
            years=2027,
            subdiv="TS",
            categories=GOVERNMENT,
            language="te",
        )
        self.assertEqual(
            holidays["2027-04-05"],
            "\u0c2c\u0c3e\u0c2c\u0c41 \u0c1c\u0c17\u0c4d\u0c1c\u0c40\u0c35\u0c28\u0c4d "
            "\u0c30\u0c3e\u0c2e\u0c4d \u0c1c\u0c2f\u0c02\u0c24\u0c3f",
        )
        self.assertEqual(
            holidays["2027-10-02"],
            "\u0c2e\u0c39\u0c3e\u0c24\u0c4d\u0c2e\u0c3e "
            "\u0c17\u0c3e\u0c02\u0c27\u0c40 \u0c1c\u0c2f\u0c02\u0c24\u0c3f",
        )

    def test_hindu_calendar_out_of_range_warning(self):
        with warnings.catch_warnings():
            warnings.simplefilter("default", UserWarning)
            for year in set(self.full_range) - set(self.hindu_full_range):
                with self.assertWarns(UserWarning):
                    India(years=year)

    def _assertHinduHolidayHelper(  # noqa: N802
        self,
        name: str,
        dts: tuple[str, ...],
        *,
        category: str = PUBLIC,
        hindu_range: Iterable[int] | None = None,
        skip_years: set[int] | None = None,
        subdivs: set[str] | None = None,
    ):
        """Once HinduHolidays properly supports full Hindu calendar range,
        update the following section in your code to the following format:

            name = "Holiday Name"
            self.assertHolidayName(
                name,
                "2020-XX-XX",
                "2021-XX-XX",
                "2022-XX-XX",
                "2023-XX-XX",
                "2024-XX-XX",
                "2025-XX-XX",
            )
            self.assertHolidayName(name, self.full_range)

        Args:
            name: Holiday name to assert.
            dts: Expected holiday dates.
            category: Holiday category to assert against. Currently supports
                PUBLIC (default) and OPTIONAL.
            hindu_range: Year range for Hindu holiday assertions. Can be:
                - None (defaults to self.hindu_full_range)
                - range(2000, 2005)
                - (2002, 2007, 2010)
            skip_years: Years to skip in holiday assertions.
            subdivs: Subdivision codes to assert for. If None, asserts
                national holidays instead.

        """
        effective_range = hindu_range or self.hindu_full_range
        if skip_years:
            effective_range = [y for y in effective_range if y not in skip_years]
        absent_range = set(self.full_range) - set(effective_range)

        category_holidays = {
            OPTIONAL: (self.holidays_optional, self.subdiv_optional_holidays),
            PUBLIC: (self.holidays, self.subdiv_holidays),
        }
        try:
            current_holidays, current_subdiv_holidays = category_holidays[category]
        except KeyError:
            raise ValueError(f"Unsupported category: {category!r}") from None

        if subdivs:
            for subdiv, holidays in current_subdiv_holidays.items():
                if subdiv in subdivs:
                    self.assertHolidayName(name, holidays, dts)
                    self.assertHolidayName(name, holidays, effective_range)
                    self.assertNoHolidayName(name, holidays, absent_range)
                else:
                    self.assertNoHolidayName(name, holidays)
        else:
            if skip_years:
                self.assertNoHolidayName(name, current_holidays, skip_years)
            else:
                self.assertNoHolidayName(
                    name, category_holidays[OPTIONAL if category == PUBLIC else PUBLIC][0]
                )
            self.assertHolidayName(name, current_holidays, dts)
            self.assertHolidayName(name, current_holidays, effective_range)
            self.assertNoHolidayName(name, current_holidays, absent_range)

    # PUBLIC HOLIDAYS.

    def test_republic_day(self):
        name = "Republic Day"
        self.assertHolidayName(name, (f"{year}-01-26" for year in range(1950, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1950))

    def test_dr_b_r_ambedkars_jayanti(self):
        name = "Dr. B. R. Ambedkar's Jayanti"
        self.assertHolidayName(name, (f"{year}-04-14" for year in self.full_range))

    def test_independence_day(self):
        self.assertHolidayName("Independence Day", (f"{year}-08-15" for year in self.full_range))

    def test_gandhi_jayanti(self):
        self.assertHolidayName(
            "Mahatma Gandhi's Jayanti", (f"{year}-10-02" for year in self.full_range)
        )

    # Hindu holidays.

    def test_maha_shivaratri(self):
        name = "Maha Shivaratri"
        skip_years = {
            2003,
            2009,
            2010,
            2013,
            2014,
            2015,
            2016,
            2020,
            2021,
            2023,
            2024,
            2026,
        }
        dts = (
            "2022-03-01",
            "2025-02-26",
        )
        self._assertHinduHolidayHelper(name, dts, skip_years=skip_years)
        # OPTIONAL.
        dts = (
            "2020-02-21",
            "2021-03-11",
            "2023-02-18",
            "2024-03-08",
        )
        self._assertHinduHolidayHelper(
            name, dts, category=OPTIONAL, skip_years=set(self.hindu_full_range) - skip_years
        )
        # SUBDIVS.
        self.assertSubdivApGovernmentHolidayName(name, dts)

    def test_holi(self):
        name = "Holi"
        skip_years = {2002, 2011}
        dts = (
            "2020-03-10",
            "2021-03-29",
            "2022-03-18",
            "2023-03-08",
            "2024-03-25",
            "2025-03-14",
        )
        self._assertHinduHolidayHelper(name, dts, skip_years=skip_years)
        # OPTIONAL.
        dts = (
            "2002-03-29",
            "2011-03-20",
        )
        self._assertHinduHolidayHelper(
            name, dts, category=OPTIONAL, skip_years=set(self.hindu_full_range) - skip_years
        )
        # SUBDIVS.
        self.assertSubdivMhHolidayName(name, "2026-03-03")
        self.assertNoSubdivMhHolidayName(name, "2026-03-04")

    def test_ram_navami(self):
        name = "Ram Navami"
        skip_years = {2002, 2012, 2018, 2022, 2025, 2029}
        self.assertNoHolidayName(name, skip_years)
        self.assertHolidayName(
            name,
            "2020-04-02",
            "2021-04-21",
            "2023-03-30",
            "2024-04-17",
        )
        # OPTIONAL.
        dts = (
            "2002-04-21",
            "2012-04-01",
            "2018-03-25",
            "2022-04-10",
            "2025-04-06",
        )
        self._assertHinduHolidayHelper(
            name, dts, category=OPTIONAL, skip_years=set(self.hindu_full_range) - skip_years
        )

    def test_mahavir_jayanti(self):
        name = "Mahavir Jayanti"
        dts = (
            "2020-04-06",
            "2021-04-25",
            "2022-04-14",
            "2023-04-04",
            "2024-04-21",
            "2025-04-10",
        )
        self._assertHinduHolidayHelper(name, dts)

    def test_buddha_purnima(self):
        name = "Buddha Purnima"
        dts = (
            "2020-05-07",
            "2021-05-26",
            "2022-05-16",
            "2023-05-05",
            "2024-05-23",
            "2025-05-12",
        )
        self._assertHinduHolidayHelper(name, dts)

    def test_janmashtami(self):
        name_vaishnava = "Janmashtami (Vaishnava)"
        name_smarta = "Janmashtami (Smarta)"
        skip_years = {2008, 2017}
        dts = (
            "2020-08-12",
            "2021-08-30",
            "2022-08-19",
            "2023-09-07",
            "2024-08-26",
            "2025-08-16",
        )
        self._assertHinduHolidayHelper(name_vaishnava, dts, skip_years=skip_years)
        # OPTIONAL.
        dts = (
            "2008-08-24",
            "2017-08-15",
        )
        self._assertHinduHolidayHelper(
            name_vaishnava,
            dts,
            category=OPTIONAL,
            skip_years=set(self.hindu_full_range) - skip_years,
        )
        dts = (
            "2007-09-03",
            "2008-08-28",
            "2020-08-11",
            "2021-08-30",
            "2022-08-18",
            "2023-09-06",
            "2025-08-15",
        )
        self._assertHinduHolidayHelper(
            name_smarta,
            dts,
            category=OPTIONAL,
            skip_years=set(self.hindu_full_range) - {2007, 2008, 2020, 2021, 2022, 2023, 2025},
        )

    def test_dussehra(self):
        name = "Dussehra"
        name_vijayadashami = "Vijayadashami"
        dts = (
            "2020-10-25",
            "2021-10-15",
            "2022-10-05",
            "2023-10-24",
            "2024-10-12",
            "2025-10-02",
        )
        self._assertHinduHolidayHelper(name, dts)
        # SUBDIVS.
        self.assertNoHolidayName(name_vijayadashami)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv in {"KL", "WB"}:
                self.assertHolidayName(name_vijayadashami, holidays, dts)
            else:
                self.assertNoHolidayName(name_vijayadashami, holidays)

    def test_diwali(self):
        name = "Diwali (Deepavali)"
        dts = (
            "2020-11-14",
            "2021-11-04",
            "2022-10-24",
            "2023-11-12",
            "2024-10-31",
            "2025-10-20",
        )
        self._assertHinduHolidayHelper(name, dts)

    def test_guru_nanak_jayanti(self):
        name = "Guru Nanak's Jayanti"
        dts = (
            "2020-11-30",
            "2021-11-19",
            "2022-11-08",
            "2023-11-27",
            "2024-11-15",
            "2025-11-05",
        )
        self._assertHinduHolidayHelper(name, dts)

    # Islamic holidays.

    def test_ashura(self):
        name = "Muharram"
        self.assertHolidayName(
            name,
            "2020-08-30",
            "2021-08-19",
            "2022-08-09",
            "2023-07-29",
            "2024-07-17",
            "2025-07-06",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_prophets_birthday(self):
        name = "Milad-un-Nabi"
        self.assertHolidayName(
            name,
            "2020-10-30",
            "2021-10-19",
            "2022-10-09",
            "2023-09-28",
            "2024-09-16",
            "2025-09-05",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_eid_al_fitr(self):
        name = "Id-ul-Fitr"
        self.assertHolidayName(
            name,
            "2020-05-25",
            "2021-05-14",
            "2022-05-03",
            "2023-04-22",
            "2024-04-11",
            "2025-03-31",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_eid_al_adha(self):
        name = "Id-ul-Zuha (Bakrid)"
        self.assertHolidayName(
            name,
            "2020-08-01",
            "2021-07-21",
            "2022-07-10",
            "2023-06-29",
            "2024-06-17",
            "2025-06-07",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)

    # Christian holidays.

    def test_good_friday(self):
        name = "Good Friday"
        self.assertHolidayName(
            name,
            "2020-04-10",
            "2021-04-02",
            "2022-04-15",
            "2023-04-07",
            "2024-03-29",
            "2025-04-18",
        )
        self.assertHolidayName(name, self.full_range)

    def test_christmas(self):
        self.assertHolidayName("Christmas", (f"{year}-12-25" for year in self.full_range))

    # OPTIONAL HOLIDAYS.

    def test_new_years_day(self):
        name = "New Year's Day"
        self.assertNoHolidayName(name)
        self.assertOptionalHolidayName(name, (f"{year}-01-01" for year in self.full_range))
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "MZ":
                self.assertHolidayName(
                    name, holidays, (f"{year}-01-01" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)
        self.assertSubdivMnGovernmentHolidayName(
            name, (f"{year}-01-01" for year in self.full_range)
        )

    # Hindu holidays.

    def test_guru_gobind_singh_birthday(self):
        name = "Guru Gobind Singh's Jayanti"
        skip_years = {2018, 2023, 2026, 2031}
        fixed_years = range(2005, 2012)
        dts = (
            "2020-01-02",
            "2021-01-20",
            "2022-01-09",
            "2022-12-29",
            "2024-01-17",
            "2025-01-06",
            "2025-12-27",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL, skip_years=skip_years)
        self.assertOptionalHolidayName(name, (f"{year}-01-05" for year in fixed_years))
        self.assertOptionalHolidayName(name, "2011-12-31")
        # SUBDIVS.
        self._assertHinduHolidayHelper(name, dts, subdivs={"CH", "PB"}, skip_years=skip_years)

    def test_lohri(self):
        name = "Lohri"
        name_bhogi = "Bhogi"
        dts = (
            "2020-01-14",
            "2021-01-13",
            "2022-01-13",
            "2024-01-13",
        )
        self._assertHinduHolidayHelper(
            name, dts, category=OPTIONAL, hindu_range=(2020, 2021, 2022, 2024)
        )
        # SUBDIVS.
        self.assertSubdivPbOptionalHolidayName(name, dts)
        self.assertSubdivApGovernmentHolidayName(name_bhogi, dts)
        self.assertNoHolidayName(name_bhogi)

    def test_makar_sankranti(self):
        name = "Makar Sankranti"
        name_gj = "Uttarayan"
        dts = (
            "2020-01-15",
            "2021-01-14",
            "2022-01-14",
            "2023-01-14",
            "2024-01-14",
            "2025-01-14",
        )
        # OPTIONAL.
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL)
        # SUBDIVS.
        self.assertSubdivApGovernmentHolidayName(name, dts)
        self.assertSubdivJhGovernmentHolidayName(name, dts)
        self._assertHinduHolidayHelper(name, dts, subdivs={"DH", "KA", "LD", "SK"})
        self._assertHinduHolidayHelper(name_gj, dts, subdivs={"GJ"})

    def test_pongal(self):
        name_pongal = "Pongal"
        name_magh_bihu = "Magh Bihu"
        dts = (
            "2020-01-15",
            "2021-01-14",
            "2022-01-14",
            "2023-01-15",
            "2024-01-15",
            "2025-01-14",
        )
        self._assertHinduHolidayHelper(name_pongal, dts, category=OPTIONAL)
        # SUBDIVS.
        self._assertHinduHolidayHelper(name_pongal, dts, subdivs={"DH", "PY", "TN"})
        self.assertSubdivDhHolidayName(name_pongal, "2026-01-14")
        self.assertSubdivPyHolidayName(name_pongal, "2026-01-15")
        self.assertSubdivTnHolidayName(name_pongal, "2026-01-15")
        dts = (
            "2021-01-14",
            "2022-01-14",
            "2024-01-15",
            "2025-01-14",
        )
        self._assertHinduHolidayHelper(
            name_magh_bihu,
            dts,
            category=OPTIONAL,
            hindu_range=range(2021, self.hindu_end_year + 1),
        )
        # SUBDIVS.
        self._assertHinduHolidayHelper(name_magh_bihu, dts, subdivs={"AS", "DH"})
        self.assertSubdivAsHolidayName(name_magh_bihu, "2023-01-16")
        self.assertSubdivDhHolidayName(name_magh_bihu, "2023-01-14")

    def test_basant_panchami(self):
        name = "Basant Panchami / Shri Panchami"
        dts = (
            "2020-01-29",
            "2021-02-16",
            "2022-02-05",
            "2023-01-26",
            "2024-02-14",
            "2025-02-02",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL, skip_years={2013})
        self.assertOptionalHolidayName("Shri Panchami", "2013-02-14")
        self.assertOptionalHolidayName("Basant Panchami", "2013-02-15")
        self.assertNoHolidayName("Shri Panchami")
        self.assertNoHolidayName("Basant Panchami")
        # SUBDIVS.
        self._assertHinduHolidayHelper("Sir Chottu Ram's Jayanti", dts, subdivs={"HR"})
        self._assertHinduHolidayHelper(
            "Satguru Ram Singh's Jayanti", dts, category=OPTIONAL, subdivs={"PB"}
        )

    def test_guru_ravidas_birthday(self):
        name = "Guru Ravi Das's Jayanti"
        dts = (
            "2020-02-09",
            "2021-02-27",
            "2022-02-16",
            "2023-02-05",
            "2024-02-24",
            "2025-02-12",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL)
        # SUBDIVS.
        self._assertHinduHolidayHelper(name, dts, subdivs={"HP"})

    def test_chhatrapati_shivaji_maharaj_jayanti(self):
        name = "Shivaji's Jayanti"
        name_full = "Chhatrapati Shivaji Maharaj's Jayanti"
        self.assertNoHolidayName(name)
        self.assertNoHolidayName(name_full)
        self.assertOptionalHolidayName(name, (f"{year}-02-19" for year in self.full_range))
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "MH":
                self.assertHolidayName(
                    name_full, holidays, (f"{year}-02-19" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name_full, holidays)

    def test_swami_dayanand_saraswati_jayanti(self):
        name = "Swami Dayanand Saraswati's Jayanti"
        dts = (
            "2020-02-18",
            "2021-03-08",
            "2022-02-26",
            "2023-02-15",
            "2024-03-06",
            "2025-02-23",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL)

    def test_holika_dahan(self):
        name_holika_dahan = "Holika Dahan"
        name_dolyatra = "Dolyatra"
        dts = (
            "2020-03-09",
            "2021-03-28",
            "2022-03-17",
            "2023-03-07",
            "2024-03-24",
            "2025-03-13",
        )
        self._assertHinduHolidayHelper(name_holika_dahan, dts, category=OPTIONAL)
        self._assertHinduHolidayHelper(
            name_dolyatra, dts, category=OPTIONAL, skip_years={2012, 2013, 2014, 2015}
        )
        # SUBDIVS.
        self._assertHinduHolidayHelper(name_holika_dahan, dts, subdivs={"RJ", "UK"})
        self.assertSubdivMnGovernmentHolidayName(name_holika_dahan, dts)
        self.assertSubdivOdGovernmentHolidayName("Dola Purnima", dts)

    def test_gudi_padwa(self):
        name_chaitra_sukladi = "Chaitra Sukladi"
        name_cheti_chand = "Cheti Chand"
        name_gudi_padwa = "Gudi Padwa"
        name_ugadi = "Ugadi"
        dts = (
            "2020-03-25",
            "2021-04-13",
            "2022-04-02",
            "2023-03-22",
            "2024-04-09",
            "2025-03-30",
        )
        self._assertHinduHolidayHelper(name_chaitra_sukladi, dts, category=OPTIONAL)
        self._assertHinduHolidayHelper(name_cheti_chand, dts, category=OPTIONAL)
        self._assertHinduHolidayHelper(name_gudi_padwa, dts, category=OPTIONAL)
        self._assertHinduHolidayHelper(name_ugadi, dts, category=OPTIONAL)
        # SUBDIVS.
        self._assertHinduHolidayHelper(name_chaitra_sukladi, dts, subdivs={"DH"})
        self._assertHinduHolidayHelper(name_cheti_chand, dts, subdivs={"DH", "GJ", "RJ", "UK"})
        self.assertSubdivMpGovernmentHolidayName(name_cheti_chand, dts)
        self._assertHinduHolidayHelper(name_gudi_padwa, dts, subdivs={"DH", "GA", "MH"})
        self.assertSubdivMpGovernmentHolidayName(name_gudi_padwa, dts)
        self._assertHinduHolidayHelper(name_ugadi, dts, subdivs={"DH", "KA"})

    def test_maharshi_kashyap_graha_jayanti(self):
        name = "Maharshi Kashyap and Maharaj Nishad Raj's Graha Jayanti"
        self.assertNoHolidayName(name)
        self.assertSubdivUpOptionalHolidayName(name, (f"{year}-04-05" for year in self.full_range))

    def test_chandrashekhar_jayanti(self):
        name = "Chandrashekhar's Jayanti"
        self.assertNoHolidayName(name)
        self.assertSubdivUpOptionalHolidayName(name, (f"{year}-04-17" for year in self.full_range))

    def test_vaisakhadi(self):
        name_vaisakhadi = "Vaisakhadi"
        name_bohag_bihu = "Bohag Bihu"
        self.assertNoHolidayName(name_vaisakhadi)
        self.assertNoHolidayName(name_bohag_bihu)
        self.assertOptionalHolidayName(
            name_vaisakhadi,
            (f"{year}-04-14" for year in self.full_range if isleap(year)),
            (f"{year}-04-15" for year in self.full_range if not isleap(year)),
        )
        self.assertOptionalHolidayName(
            name_bohag_bihu,
            (f"{year}-04-14" for year in self.full_range if isleap(year)),
            (f"{year}-04-15" for year in self.full_range if not isleap(year)),
        )
        # SUBDIVS.
        for subdiv, holidays in self.subdiv_holidays.items():
            match subdiv:
                case "AR":
                    self.assertHolidayName(
                        name_bohag_bihu,
                        holidays,
                        (f"{year}-04-14" for year in self.full_range if isleap(year)),
                        (f"{year}-04-15" for year in self.full_range if not isleap(year)),
                    )
                case "AS":
                    self.assertHolidayName(
                        name_bohag_bihu,
                        holidays,
                        (f"{year}-04-13" for year in self.full_range if isleap(year)),
                        (f"{year}-04-14" for year in self.full_range),
                        (f"{year}-04-15" for year in self.full_range),
                        (f"{year}-04-16" for year in self.full_range if not isleap(year)),
                    )
                    self.assertNoHolidayName(
                        name_bohag_bihu,
                        holidays,
                        (f"{year}-04-13" for year in self.full_range if not isleap(year)),
                        (f"{year}-04-16" for year in self.full_range if isleap(year)),
                    )
                case _:
                    self.assertNoHolidayName(name_bohag_bihu, holidays)

    def test_vaisakhi(self):
        name = "Vaisakhi"
        dts = (
            "2020-04-13",
            "2021-04-14",
            "2022-04-14",
            "2023-04-14",
            "2024-04-13",
            "2025-04-13",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL)
        # SUBDIVS.
        self._assertHinduHolidayHelper(name, dts, subdivs={"HR", "PB"})
        self._assertHinduHolidayHelper("Baisakhi", dts, subdivs={"JK"})
        self.assertSubdivLaOptionalHolidayName(name, dts)

    def test_maha_visuva_sankranti(self):
        name = "Maha Visuva Sankranti"
        self.assertNoHolidayName(name)
        self.assertSubdivOdGovernmentHolidayName(
            name,
            (f"{year}-04-13" for year in self.full_range if isleap(year)),
            (f"{year}-04-14" for year in self.full_range if not isleap(year)),
        )

    def test_vishu(self):
        name = "Vishu"
        dts = (
            "2020-04-14",
            "2021-04-14",
            "2022-04-15",
            "2023-04-15",
            "2024-04-14",
            "2025-04-14",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL)
        # SUBDIVS.
        self._assertHinduHolidayHelper(name, dts, subdivs={"KL", "PY"})
        dts = (
            "2020-04-15",
            "2021-04-15",
            "2022-04-16",
            "2023-04-16",
            "2024-04-15",
            "2025-04-15",
        )
        self._assertHinduHolidayHelper("Vishu (Day 2)", dts, subdivs={"PY"})

    def test_rabindranath_jayanti(self):
        name = "Guru Rabindranath's Jayanti"
        name_wb = "Rabindranath Tagore's Jayanti"
        self.assertNoHolidayName(name)
        self.assertOptionalHolidayName(
            name,
            (f"{year}-05-08" for year in range(2008, self.end_year) if isleap(year)),
            (f"{year}-05-09" for year in range(2008, self.end_year) if not isleap(year)),
        )
        self.assertNoOptionalHolidayName(name, range(self.start_year, 2008))
        # SUBDIVS.
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "WB":
                self.assertHolidayName(
                    name_wb,
                    holidays,
                    (f"{year}-05-08" for year in range(2008, self.end_year) if isleap(year)),
                    (f"{year}-05-09" for year in range(2008, self.end_year) if not isleap(year)),
                )
            else:
                self.assertNoHolidayName(name_wb, holidays)

    def test_rath_yatra(self):
        name = "Rath Yatra"
        dts = (
            "2020-06-23",
            "2021-07-12",
            "2022-07-01",
            "2023-06-20",
            "2024-07-07",
            "2025-06-27",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL)
        # SUBDIVS.
        self.assertSubdivMnGovernmentHolidayName(name, dts)
        self.assertSubdivJhGovernmentHolidayName(name, dts)
        self.assertSubdivOdGovernmentHolidayName(name, dts)

    def test_raksha_bandhan(self):
        name = "Raksha Bandhan"
        dts = (
            "2020-08-03",
            "2021-08-22",
            "2022-08-11",
            "2023-08-30",
            "2024-08-19",
            "2025-08-09",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL)
        # SUBDIVS.
        self.assertSubdivCgGovernmentHolidayName(name, dts)
        self.assertSubdivHpOptionalWomenHolidayName(name, dts)
        self.assertSubdivMpGovernmentHolidayName(name, dts)
        self._assertHinduHolidayHelper(
            name, dts, subdivs={"DH", "GJ", "HR", "MP", "RJ", "UK", "UP"}
        )

    def test_parsi_new_year_shahenshahi(self):
        name = "Parsi New Year"
        name_subdiv = "Parsi New Year (Shahenshahi)"
        self.assertNoHolidayName(name)
        dts = (
            "1972-08-28",
            "2019-08-17",
            "2020-08-16",
            "2021-08-16",
            "2022-08-16",
            "2023-08-16",
            "2024-08-15",
            "2025-08-15",
        )
        self.assertOptionalHolidayName(name, dts)
        self.assertOptionalHolidayName(name, self.full_range)
        # SUBDIVS.
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv in {"DH", "GJ", "MH"}:
                self.assertHolidayName(name_subdiv, holidays, dts)
                self.assertHolidayName(name_subdiv, holidays, self.full_range)
            else:
                self.assertNoHolidayName(name_subdiv, holidays)

    def test_onam(self):
        name = "Onam"
        dts = (
            "2020-08-31",
            "2021-08-21",
            "2022-09-08",
            "2023-08-29",
            "2024-09-15",
            "2025-09-05",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL)
        # SUBDIVS.
        self._assertHinduHolidayHelper(name, dts, subdivs={"AN", "LD"})

        self._assertHinduHolidayHelper("Onam (Day 2)", dts, subdivs={"KL", "PY"})
        dts = (
            "2020-08-30",
            "2021-08-20",
            "2022-09-07",
            "2023-08-28",
            "2024-09-14",
            "2025-09-04",
        )
        self._assertHinduHolidayHelper("Onam (Day 1)", dts, subdivs={"KL", "PY"})
        dts = (
            "2020-09-01",
            "2021-08-22",
            "2022-09-09",
            "2023-08-30",
            "2024-09-16",
            "2025-09-06",
        )
        self._assertHinduHolidayHelper("Onam (Day 3)", dts, subdivs={"KL"})
        dts = (
            "2020-09-02",
            "2021-08-23",
            "2022-09-10",
            "2023-08-31",
            "2024-09-17",
            "2025-09-07",
        )
        self._assertHinduHolidayHelper("Onam (Day 4)", dts, subdivs={"KL"})

    def test_shri_narayana_guru_jayanti(self):
        name = "Shri Narayana Guru's Jayanti"
        dts = (
            "2013-08-22",
            "2014-09-08",
            "2020-09-02",
            "2021-08-23",
            "2022-09-10",
            "2023-08-31",
            "2024-08-20",
            "2025-09-07",
            "2026-08-28",
            "2027-09-15",
        )
        self._assertHinduHolidayHelper(name, dts, subdivs={"KL"})

    def test_ganesh_chaturthi(self):
        name_common = "Ganesh Chaturthi / Vinayak Chaturthi"
        name_ganesh = "Ganesh Chaturthi"
        name_vinayak = "Vinayak Chaturthi"
        self.assertNoHolidayName(name_ganesh)
        self.assertNoHolidayName(name_vinayak)
        dts_common = (
            "2020-08-22",
            "2021-09-10",
            "2022-08-31",
            "2024-09-07",
            "2025-08-27",
        )
        self._assertHinduHolidayHelper(
            name_common, dts_common, category=OPTIONAL, skip_years={2012, 2023}
        )
        dts_ganesh = (
            "2012-09-19",
            "2023-09-19",
        )
        self.assertOptionalHolidayName(name_ganesh, dts_ganesh)
        dts_vinayak = (
            "2012-08-21",
            "2023-08-20",
        )
        # SUBDIVS.
        self._assertHinduHolidayHelper(name_common, dts_common, subdivs={"DH"})
        self._assertHinduHolidayHelper(
            name_ganesh, dts_common, subdivs={"GA", "KA", "LD", "MH", "PY", "TN"}
        )
        self.assertNoSubdivMhOptionalHolidayName(name_common)
        self.assertNoSubdivMhOptionalHolidayName(name_vinayak)
        self.assertNoSubdivMhHoliday(dts_vinayak)
        self.assertNoSubdivMhOptionalHoliday(dts_vinayak)
        self.assertSubdivApGovernmentHolidayName(name_ganesh, dts_common)
        self.assertSubdivOdGovernmentHolidayName(name_ganesh, dts_common)
        self.assertSubdivTsGovernmentHolidayName(name_ganesh, dts_common)
        dts = (
            "2020-08-23",
            "2021-09-11",
            "2022-09-01",
            "2024-09-08",
            "2025-08-28",
        )
        self._assertHinduHolidayHelper("Ganesh Chaturthi (Day 2)", dts, subdivs={"GA"})

    def test_dussehra_saptami(self):
        name = "Dussehra (Saptami)"
        name_mahasaptami = "Mahasaptami"
        dts = (
            "2020-10-22",
            "2021-10-12",
            "2022-10-02",
            "2023-10-21",
            "2024-10-10",
            "2025-09-29",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL)
        # SUBDIVS.
        self._assertHinduHolidayHelper(name_mahasaptami, dts, subdivs={"TR", "WB"})
        self.assertSubdivBrGovernmentHolidayName(name_mahasaptami, dts)
        self.assertSubdivOdGovernmentHolidayName(name_mahasaptami, dts)

    def test_dussehra_mahashtami(self):
        name = "Dussehra (Mahashtami)"
        name_durgashtami = "Durgashtami"
        name_mahashtami = "Mahashtami"
        dts = (
            "2020-10-23",
            "2021-10-13",
            "2022-10-03",
            "2023-10-22",
            "2024-10-11",
            "2025-09-30",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL)
        # SUBDIVS.
        self._assertHinduHolidayHelper(name_durgashtami, dts, subdivs={"RJ"})
        self._assertHinduHolidayHelper(name_mahashtami, dts, subdivs={"AR", "TR", "WB"})
        self.assertSubdivApGovernmentHolidayName(name_durgashtami, dts)
        self.assertSubdivOdGovernmentHolidayName(name_mahashtami, dts)

    def test_dussehra_mahanavami(self):
        name = "Dussehra (Mahanavami)"
        name_mahavanami = "Mahanavami"
        self._assertHinduHolidayHelper(
            name, "2002-10-14", skip_years=set(self.hindu_full_range) - {2002}
        )
        # OPTIONAL.
        dts = (
            "2020-10-24",
            "2021-10-14",
            "2022-10-04",
            "2023-10-23",
            "2024-10-11",
            "2025-10-01",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL, skip_years={2002})
        # SUBDIVS.
        self._assertHinduHolidayHelper(name_mahavanami, dts, subdivs={"JK", "KL", "WB"})
        self._assertHinduHolidayHelper("Ayudha Puja", dts, subdivs={"PY", "TN"})
        self.assertSubdivOdGovernmentHolidayName(name_mahavanami, dts)

    def test_maharshi_valmiki_jayanti(self):
        name = "Maharshi Valmiki's Jayanti"
        name_ajmodh = "Maharaj Ajmodh Dev's Jayanti"
        name_tekchand_samadhi_utsav = "Sant Guru Tekchand Maharaj Samadhi Utsav"
        dts = (
            "2020-10-31",
            "2021-10-20",
            "2022-10-09",
            "2023-10-28",
            "2024-10-17",
            "2025-10-07",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL)
        # SUBDIVS.
        self.assertNoHolidayName(name_ajmodh)
        self.assertNoHolidayName(name_tekchand_samadhi_utsav)
        self._assertHinduHolidayHelper(name, dts, subdivs={"CH", "HP", "HR", "PB", "UK"})
        self._assertHinduHolidayHelper(name_ajmodh, dts, category=OPTIONAL, subdivs={"CG", "MP"})
        self._assertHinduHolidayHelper(
            name_tekchand_samadhi_utsav, dts, category=OPTIONAL, subdivs={"CG", "MP"}
        )
        self.assertSubdivMpGovernmentHolidayName(name, dts)

    def test_karwa_chouth(self):
        name = "Karaka Chaturthi (Karwa Chouth)"
        dts = (
            "2020-11-04",
            "2021-10-24",
            "2022-10-13",
            "2023-11-01",
            "2024-10-20",
            "2025-10-10",
        )
        self._assertHinduHolidayHelper(
            name, dts, category=OPTIONAL, hindu_range=range(2012, self.hindu_end_year + 1)
        )
        # SUBDIVS.
        self.assertSubdivHpOptionalWomenHolidayName("Karwa Chouth", dts)

    def test_deepavali_south_india(self):
        name = "Deepavali (South India)"
        dts = (
            "2014-10-22",
            "2015-11-10",
            "2016-10-29",
            "2017-10-18",
            "2018-11-06",
        )
        self._assertHinduHolidayHelper(
            name, dts, category=OPTIONAL, hindu_range=range(self.hindu_start_year, 2019)
        )
        # SUBDIVS.
        dts = (
            "2020-11-13",
            "2021-11-03",
            "2022-10-23",
            "2023-11-11",
            "2024-10-30",
            "2025-10-19",
        )
        self.assertSubdivCgOptionalHolidayName(name, dts)
        self.assertSubdivCgOptionalHolidayName(name, self.hindu_full_range)

    def test_naraka_chaturdashi(self):
        name = "Naraka Chaturdashi"
        dts = (
            "2020-11-14",
            "2021-11-04",
            "2022-10-24",
            "2023-11-12",
            "2024-10-31",
            "2025-10-20",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL)

    def test_govardhan_puja(self):
        name = "Govardhan Puja"
        dts = (
            "2020-11-15",
            "2021-11-05",
            "2022-10-25",
            "2023-11-13",
            "2024-11-02",
            "2025-10-22",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL)
        # SUBDIVS.
        self._assertHinduHolidayHelper(name, dts, subdivs={"DH", "MP", "UP", "RJ"})
        self._assertHinduHolidayHelper("Diwali (Bali Pratipada)", dts, subdivs={"MH"})
        self._assertHinduHolidayHelper("Vishwakarma Day", dts, subdivs={"HR", "PB"})
        self.assertSubdivJhGovernmentHolidayName(name, dts)
        self.assertSubdivMpGovernmentHolidayName(name, dts)

    def test_vikram_samvat_new_year(self):
        dts = (
            "2020-11-16",
            "2021-11-05",
            "2022-10-26",
            "2023-11-14",
            "2024-11-02",
            "2025-10-22",
        )
        self._assertHinduHolidayHelper("Vikram Samvat New Year", dts, subdivs={"GJ"})

    def test_bhai_duj(self):
        name = "Bhai Duj"
        dts = (
            "2020-11-16",
            "2021-11-06",
            "2022-10-26",
            "2023-11-14",
            "2024-11-03",
            "2025-10-23",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL)
        # SUBDIVS.
        self._assertHinduHolidayHelper(name, dts, subdivs={"GJ", "UP", "RJ", "WB"})
        self._assertHinduHolidayHelper("Chitragupt's Jayanti", dts, subdivs={"UP"})
        self.assertSubdivHpOptionalWomenHolidayName(name, dts)
        self.assertSubdivJhGovernmentHolidayName(name, dts)

    def test_chhath_puja(self):
        name = "Pratihar Shashthi or Surya Shashthi (Chhath Puja)"
        name_subdiv = "Chhath Puja"
        dts = (
            "2020-11-20",
            "2021-11-10",
            "2022-10-30",
            "2023-11-19",
            "2024-11-07",
            "2025-10-28",
        )
        self._assertHinduHolidayHelper(
            name, dts, category=OPTIONAL, hindu_range=range(2011, self.hindu_end_year + 1)
        )
        # SUBDIVS.
        self._assertHinduHolidayHelper(name, dts, subdivs={"DH"})
        self._assertHinduHolidayHelper(name_subdiv, dts, subdivs={"JH", "WB"})
        self._assertHinduHolidayHelper(name_subdiv, dts, category=OPTIONAL, subdivs={"SK"})
        self.assertSubdivBrGovernmentHolidayName(name_subdiv, dts)
        self.assertSubdivCgGovernmentHolidayName(name_subdiv, dts)

    def test_guru_tegh_bahadurs_martyrdom_day(self):
        name = "Guru Tegh Bahadur's Shaheedi Diwas"
        dts = (
            "2002-12-08",
            "2003-11-28",
        )
        self.assertNoHolidayName(name)
        self.assertOptionalHolidayName(name, dts)
        self.assertOptionalHolidayName(
            name, (f"{year}-11-24" for year in range(2004, self.end_year))
        )
        self.assertNoOptionalHolidayName(name, range(self.start_year, 2002))
        # SUBDIVS.
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv in {"PB", "UK"}:
                self.assertHolidayName(name, holidays, dts)
                self.assertHolidayName(
                    name, holidays, (f"{year}-11-24" for year in range(2004, self.end_year))
                )
            else:
                self.assertNoHolidayName(name, holidays)

    # Islamic holidays.

    def test_ali_birthday(self):
        name = "Hazarat Ali's Birthday"
        self.assertNoHolidayName(name)
        self.assertOptionalHolidayName(
            name,
            "2020-03-09",
            "2021-02-26",
            "2022-02-15",
            "2023-02-05",
            "2024-01-25",
            "2025-01-14",
        )
        self.assertOptionalIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_jumuatul_wida(self):
        name = "Jamat-Ul-Vida"
        self.assertNoHolidayName(name)
        self.assertOptionalHolidayName(
            name,
            "2020-05-22",
            "2021-05-07",
            "2022-04-29",
            "2023-04-21",
            "2024-04-05",
            "2025-03-28",
        )
        self.assertOptionalIslamicNoEstimatedHolidayName(name, self.full_range)

    def test_u_soso_thama_death_anniversary(self):
        name = "U Soso Thama's Death Anniversary"
        self.assertNoHolidayName(name)
        self.assertSubdivMlGovernmentHolidayName(
            name, (f"{year}-12-18" for year in self.full_range)
        )

    def test_christmas_eve(self):
        name = "Christmas Eve"
        name_festival = "Christmas Festival"
        self.assertNoHolidayName(name)
        self.assertNoHolidayName(name_festival)
        self.assertOptionalHolidayName(
            name, (f"{year}-12-24" for year in range(2003, self.end_year))
        )
        self.assertNoOptionalHolidayName(name, range(self.start_year, 2003))
        self.assertSubdivMlGovernmentHolidayName(
            name_festival, (f"{year}-12-24" for year in self.full_range)
        )
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "MZ":
                self.assertHolidayName(
                    name, holidays, (f"{year}-12-24" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_christmas_day_two(self):
        name = "Post Christmas"
        name_festival = "Christmas Festival"
        self.assertNoHolidayName(name)
        self.assertNoHolidayName(name_festival)
        self.assertSubdivMlGovernmentHolidayName(
            name_festival, (f"{year}-12-26" for year in self.full_range)
        )
        self.assertSubdivMnOptionalHolidayName(name, (f"{year}-12-26" for year in self.full_range))
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "MZ":
                self.assertHolidayName(
                    name, holidays, (f"{year}-12-26" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_christmas_day_three(self):
        name = "Post Christmas (Day 3)"
        name_festival = "Christmas Festival"
        self.assertNoHolidayName(name)
        self.assertNoHolidayName(name_festival)
        self.assertSubdivMlGovernmentHolidayName(
            name_festival, (f"{year}-12-27" for year in self.full_range)
        )
        self.assertSubdivMzOptionalHolidayName(name, (f"{year}-12-27" for year in self.full_range))

    def test_christmas_day_four(self):
        name = "Post Christmas (Day 4)"
        self.assertNoHolidayName(name)
        self.assertSubdivMzOptionalHolidayName(name, (f"{year}-12-28" for year in self.full_range))

    def test_u_kiang_nongbah_death_anniversary(self):
        name = "U Kiang Nongbah's Death Anniversary"
        self.assertNoHolidayName(name)
        self.assertSubdivMlGovernmentHolidayName(
            name, (f"{year}-12-30" for year in self.full_range)
        )

    def test_easter_sunday(self):
        name = "Easter Sunday"
        self.assertNoHolidayName(name)
        dts = (
            "2020-04-12",
            "2021-04-04",
            "2022-04-17",
            "2023-04-09",
            "2024-03-31",
            "2025-04-20",
        )
        self.assertOptionalHolidayName(name, dts)
        self.assertOptionalHolidayName(name, range(2007, self.end_year))
        self.assertNoOptionalHolidayName(name, range(self.start_year, 2007))
        # SUBDIVS.
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "KL":
                self.assertHolidayName(name, holidays, dts)
            else:
                self.assertNoHolidayName(name, holidays)

    # SUBDIV PUBLIC HOLIDAYS.

    def test_post_new_year(self):
        name = "Post New Year"
        name_mannam = "Mannam's Jayanti"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            match subdiv:
                case "KL":
                    self.assertHolidayName(
                        name_mannam, holidays, (f"{year}-01-02" for year in self.full_range)
                    )
                case "MZ":
                    self.assertHolidayName(
                        name, holidays, (f"{year}-01-02" for year in self.full_range)
                    )
                case _:
                    self.assertNoHolidayName(name, holidays)
                    self.assertNoHolidayName(name_mannam, holidays)

    def test_savitrabai_phule_jayanti(self):
        name = "Savitribai Phule's Jayanti"
        self.assertNoHolidayName(name)
        self.assertSubdivCgOptionalHolidayName(name, (f"{year}-01-03" for year in self.full_range))

    def test_guru_gokuldas_jayanti(self):
        name = "Maharshi Guru Gokuldas's Jayanti"
        self.assertNoHolidayName(name)
        self.assertSubdivMpOptionalHolidayName(name, (f"{year}-01-06" for year in self.full_range))

    def test_maharaja_gambhir_singh_death_anniversary(self):
        name = "Maharaja Gambhir Singh's Death Anniversary"
        self.assertNoHolidayName(name)
        self.assertSubdivMnGovernmentHolidayName(
            name, (f"{year}-01-09" for year in self.full_range)
        )

    def test_missionary_day(self):
        name = "Missionary Day"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "MZ":
                self.assertHolidayName(
                    name, holidays, (f"{year}-01-11" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_swami_vivekananda_jayanti(self):
        name = "Swami Vivekananda's Jayanti"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "WB":
                self.assertHolidayName(
                    name, holidays, (f"{year}-01-12" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_vassi_uttarayan(self):
        name = "Vassi Uttarayan"
        name_kanuma = "Kanuma"
        dts = (
            "2020-01-16",
            "2021-01-15",
            "2022-01-15",
            "2023-01-15",
            "2024-01-15",
            "2025-01-15",
        )
        # SUBDIVS.
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL, subdivs={"GJ"})
        self._assertHinduHolidayHelper(name_kanuma, dts, category=OPTIONAL, subdivs={"PY", "TS"})
        self.assertSubdivApGovernmentHolidayName(name_kanuma, dts)

    def test_sonam_lochhar(self):
        name = "Sonam Lochhar"
        dts = (
            "2020-01-25",
            "2021-02-12",
            "2022-02-02",
            "2023-01-22",
            "2024-02-10",
            "2025-01-30",
        )
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "SK":
                self.assertHolidayName(name, holidays, dts)
            else:
                self.assertNoHolidayName(name, holidays)

    def test_thiruvalluvar_day(self):
        name = "Thiruvalluvar Day"
        dts = (
            "2020-01-16",
            "2021-01-15",
            "2022-01-15",
            "2023-01-16",
            "2024-01-16",
            "2025-01-15",
            "2026-01-16",
        )
        self._assertHinduHolidayHelper(name, dts, subdivs={"PY", "TN"})

    def test_uzhavar_thirunal(self):
        name = "Uzhavar Thirunal"
        dts = (
            "2020-01-17",
            "2021-01-16",
            "2022-01-16",
            "2023-01-17",
            "2024-01-17",
            "2025-01-16",
            "2026-01-17",
        )
        self._assertHinduHolidayHelper(name, dts, subdivs={"TN"})

    def test_gend_singh_shaheedi_diwas(self):
        name = "Gend Singh's Shaheedi Diwas"
        self.assertNoHolidayName(name)
        self.assertSubdivCgOptionalHolidayName(name, (f"{year}-01-20" for year in self.full_range))

    def test_netaji_subhas_chandra_bose_jayanti(self):
        name = "Netaji Subhas Chandra Bose's Jayanti"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv in {"AS", "TR", "WB"}:
                self.assertHolidayName(
                    name, holidays, (f"{year}-01-23" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)
        self.assertSubdivCgOptionalHolidayName(name, (f"{year}-01-23" for year in self.full_range))
        self.assertSubdivJhGovernmentHolidayName(
            name, (f"{year}-01-23" for year in self.full_range)
        )
        self.assertSubdivOdGovernmentHolidayName(
            name, (f"{year}-01-23" for year in self.full_range)
        )

    def test_maa_shakambhari_jayanti(self):
        name = "Maa Shakambhari's Jayanti"
        name_cherchera = "Cherchera"
        dts = (
            "2020-01-10",
            "2021-01-28",
            "2022-01-17",
            "2023-01-06",
            "2024-01-25",
            "2025-01-13",
        )
        self.assertNoHolidayName(name)
        self.assertNoHolidayName(name_cherchera)
        self.assertSubdivCgGovernmentHolidayName(name, dts)
        self.assertSubdivCgGovernmentHolidayName(name_cherchera, dts)

    def test_feast_of_st_joseph_vaz(self):
        name = "Saint Joseph Vaz's Day"
        self.assertNoHolidayName(name)
        self.assertSubdivGaOptionalHolidayName(name, (f"{year}-01-16" for year in self.full_range))
        self.assertSubdivPyOptionalHolidayName(name, (f"{year}-01-16" for year in self.full_range))

    def test_silpi_divas(self):
        name = "Silpi Divas"
        self.assertNoHolidayName(name)
        self.assertSubdivAsOptionalHolidayName(name, (f"{year}-01-17" for year in self.full_range))

    def test_hemu_kalani_shaheedi_diwas(self):
        name = "Hemu Kalani's Shaheedi Diwas"
        self.assertNoHolidayName(name)
        self.assertSubdivMpOptionalHolidayName(name, (f"{year}-01-21" for year in self.full_range))

    def test_ram_mandir_pran_pratishtha(self):
        name = "Ram Mandir Pran Pratishtha"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "MH":
                self.assertHolidayName(name, holidays, "2024-01-22")
                self.assertNoHolidayName(
                    name, holidays, range(self.start_year, 2024), range(2025, self.end_year)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_karpuri_thakur_jayanti(self):
        name = "Karpuri Thakur's Jayanti"
        self.assertNoHolidayName(name)
        self.assertSubdivBrOptionalHolidayName(name, (f"{year}-01-24" for year in self.full_range))
        self.assertSubdivUpOptionalHolidayName(name, (f"{year}-01-24" for year in self.full_range))

    def test_statehood_day(self):
        name = "Statehood Day"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            match subdiv:
                case "AR":
                    self.assertHolidayName(
                        name, holidays, (f"{year}-02-20" for year in self.full_range)
                    )
                case "HP":
                    self.assertHolidayName(
                        name, holidays, (f"{year}-01-25" for year in self.full_range)
                    )
                case "MZ":
                    self.assertHolidayName(
                        name, holidays, (f"{year}-02-20" for year in range(1987, self.end_year))
                    )
                    self.assertNoHolidayName(name, holidays, range(self.start_year, 1987))
                case _:
                    self.assertNoHolidayName(name, holidays)

    def test_me_dam_me_phi(self):
        name = "Me-Dam-Me-Phi"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "AS":
                self.assertHolidayName(
                    name, holidays, (f"{year}-01-31" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_gaan_ngai(self):
        name = "Gaan-Ngai"
        self.assertNoHolidayName(name)
        dts = (
            "2023-01-04",
            "2024-01-23",
            "2025-01-12",
            "2026-01-01",
            "2027-01-20",
        )
        self.assertSubdivMnGovernmentHolidayName(name, dts)

    def test_lui_ngai_ni(self):
        name = "Lui Ngai Ni"
        self.assertNoHolidayName(name)
        self.assertSubdivMnGovernmentHolidayName(
            name, (f"{year}-02-15" for year in range(1988, self.end_year))
        )
        self.assertNoSubdivMnGovernmentHolidayName(name, range(self.start_year, 1988))

    def test_zomi_namni(self):
        name = "Zomi Namni"
        self.assertNoHolidayName(name)
        self.assertSubdivMzOptionalHolidayName(name, (f"{year}-02-20" for year in self.full_range))

    def test_players_day(self):
        name = "Players' Day"
        self.assertNoHolidayName(name)
        self.assertSubdivMnOptionalHolidayName(name, (f"{year}-02-25" for year in self.full_range))

    def test_gadge_maharaj_jayanti(self):
        name = "Gadge Maharaj's Jayanti"
        self.assertNoHolidayName(name)
        self.assertSubdivRjOptionalHolidayName(name, (f"{year}-02-23" for year in self.full_range))

    def test_akhil_sikkim_kalyan_sangh_foundation_day(self):
        name = "Akhil Sikkim Khas Chettri Bahun Kalyan Sangh's Foundation Day"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "SK":
                self.assertHolidayName(
                    name, holidays, (f"{year}-02-26" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_chapchar_kut(self):
        name = "Chapchar Kut"
        self.assertNoHolidayName(name)
        dts = (
            "1979-03-09",
            "2008-03-14",
            "2010-03-11",
            "2020-03-06",
            "2021-03-05",
            "2022-03-04",
            "2023-03-03",
            "2024-03-01",
            "2025-03-07",
            "2026-03-13",
        )
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "MZ":
                self.assertHolidayName(name, holidays, dts)
                self.assertHolidayName(name, holidays, self.full_range)
            else:
                self.assertNoHolidayName(name, holidays)

    def test_hola_mohalla(self):
        dts = (
            "2020-03-10",
            "2021-03-29",
            "2022-03-18",
            "2023-03-11",
            "2024-03-25",
            "2025-03-14",
        )
        self._assertHinduHolidayHelper("Hola Mohalla", dts, category=OPTIONAL, subdivs={"PB"})

    def test_veerangana_avantibai_shaheedi_diwas(self):
        name = "Veerangana Avantibai's Shaheedi Diwas"
        self.assertNoHolidayName(name)
        self.assertSubdivCgOptionalHolidayName(name, (f"{year}-03-20" for year in self.full_range))
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "MP":
                self.assertHolidayName(
                    name, holidays, (f"{year}-03-20" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_shri_vallabhacharya_jayanti(self):
        dts = (
            "2020-04-18",
            "2021-05-06",
            "2022-04-26",
            "2023-04-16",
            "2024-05-03",
            "2025-04-24",
        )
        self._assertHinduHolidayHelper(
            "Shri Vallabhacharya's Jayanti", dts, category=OPTIONAL, subdivs={"CG", "GJ", "MP"}
        )

    def test_chaitra_navratri(self):
        name = "1st Navratra"
        dts = (
            "2020-03-25",
            "2021-04-13",
            "2022-04-02",
            "2023-03-22",
            "2024-04-09",
            "2025-03-30",
        )
        self._assertHinduHolidayHelper(name, dts, subdivs={"JK"})
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL, subdivs={"LA"})

    def test_nauroz(self):
        name = "Nauroz"
        self.assertNoHolidayName(name)
        dts = (
            "2020-03-20",
            "2021-03-21",
            "2022-03-21",
            "2023-03-21",
            "2024-03-20",
            "2025-03-21",
        )
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv in {"JK", "LA"}:
                self.assertHolidayName(name, holidays, dts)
                self.assertHolidayName(name, holidays, self.full_range)
            else:
                self.assertNoHolidayName(name, holidays)

    def test_shaheedi_diwas(self):
        name = "Shaheed-e-Azam Bhagat Singh, Sukhdev and Rajguru's Shaheedi Diwas"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv in {"HR", "PB"}:
                self.assertHolidayName(
                    name, holidays, (f"{year}-03-23" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_odisha_day(self):
        name = "Utkal Divas"
        self.assertNoHolidayName(name)
        self.assertSubdivOdGovernmentHolidayName(
            name, (f"{year}-04-01" for year in self.full_range)
        )

    def test_babu_jagjivan_ram_jayanti(self):
        name = "Babu Jagjivan Ram's Jayanti"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_government_holidays.items():
            if subdiv in {"AP", "TS"}:
                dates = (
                    f"{year}-04-05"
                    for year in self.full_range
                    if not (subdiv == "TS" and year == 2027)
                )
                self.assertHolidayName(name, holidays, dates)
                if subdiv == "TS":
                    self.assertHolidayName(
                        "Babu Jagjivan Ram's Birthday", holidays, ("2027-04-05",)
                    )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_guru_nabha_das_birthday(self):
        name = "Guru Nabha Dass's Jayanti"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "PB":
                self.assertHolidayName(
                    name, holidays, (f"{year}-04-08" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_kerala_assembly_election_day(self):
        name = "Kerala Assembly Election Day"
        self.assertNoHolidayName(name)

        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "KL":
                self.assertHolidayName(name, holidays, "2026-04-09")
            else:
                self.assertNoHolidayName(name, holidays)

    def test_jyotiba_phule_birthday(self):
        name = "Mahatma Jyotiba Phule's Jayanti"
        self.assertNoHolidayName(name)
        self.assertSubdivMpOptionalHolidayName(name, (f"{year}-04-11" for year in self.full_range))
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "RJ":
                self.assertHolidayName(
                    name, holidays, (f"{year}-04-11" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_easter_monday(self):
        name = "Easter Monday"
        dts = (
            "2020-04-13",
            "2021-04-05",
            "2022-04-18",
            "2023-04-10",
            "2024-04-01",
            "2025-04-21",
        )
        self.assertNoHolidayName(name)
        self.assertSubdivUpOptionalHolidayName(name, dts)
        self.assertSubdivUkOptionalHolidayName(name, self.full_range)
        self.assertSubdivUpOptionalHolidayName(name, self.full_range)

    def test_himachal_day(self):
        name = "Himachal Day"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "HP":
                self.assertHolidayName(
                    name, holidays, (f"{year}-04-15" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_pohela_boishakh(self):
        dts = (
            "2020-04-14",
            "2021-04-15",
            "2022-04-15",
            "2023-04-15",
            "2024-04-14",
            "2025-04-15",
        )
        self._assertHinduHolidayHelper("Pohela Boishakh", dts, subdivs={"TR", "WB"})

    def test_puthandu(self):
        dts = (
            "2020-04-14",
            "2021-04-14",
            "2022-04-14",
            "2023-04-14",
            "2024-04-14",
            "2025-04-14",
        )
        self._assertHinduHolidayHelper("Meshadi (Tamil New Year's Day)", dts, category=OPTIONAL)
        # SUBDIVS.
        self._assertHinduHolidayHelper("Puthandu", dts, subdivs={"PY", "TN"})

    def test_gurudev_kalicharan_brahma_jayanti(self):
        name = "Gurudev Kalicharan Brahma's Jayanti"
        self.assertNoHolidayName(name)
        self.assertSubdivAsOptionalHolidayName(name, (f"{year}-04-18" for year in self.full_range))

    def test_garia_puja(self):
        name = "Garia Puja"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "TR":
                self.assertHolidayName(
                    name,
                    holidays,
                    (f"{year}-04-20" for year in self.full_range if isleap(year)),
                    (f"{year}-04-21" for year in self.full_range if not isleap(year)),
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_sati_sadhani_divas(self):
        name = "Sati Sadhani Divas"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "AS":
                self.assertHolidayName(
                    name,
                    holidays,
                    (f"{year}-04-20" for year in range(2020, self.end_year) if isleap(year)),
                    (f"{year}-04-21" for year in range(2020, self.end_year) if not isleap(year)),
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 2020))
            else:
                self.assertNoHolidayName(name, holidays)
        self.assertSubdivAsOptionalHolidayName(
            name,
            "2018-04-21",
            "2019-04-21",
        )
        self.assertNoSubdivAsOptionalHolidayName(
            name, range(self.start_year, 2018), range(2020, self.end_year)
        )

    def test_khongjom_day(self):
        name = "Khongjom Day"
        self.assertNoHolidayName(name)
        self.assertSubdivMnGovernmentHolidayName(
            name, (f"{year}-04-23" for year in self.full_range)
        )

    def test_maundy_thursday(self):
        name = "Maundy Thursday"
        dts = (
            "2020-04-09",
            "2021-04-01",
            "2022-04-14",
            "2023-04-06",
            "2024-03-28",
            "2025-04-17",
        )
        self.assertNoHolidayName(name)
        self.assertSubdivGaOptionalHolidayName(name, dts)
        self.assertSubdivGaOptionalHolidayName(name, self.full_range)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "KL":
                self.assertHolidayName(name, holidays, dts)
                self.assertHolidayName(name, holidays, self.full_range)
            else:
                self.assertNoHolidayName(name, holidays)

    def test_adi_shankaracharya_jayanti(self):
        dts = (
            "2020-04-28",
            "2021-05-16",
            "2022-05-05",
            "2023-04-25",
            "2024-05-12",
            "2025-05-01",
        )
        self._assertHinduHolidayHelper(
            "Adi Shankaracharya's Jayanti",
            dts,
            category=OPTIONAL,
            subdivs={"CG", "GJ", "KA", "MP"},
        )

    def test_parshuram_jayanti(self):
        name = "Bhagvan Shri Parshuram's Jayanti"
        name_akshay_tritiya = "Akshay Tritiya"
        dts = (
            "2020-04-25",
            "2021-05-14",
            "2022-05-03",
            "2023-04-22",
            "2024-05-10",
            "2025-04-29",
        )
        self._assertHinduHolidayHelper(name, dts, subdivs={"GJ", "HP", "HR", "PB", "RJ"})
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL, subdivs={"CG", "UP"})
        self.assertSubdivMpGovernmentHolidayName(name, dts)
        self._assertHinduHolidayHelper(name_akshay_tritiya, dts, category=OPTIONAL, subdivs={"MP"})
        self._assertHinduHolidayHelper(name_akshay_tritiya, dts, subdivs={"HR"})

    def test_may_day(self):
        name = "May Day"
        name_maharashtra = "Maharashtra Day"
        name_majdoor_divas = "Majdoor Diwas"
        self.assertNoHolidayName(name)
        self.assertNoHolidayName(name_maharashtra)
        self.assertNoHolidayName(name_majdoor_divas)
        for subdiv, holidays in self.subdiv_holidays.items():
            match subdiv:
                case "AS" | "KA" | "KL" | "PY" | "TN" | "WB":
                    self.assertHolidayName(
                        name, holidays, (f"{year}-05-01" for year in self.full_range)
                    )
                case "MH":
                    self.assertHolidayName(
                        name_maharashtra, holidays, (f"{year}-05-01" for year in self.full_range)
                    )
                case _:
                    self.assertNoHolidayName(name, holidays)
                    self.assertNoHolidayName(name_maharashtra, holidays)
                    self.assertNoHolidayName(name_majdoor_divas, holidays)
        self.assertSubdivMnGovernmentHolidayName(
            name, (f"{year}-05-01" for year in self.full_range)
        )
        self.assertSubdivJhGovernmentHolidayName(
            name_majdoor_divas, (f"{year}-05-01" for year in self.full_range)
        )

    def test_kesari_chand_martyrdom_day(self):
        name = "Veer Kesari Chand's Shaheedi Diwas"
        self.assertNoHolidayName(name)
        self.assertSubdivUkOptionalHolidayName(name, (f"{year}-05-03" for year in self.full_range))

    def test_sikkim_state_day(self):
        name = "Sikkim State Day"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "SK":
                self.assertHolidayName(
                    name, holidays, (f"{year}-05-16" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_late_tenzing_norgay_sherpa_jayanti(self):
        name = "Late Tenzing Norgay Sherpa's Jayanti"
        self.assertNoHolidayName(name)
        self.assertSubdivSkOptionalHolidayName(name, (f"{year}-05-29" for year in self.full_range))

    def test_maharana_pratap_jayanti(self):
        name = "Maharana Pratap's Jayanti"
        dts = (
            "2020-05-25",
            "2021-06-13",
            "2022-06-02",
            "2023-05-22",
            "2024-06-09",
            "2025-05-29",
        )
        self._assertHinduHolidayHelper(name, dts, subdivs={"HP", "HR", "RJ"})
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL, subdivs={"CG", "UP"})

    def test_guru_arjun_dev_martyrdom_day(self):
        name = "Guru Arjun Dev's Shaheedi Diwas"
        dts = (
            "2020-05-26",
            "2021-06-14",
            "2022-06-03",
            "2023-05-23",
            "2024-06-10",
            "2025-05-30",
        )
        self._assertHinduHolidayHelper(name, dts, subdivs={"PB"})

    def test_mahesh_navami(self):
        dts = (
            "2020-05-30",
            "2021-06-19",
            "2022-06-09",
            "2023-05-28",
            "2024-06-15",
            "2025-06-04",
        )
        self._assertHinduHolidayHelper(
            "Mahesh Navami", dts, category=OPTIONAL, subdivs={"CG", "MP"}
        )

    def test_nirjala_ekadashi(self):
        dts = (
            "2020-06-02",
            "2021-06-21",
            "2022-06-11",
            "2023-05-30",
            "2024-06-18",
            "2025-06-07",
        )
        self._assertHinduHolidayHelper("Nirjala Ekadashi", dts, category=OPTIONAL, subdivs={"PB"})

    def test_kabir_jayanti(self):
        name = "Sant Kabir's Jayanti"
        dts = (
            "2020-06-05",
            "2021-06-24",
            "2022-06-14",
            "2023-06-04",
            "2024-06-22",
            "2025-06-11",
        )
        self._assertHinduHolidayHelper(name, dts, subdivs={"HP", "HR", "PB"})
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL, subdivs={"CH", "MP"})
        self.assertSubdivCgGovernmentHolidayName(name, dts)

    def test_feast_sacred_heart(self):
        name = "Feast of Sacred Heart of Jesus"
        self.assertNoHolidayName(name)
        self.assertSubdivGaOptionalHolidayName(
            name,
            "2020-06-19",
            "2021-06-11",
            "2022-06-24",
            "2023-06-16",
            "2024-06-07",
            "2025-06-27",
        )
        self.assertSubdivGaOptionalHolidayName(name, self.full_range)

    def test_young_mizo_association_day(self):
        name = "Young Mizo Association's Day"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "MZ":
                self.assertHolidayName(
                    name, holidays, (f"{year}-06-15" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_bishnu_prasad_death_anniversary(self):
        name = "Bishnu Prasad Rabha's Death Anniversary"
        self.assertNoHolidayName(name)
        self.assertSubdivAsOptionalHolidayName(name, (f"{year}-06-20" for year in self.full_range))

    def test_veerangana_durgavati_shaheedi_diwas(self):
        name = "Veerangana Durgavati's Shaheedi Diwas"
        self.assertNoHolidayName(name)
        self.assertSubdivCgOptionalHolidayName(name, (f"{year}-06-24" for year in self.full_range))
        self.assertSubdivMpOptionalHolidayName(name, (f"{year}-06-24" for year in self.full_range))

    def test_remna_ni(self):
        name = "Remna Ni"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "MZ":
                self.assertHolidayName(
                    name, holidays, (f"{year}-06-30" for year in range(1987, self.end_year))
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_hul_diwas(self):
        name = "Hul Diwas"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_government_holidays.items():
            if subdiv == "JH":
                self.assertHolidayName(
                    name, holidays, (f"{year}-06-30" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_bonalu(self):
        name = "Bonalu"
        dts = (
            "2018-08-06",
            "2019-07-29",
            "2020-07-20",
            "2021-08-02",
            "2022-07-25",
            "2023-07-17",
            "2024-07-29",
            "2025-07-21",
            "2026-08-10",
            "2027-08-02",
        )
        self.assertNoHolidayName(name)
        self.assertSubdivTsGovernmentHolidayName(name, dts)

    def test_naag_panchami(self):
        dts = (
            "2020-08-08",
            "2021-08-13",
            "2022-08-02",
            "2023-08-21",
            "2024-08-09",
            "2025-08-13",
        )
        self._assertHinduHolidayHelper(
            "Naag Panchami", dts, category=OPTIONAL, subdivs={"CG", "MP"}
        )

    def test_harchath(self):
        dts = (
            "2020-08-09",
            "2021-08-28",
            "2022-08-17",
            "2023-09-05",
            "2024-08-24",
            "2025-08-14",
        )
        self._assertHinduHolidayHelper("Harchath", dts, category=OPTIONAL, subdivs={"CG"})

    def test_mizo_hmeichhe_insuihkhawm_pawls_day(self):
        name = "Mizo Hmeichhe Insuihkhawm Pawl's Day"
        name_dalai_lama = "The Dalai Lama's Jayanti"
        self.assertNoHolidayName(name)
        self.assertNoHolidayName(name_dalai_lama)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "MZ":
                self.assertHolidayName(
                    name, holidays, (f"{year}-07-06" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)
        self.assertSubdivSkOptionalHolidayName(
            name_dalai_lama, (f"{year}-07-06" for year in self.full_range)
        )

    def test_bhanu_jayanti(self):
        name = "Bhanu's Jayanti"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "SK":
                self.assertHolidayName(
                    name, holidays, (f"{year}-07-13" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_harela(self):
        name = "Harela"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv in ("UK"):
                self.assertHolidayName(
                    name, holidays, (f"{year}-07-16" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_sarathi_diwas(self):
        name = "Sarathi Diwas"
        self.assertNoHolidayName(name)
        self.assertSubdivSkOptionalHolidayName(name, (f"{year}-07-27" for year in self.full_range))

    def test_udham_singh_martyrdom_day(self):
        name = "Shaheed Udham Singh's Shaheedi Diwas"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv in {"HR", "PB"}:
                self.assertHolidayName(
                    name, holidays, (f"{year}-07-31" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_guru_purnima(self):
        dts = (
            "2020-07-05",
            "2021-07-24",
            "2022-07-13",
            "2023-07-03",
            "2024-07-21",
            "2025-07-10",
        )
        self._assertHinduHolidayHelper("Guru Purnima", dts, category=OPTIONAL, subdivs={"MP"})

    def test_u_tirot_sing_death_anniversary(self):
        name = "U Tirot Sing's Death Anniversary"
        self.assertNoHolidayName(name)
        self.assertSubdivMlGovernmentHolidayName(
            name, {f"{year}-07-17" for year in self.full_range}
        )

    def test_hariyali_amavasya(self):
        name_cg = "Hareli"
        name_kl = "Karkadaka Vavu"
        dts = (
            "2020-07-20",
            "2021-08-08",
            "2022-07-28",
            "2023-07-17",
            "2024-08-04",
            "2025-07-24",
        )
        self.assertNoHolidayName(name_cg)
        self.assertSubdivCgGovernmentHolidayName(name_cg, dts)

        dts = (
            "2020-07-20",
            "2021-08-08",
            "2022-07-28",
            "2023-07-17",
            "2024-08-03",
            "2025-07-24",
        )
        self._assertHinduHolidayHelper(name_kl, dts, subdivs={"KL"})

    def test_varalakshmi_vratam(self):
        name = "Varalakshmi Vratam"
        dts = (
            "2020-07-31",
            "2021-08-20",
            "2022-08-12",
            "2023-08-25",
            "2024-08-16",
            "2025-08-08",
        )
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL, subdivs={"KA", "TS"})
        self.assertSubdivApGovernmentHolidayName(name, dts)

    def test_kharchi_puja(self):
        name = "Kharchi Puja"
        dts = (
            "2020-06-28",
            "2021-07-17",
            "2022-07-07",
            "2023-06-26",
            "2024-07-14",
            "2025-07-03",
        )
        self._assertHinduHolidayHelper(name, dts, subdivs={"TR"})

    def test_ker_puja(self):
        name = "Ker Puja"
        dts = (
            "2020-07-14",
            "2021-07-31",
            "2022-07-21",
            "2023-07-11",
            "2024-08-03",
            "2025-07-19",
        )
        self._assertHinduHolidayHelper(name, dts, subdivs={"TR"})

    def test_tulsidas_jayanti(self):
        dts = (
            "2020-07-27",
            "2021-08-15",
            "2022-08-04",
            "2023-08-23",
            "2024-08-11",
            "2025-07-31",
        )
        self._assertHinduHolidayHelper(
            "Tulsidas's Jayanti", dts, category=OPTIONAL, subdivs={"MP"}
        )

    def test_maharaja_bir_bikram_kishore_manikya_bahadur_jayanti(self):
        name = "Maharaja Bir Bikram Kishore Manikya Bahadur's Jayanti"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "TR":
                self.assertHolidayName(
                    name, holidays, (f"{year}-08-19" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_nepali_bhasa_manyata_diwas(self):
        name = "Nepali Bhasa Manyata Diwas"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "SK":
                self.assertHolidayName(
                    name, holidays, (f"{year}-08-20" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_samvatsari_day(self):
        dts = (
            "2020-08-23",
            "2021-09-11",
            "2022-09-01",
            "2023-09-20",
            "2024-09-08",
            "2025-08-28",
        )
        self._assertHinduHolidayHelper("Samvatsari Day", dts, category=OPTIONAL, subdivs={"PB"})

    def test_hartalika_teej(self):
        name = "Hartalika Teej"
        dts = (
            "2020-08-21",
            "2021-09-09",
            "2022-08-30",
            "2023-09-18",
            "2024-09-06",
            "2025-08-26",
        )
        self._assertHinduHolidayHelper(name, dts, subdivs={"SK"})
        self._assertHinduHolidayHelper(name, dts, category=OPTIONAL, subdivs={"BR"})
        self.assertSubdivCgGovernmentHolidayName(name, dts)

    def test_dol_gyaras(self):
        dts = (
            "2020-08-29",
            "2021-09-17",
            "2022-09-06",
            "2023-09-25",
            "2024-09-14",
            "2025-09-03",
        )
        self._assertHinduHolidayHelper("Dol Gyaras", dts, category=OPTIONAL, subdivs={"MP"})
        self._assertHinduHolidayHelper("Karma Puja", dts, subdivs={"JH"})

    def test_indigenous_peoples_day(self):
        name = "International Day of Adivasi Peoples"
        self.assertNoHolidayName(name)
        self.assertSubdivCgGovernmentHolidayName(
            name, (f"{year}-08-09" for year in self.full_range)
        )
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "RJ":
                self.assertHolidayName(
                    name, holidays, (f"{year}-08-09" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_durgadas_rathore_birthday(self):
        name = "Durgadas Rathore's Jayanti"
        self.assertNoHolidayName(name)
        self.assertSubdivMpOptionalHolidayName(name, (f"{year}-08-13" for year in self.full_range))

    def test_puducherry_de_jure_transfer_day(self):
        name = "Puducherry De Jure Transfer Day"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "PY":
                self.assertHolidayName(
                    name, holidays, (f"{year}-08-16" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_ayyankali_jayanti(self):
        name = "Ayyankali's Jayanti"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "KL":
                self.assertHolidayName(
                    name, holidays, (f"{year}-08-28" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_khejarli_martyrdom_day(self):
        name = "Khejarli's Shaheedi Diwas"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "RJ":
                self.assertHolidayName(
                    name, holidays, (f"{year}-09-11" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_shri_narayana_guru_death_anniversary(self):
        name = "Shri Narayana Guru's Death Anniversary"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "KL":
                self.assertHolidayName(
                    name, holidays, (f"{year}-09-21" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_hari_singh_birthday(self):
        name = "Maharaja Hari Singh's Jayanti"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "JK":
                self.assertHolidayName(
                    name, holidays, (f"{year}-09-23" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_haryana_war_heroes_martyrdom_day(self):
        name = "Haryana War Heroes' Shaheedi Diwas"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "HR":
                self.assertHolidayName(
                    name, holidays, (f"{year}-09-23" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_maharaj_agrasen_jayanti(self):
        name = "Maharaj Agrasen's Jayanti"
        name_mera_chaoren_houba = "Mera Chaoren Houba"
        dts = (
            "2020-10-17",
            "2021-10-07",
            "2022-09-26",
            "2023-10-15",
            "2024-10-03",
            "2025-09-22",
        )
        self._assertHinduHolidayHelper(name, dts, subdivs={"HR", "PB", "RJ"})
        self._assertHinduHolidayHelper(
            name, dts, category=OPTIONAL, subdivs={"CH", "MP", "UK", "UP"}
        )
        self.assertNoHolidayName(name_mera_chaoren_houba)
        self.assertSubdivMnGovernmentHolidayName(name_mera_chaoren_houba, dts)

    def test_bathukamma_festival(self):
        dts = (
            "2020-10-16",
            "2021-10-06",
            "2022-09-25",
            "2023-10-14",
            "2024-10-02",
            "2025-09-21",
        )
        self.assertSubdivTsGovernmentHolidayName("Bathukamma", dts)

    def test_ts_2027_government_and_optional_holiday_corrections(self):
        government = India(years=2027, subdiv="TS", categories={"government"})
        optional = India(years=2027, subdiv="TS", categories={"optional"})

        for name, day in (
            ("Sankranti", "2027-01-15"),
            ("Holi", "2027-03-22"),
            ("Ugadi", "2027-04-07"),
            ("Sri Krishna Astami", "2027-08-26"),
            ("Saddula Bathukamma (Durgashtami)", "2027-10-07"),
            ("Shahadat Imam Hussain (R.A) 10th Moharam", "2027-06-16"),
        ):
            self.assertHolidayName(name, government, (day,))

        for name, day in (
            ("Mahavir Jayanti", "2027-04-19"),
            ("Buddha Purnima", "2027-05-20"),
        ):
            self.assertHolidayName(name, optional, (day,))
            self.assertNoHolidayName(name, government)

        self.assertNoHolidayName("Makar Sankranti", optional)
        self.assertNoHolidayName("Ugadi", optional)
        self.assertHolidayName("Basava Jayanthi", optional, ("2027-05-09",))
        self.assertHolidayName(
            "Birthday of Hzt. Syed Mohammed Juvanpuri Mahdi Ma'ud (A.S.)",
            optional,
            ("2027-10-15",),
        )
        self.assertNotIn("2027-03-23", government)

        # PUBLIC remains India's common public-holiday calendar; the Telangana
        # government notification is represented by the GOVERNMENT category.
        public = India(years=2027, subdiv="TS", categories=PUBLIC)
        self.assertHolidayName("Holi", public, ("2027-03-23",))
        self.assertHolidayName("Muharram", public, ("2027-06-16",))
        self.assertHolidayName("Janmashtami (Vaishnava)", public, ("2027-08-25",))
        self.assertHolidayName("Mahavir Jayanti", public, ("2027-04-19",))
        self.assertHolidayName("Buddha Purnima", public, ("2027-05-20",))

        # GOVERNMENT uses Telangana's notified dates; the common PUBLIC dates
        # remain available only when PUBLIC is also selected.
        self.assertHolidayName("Holi", government, ("2027-03-22",))
        self.assertHolidayName(
            "Shahadat Imam Hussain (R.A) 10th Moharam", government, ("2027-06-16",)
        )
        self.assertHolidayName("Sri Krishna Astami", government, ("2027-08-26",))
        self.assertNotIn("2027-03-23", government)
        self.assertNotIn("2027-06-15", government)
        self.assertNotIn("2027-08-25", government)

        # Selecting multiple categories combines their independent calendars.
        combined = India(years=2027, subdiv="TS", categories=(PUBLIC, GOVERNMENT))
        self.assertHolidayName("Holi", combined, ("2027-03-22", "2027-03-23"))

        # Category changes for Telangana must not affect other subdivisions.
        ap_optional = India(years=2027, subdiv="AP", categories=OPTIONAL)
        self.assertHolidayName("Makar Sankranti", ap_optional, ("2027-01-15",))
        self.assertHolidayName("Ugadi", ap_optional, ("2027-04-07",))
        ap_government = India(years=2027, subdiv="AP", categories=GOVERNMENT)
        self.assertHolidayName("Holi", ap_government, ("2027-03-23",))
        self.assertHolidayName("Mahavir Jayanti", ap_government, ("2027-04-19",))
        self.assertHolidayName("Buddha Purnima", ap_government, ("2027-05-20",))

    def test_late_nar_bahadur_bhandari_jayanti(self):
        name = "Late Nar Bahadur Bhandari's Jayanti"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "SK":
                self.assertHolidayName(
                    name, holidays, (f"{year}-10-05" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_accession_day(self):
        name = "Accession Day"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "JK":
                self.assertHolidayName(
                    name, holidays, (f"{year}-10-26" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_sardar_vallabhbhai_patel_jayanti(self):
        name = "Sardar Vallabhbhai Patel's Jayanti"
        name_narendra_dev_jayanti = "Acharya Narendra Dev's Jayanti"
        self.assertNoHolidayName(name)
        self.assertNoHolidayName(name_narendra_dev_jayanti)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "GJ":
                self.assertHolidayName(
                    name, holidays, (f"{year}-10-31" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)
        self.assertSubdivUpOptionalHolidayName(name, (f"{year}-10-31" for year in self.full_range))
        self.assertSubdivUpOptionalHolidayName(
            name_narendra_dev_jayanti, (f"{year}-10-31" for year in self.full_range)
        )

    def test_haryana_foundation_day(self):
        name = "Haryana Day"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "HR":
                self.assertHolidayName(
                    name, holidays, (f"{year}-11-01" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_karnataka_rajyotsava(self):
        name = "Karnataka Rajyotsava"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "KA":
                self.assertHolidayName(
                    name, holidays, (f"{year}-11-01" for year in range(1956, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1956))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_puducherry_liberation_day(self):
        name = "Puducherry Liberation Day"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "PY":
                self.assertHolidayName(
                    name, holidays, (f"{year}-11-01" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_kut(self):
        name = "Kut"
        self.assertNoHolidayName(name)
        self.assertSubdivAsOptionalHolidayName(name, (f"{year}-11-01" for year in self.full_range))
        self.assertSubdivMnGovernmentHolidayName(
            name, (f"{year}-11-01" for year in self.full_range)
        )

    def test_all_souls_day(self):
        name = "All Souls' Day"
        self.assertNoHolidayName(name)
        self.assertSubdivGaOptionalHolidayName(name, (f"{year}-11-02" for year in self.full_range))
        self.assertSubdivMlOptionalHolidayName(name, (f"{year}-11-02" for year in self.full_range))
        self.assertSubdivPyOptionalHolidayName(name, (f"{year}-11-02" for year in self.full_range))

    def test_birsa_munda_jayanti(self):
        name = "Birsa Munda's Jayanti"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "WB":
                self.assertHolidayName(
                    name, holidays, (f"{year}-11-15" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_janjatiya_gaurav_divas(self):
        name = "Janjatiya Gaurav Divas"
        self.assertNoHolidayName(name)
        self.assertSubdivMpGovernmentHolidayName(
            name, (f"{year}-11-15" for year in self.full_range)
        )

    def test_kartar_singh_martyrdom_day(self):
        name = "Kartar Singh Sarabha's Shaheedi Diwas"
        name_uda_devi_shaheedi_diwas = "Veerangana Uda Devi's Shaheedi Diwas"
        self.assertNoHolidayName(name)
        self.assertNoHolidayName(name_uda_devi_shaheedi_diwas)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "PB":
                self.assertHolidayName(
                    name, holidays, (f"{year}-11-16" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)
        self.assertSubdivUpOptionalHolidayName(
            name_uda_devi_shaheedi_diwas, (f"{year}-11-16" for year in self.full_range)
        )

    def test_seng_kut_snem(self):
        name = "Seng Kut Snem"
        name_satya_sai_baba = "Satya Sai Baba of Puttaparthi's Jayanti"
        self.assertNoHolidayName(name)
        self.assertNoHolidayName(name_satya_sai_baba)
        self.assertSubdivMlGovernmentHolidayName(
            name, (f"{year}-11-23" for year in self.full_range)
        )
        self.assertSubdivSkOptionalHolidayName(
            name_satya_sai_baba, (f"{year}-11-23" for year in self.full_range)
        )

    def test_lachit_divas(self):
        name = "Lachit Divas"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "AS":
                self.assertHolidayName(
                    name, holidays, (f"{year}-11-24" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_asom_divas(self):
        name = "Asom Divas"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "AS":
                self.assertHolidayName(
                    name, holidays, (f"{year}-12-02" for year in range(1996, self.end_year))
                )
                self.assertNoHolidayName(name, holidays, range(self.start_year, 1996))
            else:
                self.assertNoHolidayName(name, holidays)

    def test_feast_of_st_francois_xavier(self):
        name = "Saint Francis Xavier's Day"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "GA":
                self.assertHolidayName(
                    name, holidays, (f"{year}-12-03" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_feast_of_immaculate_conception_of_mary(self):
        name = "Feast of Immaculate Conception of Mary"
        self.assertNoHolidayName(name)
        self.assertSubdivGaOptionalHolidayName(name, (f"{year}-12-08" for year in self.full_range))
        self.assertSubdivPyOptionalHolidayName(name, (f"{year}-12-08" for year in self.full_range))

    def test_nupi_lal(self):
        name = "Nupi-Lal"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_government_holidays.items():
            if subdiv == "MN":
                self.assertHolidayName(
                    name, holidays, (f"{year}-12-12" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_goa_liberation_day(self):
        name = "Goa Liberation Day"
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "GA":
                self.assertHolidayName(
                    name, holidays, (f"{year}-12-19" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    # SUBDIV OPTIONAL HOLIDAYS.

    def test_womens_day(self):
        name = "International Women's Day"
        self.assertNoHolidayName(name)
        self.assertSubdivPbOptionalHolidayName(name, (f"{year}-03-08" for year in self.full_range))

    def test_ranjit_singh_death_anniversary(self):
        name = "Maharaja Ranjit Singh's Death Anniversary"
        self.assertNoHolidayName(name)
        self.assertSubdivPbOptionalHolidayName(name, (f"{year}-06-27" for year in self.full_range))

    def test_anant_chaturdashi(self):
        dts = (
            "2020-09-01",
            "2021-09-20",
            "2022-09-09",
            "2023-09-28",
            "2024-09-17",
            "2025-09-06",
        )
        self._assertHinduHolidayHelper(
            "Anant Chaturdashi",
            dts,
            category=OPTIONAL,
            subdivs={"BR", "CG", "KA", "MP", "PB", "RJ", "UK", "UP"},
        )

    def test_vishwakarma_puja(self):
        name = "Vishwakarma Puja"
        dts = (
            "2020-09-16",
            "2021-09-17",
            "2022-09-17",
            "2023-09-17",
            "2024-09-16",
            "2025-09-17",
        )
        self._assertHinduHolidayHelper(name, dts, subdivs={"UK"})
        self._assertHinduHolidayHelper(
            name, dts, category=OPTIONAL, subdivs={"BR", "KA", "KL", "MP", "UP"}
        )

    def test_sarva_pitra_moksha_amavasya(self):
        name_mahalaya = "Mahalaya"
        dts = (
            "2020-09-17",
            "2021-10-06",
            "2022-09-25",
            "2023-10-14",
            "2024-10-02",
            "2025-09-21",
        )
        self._assertHinduHolidayHelper(
            "Sarva Pitra Moksha Amavasya", dts, category=OPTIONAL, subdivs={"CG", "MP"}
        )
        self._assertHinduHolidayHelper(name_mahalaya, dts, subdivs={"WB"})
        self.assertSubdivOdGovernmentHolidayName(name_mahalaya, dts)
        self.assertNoHolidayName(name_mahalaya)

    def test_saragarhi_day(self):
        name = "Saragarhi Day"
        self.assertNoHolidayName(name)
        self.assertSubdivPbOptionalHolidayName(name, (f"{year}-09-12" for year in self.full_range))

    def test_bhagat_singh_birthday(self):
        name = "Bhagat Singh's Jayanti"
        self.assertNoHolidayName(name)
        self.assertSubdivPbOptionalHolidayName(name, (f"{year}-09-28" for year in self.full_range))

    def test_banda_singh_birthday(self):
        name = "Baba Banda Singh Bahadur's Jayanti"
        self.assertNoHolidayName(name)
        self.assertSubdivPbOptionalHolidayName(name, (f"{year}-10-16" for year in self.full_range))

    def test_wangala_festival(self):
        name = "Wangala Festival"
        self.assertNoHolidayName(name)
        dts = (
            "2020-11-13",
            "2021-11-12",
            "2022-11-11",
            "2023-11-10",
            "2024-11-08",
            "2025-11-07",
        )
        self.assertSubdivAsOptionalHolidayName(name, dts)
        self.assertSubdivAsOptionalHolidayName(name, self.full_range)
        self.assertSubdivMlGovernmentHolidayName(name, dts)
        self.assertSubdivMlGovernmentHolidayName(name, self.full_range)

    def test_kali_puja(self):
        dts = (
            "2020-11-14",
            "2021-11-04",
            "2022-10-24",
            "2023-11-12",
            "2024-10-31",
            "2025-10-20",
        )
        self._assertHinduHolidayHelper("Kali Puja", dts, subdivs={"WB"})

    def test_shaheed_veer_narayan_singh_jayanti(self):
        name = "Shaheed Veer Narayan Singh's Shaheedi Diwas"
        self.assertNoHolidayName(name)
        self.assertSubdivCgOptionalHolidayName(name, (f"{year}-12-01" for year in self.full_range))

    def test_indigenous_faith_day(self):
        name = "Indigenous Faith Day"
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "AR":
                self.assertHolidayName(
                    name, holidays, (f"{year}-12-01" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_vishva_divyang_divas(self):
        name = "Vishva Divyang Divas"
        name_rajendra_prasad = "Rajendra Prasad's Jayanti"
        self.assertNoHolidayName(name)
        self.assertNoHolidayName(name_rajendra_prasad)
        self.assertSubdivBrOptionalHolidayName(
            name_rajendra_prasad, (f"{year}-12-03" for year in self.full_range)
        )
        self.assertSubdivMpOptionalHolidayName(name, (f"{year}-12-03" for year in self.full_range))

    def test_shaheedi_divas(self):
        name = "Shaheedi Divas"
        self.assertNoHolidayName(name)
        self.assertSubdivAsOptionalHolidayName(name, (f"{year}-12-10" for year in self.full_range))

    def test_chaudhary_charan_singh_jayanti(self):
        name = "Chaudhary Charan Singh's Jayanti"
        self.assertNoHolidayName(name)
        self.assertSubdivUpOptionalHolidayName(name, (f"{year}-12-23" for year in self.full_range))

    def test_dattatreya_jayanti(self):
        dts = (
            "2020-12-29",
            "2021-12-18",
            "2022-12-07",
            "2023-12-26",
            "2024-12-14",
            "2025-12-04",
        )
        self._assertHinduHolidayHelper(
            "Dattatreya's Jayanti", dts, category=OPTIONAL, subdivs={"CG", "MP"}
        )

    def test_guru_ghasidas_jayanti(self):
        name = "Guru Ghasidas's Jayanti"
        self.assertNoHolidayName(name)
        self.assertSubdivCgGovernmentHolidayName(
            name, (f"{year}-12-18" for year in self.full_range)
        )
        self.assertSubdivMpOptionalHolidayName(name, (f"{year}-12-18" for year in self.full_range))

    def test_udham_singh_jayanti(self):
        name = "Shaheed Udham Singh's Jayanti"
        name_boxing_day = "Boxing Day"
        name_lingri_niki_sii_donyi_polo_yullo = "Lingri Niki Sii Donyi Polo Yullo"
        self.assertNoHolidayName(name)
        self.assertNoHolidayName(name_boxing_day)
        self.assertNoHolidayName(name_lingri_niki_sii_donyi_polo_yullo)
        self.assertSubdivHrOptionalHolidayName(name, (f"{year}-12-26" for year in self.full_range))
        self.assertSubdivApOptionalHolidayName(
            name_boxing_day, (f"{year}-12-26" for year in self.full_range)
        )
        self.assertSubdivTsGovernmentHolidayName(
            name_boxing_day, (f"{year}-12-26" for year in self.full_range if year != 2027)
        )
        self.assertSubdivTsGovernmentHolidayName(
            "Following Day of Christmas (Boxing Day)", ("2027-12-26",)
        )
        self.assertSubdivArOptionalHolidayName(
            name_lingri_niki_sii_donyi_polo_yullo, (f"{year}-12-26" for year in self.full_range)
        )

    def test_jor_mela_fatehgarh_sahib(self):
        name = "Jor Mela Fatehgarh Sahib"
        self.assertNoHolidayName(name)
        self.assertSubdivChOptionalHolidayName(
            name,
            (f"{year}-12-26" for year in self.full_range),
            (f"{year}-12-27" for year in self.full_range),
            (f"{year}-12-28" for year in self.full_range),
        )
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "PB":
                self.assertHolidayName(
                    name, holidays, (f"{year}-12-28" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_first_flag_hoisting(self):
        name = "First Flag Hoisting of Independent India by Netaji Subhas Chandra Bose"
        self.assertNoHolidayName(name)
        self.assertSubdivAnOptionalHolidayName(name, (f"{year}-12-30" for year in self.full_range))

    def test_tamu_lochhar(self):
        name = "Tamu Lochhar"
        dts = (
            "2019-12-31",
            "2020-12-30",
            "2021-12-30",
            "2022-12-30",
            "2023-12-31",
            "2024-12-30",
            "2025-12-30",
        )
        self.assertNoHolidayName(name)
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv in {"SK"}:
                self.assertHolidayName(name, holidays, dts)
            else:
                self.assertNoHolidayName(name, holidays)

    def test_new_years_eve(self):
        name = "New Year's Eve"
        self.assertNoHolidayName(name)
        self.assertSubdivGaOptionalHolidayName(name, (f"{year}-12-31" for year in self.full_range))
        self.assertSubdivMnOptionalHolidayName(name, (f"{year}-12-31" for year in self.full_range))
        for subdiv, holidays in self.subdiv_holidays.items():
            if subdiv == "MZ":
                self.assertHolidayName(
                    name, holidays, (f"{year}-12-31" for year in self.full_range)
                )
            else:
                self.assertNoHolidayName(name, holidays)

    def test_2018_optional(self):
        self.assertOptionalHolidayDatesInYear(
            2018,
            "2018-01-01",
            "2018-01-14",
            "2018-01-22",
            "2018-01-31",
            "2018-02-10",
            "2018-02-19",
            "2018-03-01",
            "2018-03-18",
            "2018-03-25",
            "2018-04-01",
            "2018-04-14",
            "2018-04-15",
            "2018-05-09",
            "2018-06-15",
            "2018-07-14",
            "2018-08-17",
            "2018-08-25",
            "2018-08-26",
            "2018-09-13",
            "2018-10-16",
            "2018-10-17",
            "2018-10-24",
            "2018-10-27",
            "2018-11-06",
            "2018-11-08",
            "2018-11-09",
            "2018-11-13",
            "2018-11-24",
            "2018-12-24",
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2018-01-01", "New Year's Day"),
            (
                "2018-01-02",
                "Cherchera; Maa Shakambhari's Jayanti; Mannam's Jayanti; Post New Year",
            ),
            ("2018-01-03", "Savitribai Phule's Jayanti"),
            ("2018-01-06", "Maharshi Guru Gokuldas's Jayanti"),
            ("2018-01-09", "Maharaja Gambhir Singh's Death Anniversary"),
            ("2018-01-11", "Missionary Day"),
            ("2018-01-12", "Swami Vivekananda's Jayanti"),
            ("2018-01-13", "Bhogi; Lohri"),
            ("2018-01-14", "Magh Bihu; Makar Sankranti; Pongal; Uttarayan"),
            ("2018-01-15", "Kanuma; Thiruvalluvar Day; Vassi Uttarayan"),
            ("2018-01-16", "Saint Joseph Vaz's Day; Uzhavar Thirunal"),
            ("2018-01-17", "Silpi Divas"),
            ("2018-01-18", "Sonam Lochhar"),
            ("2018-01-20", "Gend Singh's Shaheedi Diwas"),
            ("2018-01-21", "Hemu Kalani's Shaheedi Diwas"),
            (
                "2018-01-22",
                "Basant Panchami / Shri Panchami; Satguru Ram Singh's Jayanti; Sir Chottu Ram's "
                "Jayanti",
            ),
            ("2018-01-23", "Netaji Subhas Chandra Bose's Jayanti"),
            ("2018-01-24", "Karpuri Thakur's Jayanti"),
            ("2018-01-25", "Statehood Day"),
            ("2018-01-26", "Republic Day"),
            ("2018-01-31", "Guru Ravi Das's Jayanti; Me-Dam-Me-Phi"),
            ("2018-02-10", "Swami Dayanand Saraswati's Jayanti"),
            ("2018-02-13", "Maha Shivaratri"),
            ("2018-02-15", "Lui Ngai Ni"),
            ("2018-02-19", "Chhatrapati Shivaji Maharaj's Jayanti; Shivaji's Jayanti"),
            ("2018-02-20", "Statehood Day; Zomi Namni"),
            ("2018-02-23", "Gadge Maharaj's Jayanti"),
            ("2018-02-25", "Players' Day"),
            ("2018-02-26", "Akhil Sikkim Khas Chettri Bahun Kalyan Sangh's Foundation Day"),
            ("2018-03-01", "Dola Purnima; Dolyatra; Holika Dahan"),
            ("2018-03-02", "Chapchar Kut; Hola Mohalla; Holi"),
            ("2018-03-08", "International Women's Day"),
            ("2018-03-18", "1st Navratra; Chaitra Sukladi; Cheti Chand; Gudi Padwa; Ugadi"),
            ("2018-03-20", "Bhagvan Meenesh's Jayanti; Veerangana Avantibai's Shaheedi Diwas"),
            ("2018-03-21", "Nauroz"),
            ("2018-03-23", "Shaheed-e-Azam Bhagat Singh, Sukhdev and Rajguru's Shaheedi Diwas"),
            ("2018-03-25", "Ram Navami"),
            ("2018-03-29", "Mahavir Jayanti; Maundy Thursday"),
            ("2018-03-30", "Good Friday; Hatkeshwar's Jayanti"),
            ("2018-03-31", "Hanuman's Jayanti; Holy Saturday"),
            ("2018-04-01", "Easter Sunday; Hazarat Ali's Birthday; Utkal Divas"),
            ("2018-04-02", "Easter Monday"),
            (
                "2018-04-05",
                "Babu Jagjivan Ram's Jayanti; "
                "Maharshi Kashyap and Maharaj Nishad Raj's Graha Jayanti",
            ),
            ("2018-04-08", "Guru Nabha Dass's Jayanti"),
            ("2018-04-11", "Mahatma Jyotiba Phule's Jayanti"),
            ("2018-04-12", "Shri Vallabhacharya's Jayanti"),
            (
                "2018-04-14",
                "Baisakhi; Bohag Bihu; Dr. B. R. Ambedkar's Jayanti; Maha Visuva Sankranti; "
                "Meshadi (Tamil New Year's Day); Puthandu; Shab-I-Miraj (estimated); Vaisakhi; "
                "Vishu",
            ),
            ("2018-04-15", "Bohag Bihu; Himachal Day; Pohela Boishakh; Vaisakhadi; Vishu (Day 2)"),
            ("2018-04-16", "Bohag Bihu"),
            ("2018-04-17", "Chandrashekhar's Jayanti"),
            (
                "2018-04-18",
                "Akshay Tritiya; Bhagvan Shri Parshuram's Jayanti; Gurudev Kalicharan Brahma's "
                "Jayanti",
            ),
            ("2018-04-20", "Adi Shankaracharya's Jayanti"),
            ("2018-04-21", "Garia Puja; Sati Sadhani Divas"),
            ("2018-04-23", "Khongjom Day"),
            ("2018-04-30", "Buddha Purnima"),
            ("2018-05-01", "Maharashtra Day; Majdoor Diwas; May Day"),
            ("2018-05-03", "Veer Kesari Chand's Shaheedi Diwas"),
            ("2018-05-09", "Guru Rabindranath's Jayanti; Rabindranath Tagore's Jayanti"),
            ("2018-05-16", "Sikkim State Day"),
            ("2018-05-29", "Late Tenzing Norgay Sherpa's Jayanti"),
            ("2018-06-08", "Feast of Sacred Heart of Jesus"),
            ("2018-06-15", "Jamat-Ul-Vida; Young Mizo Association's Day"),
            ("2018-06-16", "Id-ul-Fitr; Maharana Pratap's Jayanti"),
            ("2018-06-17", "Guru Arjun Dev's Shaheedi Diwas"),
            ("2018-06-20", "Bishnu Prasad Rabha's Death Anniversary"),
            ("2018-06-21", "Mahesh Navami"),
            ("2018-06-24", "Nirjala Ekadashi; Veerangana Durgavati's Shaheedi Diwas"),
            ("2018-06-27", "Maharaja Ranjit Singh's Death Anniversary"),
            ("2018-06-28", "Sant Kabir's Jayanti"),
            ("2018-06-30", "Hul Diwas; Remna Ni"),
            ("2018-07-06", "Mizo Hmeichhe Insuihkhawm Pawl's Day; The Dalai Lama's Jayanti"),
            ("2018-07-13", "Bhanu's Jayanti"),
            ("2018-07-14", "Rath Yatra"),
            ("2018-07-16", "Harela"),
            ("2018-07-17", "U Tirot Sing's Death Anniversary"),
            ("2018-07-21", "Kharchi Puja"),
            ("2018-07-27", "Guru Purnima; Sarathi Diwas"),
            ("2018-07-31", "Shaheed Udham Singh's Shaheedi Diwas"),
            ("2018-08-04", "Ker Puja"),
            ("2018-08-06", "Bonalu"),
            ("2018-08-09", "International Day of Adivasi Peoples"),
            ("2018-08-11", "Hareli; Karkadaka Vavu"),
            ("2018-08-13", "Durgadas Rathore's Jayanti; Patriot's Day"),
            ("2018-08-15", "Independence Day; Naag Panchami"),
            ("2018-08-16", "Puducherry De Jure Transfer Day"),
            ("2018-08-17", "Parsi New Year; Parsi New Year (Shahenshahi); Tulsidas's Jayanti"),
            ("2018-08-19", "Maharaja Bir Bikram Kishore Manikya Bahadur's Jayanti"),
            ("2018-08-20", "Nepali Bhasa Manyata Diwas"),
            ("2018-08-22", "Id-ul-Zuha (Bakrid)"),
            ("2018-08-24", "Onam (Day 1); Varalakshmi Vratam"),
            ("2018-08-25", "Onam; Onam (Day 2)"),
            ("2018-08-26", "Onam (Day 3); Raksha Bandhan"),
            ("2018-08-27", "Onam (Day 4); Shri Narayana Guru's Jayanti"),
            ("2018-08-28", "Ayyankali's Jayanti"),
            ("2018-08-30", "Eid-e-Ghadeer (estimated)"),
            ("2018-09-01", "Harchath"),
            ("2018-09-03", "Janmashtami (Vaishnava)"),
            ("2018-09-11", "Khejarli's Shaheedi Diwas"),
            ("2018-09-12", "Hartalika Teej; Saragarhi Day"),
            ("2018-09-13", "Ganesh Chaturthi; Ganesh Chaturthi / Vinayak Chaturthi"),
            ("2018-09-14", "Ganesh Chaturthi (Day 2); Samvatsari Day"),
            ("2018-09-17", "Vishwakarma Puja"),
            ("2018-09-20", "Dol Gyaras; Karma Puja"),
            ("2018-09-21", "Muharram; Shri Narayana Guru's Death Anniversary"),
            ("2018-09-23", "Haryana War Heroes' Shaheedi Diwas; Maharaja Hari Singh's Jayanti"),
            ("2018-09-24", "Anant Chaturdashi"),
            ("2018-09-28", "Bhagat Singh's Jayanti"),
            ("2018-10-02", "Mahatma Gandhi's Jayanti"),
            ("2018-10-05", "Late Nar Bahadur Bhandari's Jayanti"),
            ("2018-10-08", "Bathukamma; Mahalaya; Sarva Pitra Moksha Amavasya"),
            ("2018-10-10", "Maharaj Agrasen's Jayanti; Mera Chaoren Houba; Sharad Navratri"),
            ("2018-10-16", "Baba Banda Singh Bahadur's Jayanti; Dussehra (Saptami); Mahasaptami"),
            (
                "2018-10-17",
                "Ayudha Puja; Durgashtami; Dussehra (Mahanavami); Dussehra (Mahashtami); "
                "Mahanavami; Mahashtami",
            ),
            ("2018-10-19", "Dussehra; Vijayadashami"),
            (
                "2018-10-24",
                "Maharaj Ajmodh Dev's Jayanti; Maharshi Valmiki's Jayanti; Sant Guru Tekchand "
                "Maharaj Samadhi Utsav",
            ),
            ("2018-10-26", "Accession Day"),
            ("2018-10-27", "Karaka Chaturthi (Karwa Chouth); Karwa Chouth"),
            ("2018-10-30", "Chehlum (estimated)"),
            ("2018-10-31", "Acharya Narendra Dev's Jayanti; Sardar Vallabhbhai Patel's Jayanti"),
            (
                "2018-11-01",
                "Haryana Day; Karnataka Rajyotsava; Kut; New Punjab Day; "
                "Puducherry Liberation Day",
            ),
            ("2018-11-02", "All Souls' Day"),
            ("2018-11-06", "Deepavali (South India); Kali Puja; Naraka Chaturdashi"),
            ("2018-11-07", "Diwali (Deepavali)"),
            (
                "2018-11-08",
                "Diwali (Bali Pratipada); Govardhan Puja; Vikram Samvat New Year; Vishwakarma Day",
            ),
            ("2018-11-09", "Bhai Duj; Chitragupt's Jayanti; Wangala Festival"),
            ("2018-11-13", "Chhath Puja; Pratihar Shashthi or Surya Shashthi (Chhath Puja)"),
            ("2018-11-15", "Birsa Munda's Jayanti; Janjatiya Gaurav Divas"),
            (
                "2018-11-16",
                "Kartar Singh Sarabha's Shaheedi Diwas; Veerangana Uda Devi's Shaheedi Diwas",
            ),
            ("2018-11-21", "Milad-un-Nabi"),
            ("2018-11-22", "Dev Diwali"),
            (
                "2018-11-23",
                "Guru Nanak's Jayanti; Satya Sai Baba of Puttaparthi's Jayanti; Seng Kut Snem",
            ),
            ("2018-11-24", "Guru Tegh Bahadur's Shaheedi Diwas; Lachit Divas"),
            ("2018-12-01", "Indigenous Faith Day; Shaheed Veer Narayan Singh's Shaheedi Diwas"),
            ("2018-12-02", "Asom Divas"),
            (
                "2018-12-03",
                "Rajendra Prasad's Jayanti; Saint Francis Xavier's Day; Vishva Divyang Divas",
            ),
            ("2018-12-08", "Feast of Immaculate Conception of Mary"),
            ("2018-12-10", "Shaheedi Divas"),
            ("2018-12-12", "Nupi-Lal; Pa Togan Nengminja Sangma's Death Anniversary"),
            ("2018-12-18", "Guru Ghasidas's Jayanti; U Soso Thama's Death Anniversary"),
            ("2018-12-19", "Goa Liberation Day"),
            ("2018-12-22", "Dattatreya's Jayanti"),
            ("2018-12-23", "Chaudhary Charan Singh's Jayanti"),
            ("2018-12-24", "Christmas Eve; Christmas Festival"),
            ("2018-12-25", "Christmas"),
            (
                "2018-12-26",
                "Boxing Day; Christmas Festival; Jor Mela Fatehgarh Sahib; Lingri Niki Sii Donyi "
                "Polo Yullo; Post Christmas; Shaheed Udham Singh's Jayanti",
            ),
            ("2018-12-27", "Christmas Festival; Jor Mela Fatehgarh Sahib; Post Christmas (Day 3)"),
            ("2018-12-28", "Jor Mela Fatehgarh Sahib; Post Christmas (Day 4)"),
            (
                "2018-12-30",
                "First Flag Hoisting of Independent India by Netaji Subhas Chandra Bose; Tamu "
                "Lochhar; U Kiang Nongbah's Death Anniversary",
            ),
            ("2018-12-31", "New Year's Eve"),
        )

    def test_l10n_as(self):
        self.assertLocalizedHolidays(
            "as",
            ("2018-01-01", "নৱবৰ্ষৰ দিন"),
            ("2018-01-02", "ছেৰছেৰা; নৱবৰ্ষৰ পিছৰ দিন; মা শাকম্ভৰী জয়ন্তী; মান্নাম জয়ন্তী"),
            ("2018-01-03", "সাৱিত্ৰীবাই ফুলেৰ জয়ন্তী"),
            ("2018-01-06", "মহৰ্ষি গুৰু গোকুলদাসৰ জয়ন্তী"),
            ("2018-01-09", "মহাৰাজা গম্ভীৰ সিঙৰ মৃত্যু বাৰ্ষিকী"),
            ("2018-01-11", "মিছনেৰী দিৱস"),
            ("2018-01-12", "স্বামী বিবেকানন্দৰ জয়ন্তী"),
            ("2018-01-13", "ভোগী; লোহৰী"),
            ("2018-01-14", "উত্তৰায়ণ; পোংগল; মকৰ সংক্ৰান্তি; মাঘ বিহু"),
            ("2018-01-15", "কনুমা; তিৰুৱল্লুভৰ দিৱস; ৱাসী উত্তৰায়ণ"),
            ("2018-01-16", "উঝাৱৰ তিৰুনাল; ছেইণ্ট জোচেফ ভাজ দিৱস"),
            ("2018-01-17", "শিল্পী দিৱস"),
            ("2018-01-18", "ছোনাম লোছাৰ"),
            ("2018-01-20", "গেণ্ড সিঙৰ শ্বহীদ দিৱস"),
            ("2018-01-21", "হেমু কালানীৰ শ্বহীদ দিৱস"),
            ("2018-01-22", "ছাৰ ছোটু ৰামৰ জয়ন্তী; বসন্ত পঞ্চমী / শ্ৰী পঞ্চমী; সৎগুৰু ৰাম সিঙৰ জয়ন্তী"),
            ("2018-01-23", "নেতাজী সুভাষ চন্দ্ৰ বসুৰ জয়ন্তী"),
            ("2018-01-24", "কৰ্পূৰী ঠাকুৰৰ জয়ন্তী"),
            ("2018-01-25", "ৰাজ্য প্ৰতিষ্ঠা দিৱস"),
            ("2018-01-26", "গণৰাজ্য দিৱস"),
            ("2018-01-31", "গুৰু ৰবিদাসৰ জয়ন্তী; মে-ডাম-মে-ফী"),
            ("2018-02-10", "স্বামী দয়ানন্দ সৰস্বতীৰ জয়ন্তী"),
            ("2018-02-13", "মহা শিৱৰাত্ৰি"),
            ("2018-02-15", "লুই ঙাই নি"),
            ("2018-02-19", "ছত্ৰপতি শিৱাজী মহাৰাজৰ জয়ন্তী; শিৱাজী জয়ন্তী"),
            ("2018-02-20", "জ'মি নামনি; ৰাজ্য প্ৰতিষ্ঠা দিৱস"),
            ("2018-02-23", "গাদগে মহাৰাজৰ জয়ন্তী"),
            ("2018-02-25", "খেলুৱৈ দিৱস"),
            ("2018-02-26", "অখিল ছিকিম খছ ক্ষেত্ৰী বাহুন কল্যাণ সংঘৰ প্ৰতিষ্ঠা দিৱস"),
            ("2018-03-01", "দৌল পূৰ্ণিমা; দৌল যাত্ৰা; হোলিকা দহন"),
            ("2018-03-02", "চাপচাৰ কুট; ফাকুৱা (হোলী); হোলা মহল্লা"),
            ("2018-03-08", "আন্তঃৰাষ্ট্ৰীয় নাৰী দিৱস"),
            ("2018-03-18", "উগাদি; গুড়ি পাডৱা; চেতী চান্দ; চৈত্ৰ শুক্লাদি; প্ৰথম নৱৰাত্ৰি"),
            ("2018-03-20", "বীৰাংগনা অৱন্তীবাইৰ শ্বহীদ দিৱস; ভগৱান মীনেশৰ জয়ন্তী"),
            ("2018-03-21", "নৱৰোজ"),
            ("2018-03-23", "শ্বহীদ-এ-আজম ভগত সিং, সুখদেৱ আৰু ৰাজগুৰুৰ শ্বহীদ দিৱস"),
            ("2018-03-25", "ৰাম নৱমী"),
            ("2018-03-29", "মণ্ডি বৃহস্পতিবাৰ; মহাবীৰ জয়ন্তী"),
            ("2018-03-30", "গুড ফ্ৰাইডে; হাটকেশ্বৰ জয়ন্তী"),
            ("2018-03-31", "পৱিত্ৰ শনিবাৰ; হনুমান জয়ন্তী"),
            ("2018-04-01", "ইষ্টাৰ দেওবাৰ; উৎকল দিৱস; হজৰত আলীৰ জন্মদিন"),
            ("2018-04-02", "ইষ্টাৰ সোমবাৰ"),
            ("2018-04-05", "বাবু জগজীৱন ৰামৰ জয়ন্তী; মহৰ্ষি কশ্যপ আৰু মহাৰাজ নিষাদ ৰাজৰ গ্ৰহ জয়ন্তী"),
            ("2018-04-08", "গুৰু নাভা দাসৰ জয়ন্তী"),
            ("2018-04-11", "মহাত্মা জ্যোতিবা ফুলেৰ জয়ন্তী"),
            ("2018-04-12", "শ্ৰী বল্লভাচাৰ্যৰ জয়ন্তী"),
            (
                "2018-04-14",
                "ড° বি. আৰ. আম্বেদকাৰৰ জয়ন্তী; পুথাণ্ডু; ব'হাগ বিহু; বিষু; বৈশাখী; "
                "মহাবিষুৱ সংক্ৰান্তি; মেষাদি (তামিল নৱবৰ্ষ); শ্বব-ই-মিৰাজ (আনুমানিক)",
            ),
            ("2018-04-15", "পহিলা ব'হাগ; ব'হাগ বিহু; বিষু (দ্বিতীয় দিন); বৈশাখাদি; হিমাচল দিৱস"),
            ("2018-04-16", "ব'হাগ বিহু"),
            ("2018-04-17", "চন্দ্ৰশেখৰৰ জয়ন্তী"),
            ("2018-04-18", "অক্ষয় তৃতীয়া; গুৰুদেৱ কালীচৰণ ব্ৰহ্মৰ জয়ন্তী; ভগৱান শ্ৰী পৰশুৰাম জয়ন্তী"),
            ("2018-04-20", "আদি শংকৰাচাৰ্যৰ জয়ন্তী"),
            ("2018-04-21", "গৰিয়া পূজা; সতী সাধনী দিৱস"),
            ("2018-04-23", "খংজম দিৱস"),
            ("2018-04-30", "বুদ্ধ পূৰ্ণিমা"),
            ("2018-05-01", "মহাৰাষ্ট্ৰ দিৱস; মে' দিৱস; শ্ৰমিক দিৱস"),
            ("2018-05-03", "বীৰ কেশৰী চান্দৰ শ্বহীদ দিৱস"),
            ("2018-05-09", "গুৰু ৰবীন্দ্ৰনাথ জয়ন্তী; ৰবীন্দ্ৰনাথ ঠাকুৰৰ জয়ন্তী"),
            ("2018-05-16", "ছিকিম ৰাজ্য দিৱস"),
            ("2018-05-29", "প্ৰয়াত তেনজিং নৰ্গে শ্বেৰ্পাৰ জয়ন্তী"),
            ("2018-06-08", "যীশুৰ পৱিত্ৰ হৃদয়ৰ উৎসৱ"),
            ("2018-06-15", "জামাত-উল-বিদা; য়ং মিজো এছ'চিয়েচন দিৱস"),
            ("2018-06-16", "ঈদ-উল-ফিটৰ; মহাৰাণা প্ৰতাপৰ জয়ন্তী"),
            ("2018-06-17", "গুৰু অৰ্জুন দেৱৰ শ্বহীদ দিৱস"),
            ("2018-06-20", "বিষ্ণুপ্ৰসাদ ৰাভা দিৱস"),
            ("2018-06-21", "মহেশ নৱমী"),
            ("2018-06-24", "নিৰ্জলা একাদশী; বীৰাংগনা দুৰ্গাৱতীৰ শ্বহীদ দিৱস"),
            ("2018-06-27", "মহাৰাজা ৰঞ্জিত সিঙৰ মৃত্যু বাৰ্ষিকী"),
            ("2018-06-28", "সন্ত কবীৰৰ জয়ন্তী"),
            ("2018-06-30", "হুল দিৱস; ৰেমনা নি"),
            ("2018-07-06", "দালাই লামাৰ জয়ন্তী; মিজো হ্মেইছে ইনছুইখাৱম পাৱল দিৱস"),
            ("2018-07-13", "ভানু জয়ন্তী"),
            ("2018-07-14", "ৰথ যাত্ৰা"),
            ("2018-07-16", "হাৰেলা"),
            ("2018-07-17", "ইউ টিৰট সিঙৰ মৃত্যু বাৰ্ষিকী"),
            ("2018-07-21", "খাৰ্চি পূজা"),
            ("2018-07-27", "গুৰু পূৰ্ণিমা; সাৰথি দিৱস"),
            ("2018-07-31", "শ্বহীদ উধম সিঙৰ শ্বহীদ দিৱস"),
            ("2018-08-04", "কেৰ পূজা"),
            ("2018-08-06", "বোনালু"),
            ("2018-08-09", "আন্তঃৰাষ্ট্ৰীয় খিলঞ্জীয়া দিৱস"),
            ("2018-08-11", "কৰ্কটক ৱাভু; হাৰেলী"),
            ("2018-08-13", "দুৰ্গাদাস ৰাথোৰৰ জয়ন্তী; দেশপ্ৰেমিক দিৱস"),
            ("2018-08-15", "নাগ পঞ্চমী; স্বাধীনতা দিৱস"),
            ("2018-08-16", "পুডুচেৰীৰ আইনী হস্তান্তৰ দিৱস"),
            ("2018-08-17", "তুলসীদাসৰ জয়ন্তী; পাৰ্চী নৱবৰ্ষ; পাৰ্চী নৱবৰ্ষ (শ্বহেনশ্বাহী)"),
            ("2018-08-19", "মহাৰাজা বীৰ বিক্ৰম কিশোৰ মাণিক্য বাহাদুৰৰ জয়ন্তী"),
            ("2018-08-20", "নেপালী ভাষা স্বীকৃতি দিৱস"),
            ("2018-08-22", "ঈদ-উজ-জোহা (বকৰীদ)"),
            ("2018-08-24", "ওণম (প্ৰথম দিন); বৰলক্ষ্মী ব্ৰত"),
            ("2018-08-25", "ওণম; ওণম (দ্বিতীয় দিন)"),
            ("2018-08-26", "ওণম (তৃতীয় দিন); ৰক্ষা বন্ধন"),
            ("2018-08-27", "ওণম (চতুৰ্থ দিন); শ্ৰী নাৰায়ণ গুৰু জয়ন্তী"),
            ("2018-08-28", "আয়ানকালিৰ জয়ন্তী"),
            ("2018-08-30", "ঈদ-এ-গাদীৰ (আনুমানিক)"),
            ("2018-09-01", "হৰছঠ"),
            ("2018-09-03", "জন্মাষ্টমী (বৈষ্ণৱ)"),
            ("2018-09-11", "খেজৰলী শ্বহীদ দিৱস"),
            ("2018-09-12", "সাৰাগড়ী দিৱস; হৰিতালিকা তীজ"),
            ("2018-09-13", "গণেশ চতুৰ্থী; গণেশ চতুৰ্থী / বিনায়ক চতুৰ্থী"),
            ("2018-09-14", "গণেশ চতুৰ্থী (দ্বিতীয় দিন); সংবৎসৰী দিৱস"),
            ("2018-09-17", "বিশ্বকৰ্মা পূজা"),
            ("2018-09-20", "কৰম পূজা; দৌল গ্যাৰস"),
            ("2018-09-21", "মহৰম; শ্ৰী নাৰায়ণ গুৰুৰ মৃত্যু বাৰ্ষিকী"),
            ("2018-09-23", "মহাৰাজা হৰি সিঙৰ জয়ন্তী; হাৰিয়ানাৰ যুদ্ধ বীৰসকলৰ শ্বহীদ দিৱস"),
            ("2018-09-24", "অনন্ত চতুৰ্দশী"),
            ("2018-09-28", "ভগত সিঙৰ জয়ন্তী"),
            ("2018-10-02", "মহাত্মা গান্ধীৰ জয়ন্তী"),
            ("2018-10-05", "প্ৰয়াত নৰ বাহাদুৰ ভাণ্ডাৰীৰ জয়ন্তী"),
            ("2018-10-08", "বথুকাম্মা; মহালয়া; সৰ্ব পিতৃ মোক্ষ অমাৱস্যা"),
            ("2018-10-10", "মহাৰাজ অগ্ৰসেনৰ জয়ন্তী; মেৰা চাওৰেন হৌবা; শৰদ নৱৰাত্ৰি"),
            ("2018-10-16", "দুৰ্গাপূজা (সপ্তমী); বাবা বন্দা সিং বাহাদুৰৰ জয়ন্তী; মহাসপ্তমী"),
            ("2018-10-17", "আয়ুধ পূজা; দুৰ্গাপূজা (মহানৱমী); দুৰ্গাপূজা (মহাষ্টমী); দুৰ্গাষ্টমী; মহানৱমী; মহাষ্টমী"),
            ("2018-10-19", "বিজয়া দশমী"),
            (
                "2018-10-24",
                "মহাৰাজ আজমোধ দেৱৰ জয়ন্তী; মহৰ্ষি বাল্মীকিৰ জয়ন্তী; সন্ত গুৰু টেকচন্দ মহাৰাজ সমাধি উৎসৱ",
            ),
            ("2018-10-26", "চামিলকৰণ দিৱস"),
            ("2018-10-27", "কৰক চতুৰ্থী (কৰৱা চৌথ); কৰৱা চৌথ"),
            ("2018-10-30", "চেহলুম (আনুমানিক)"),
            ("2018-10-31", "আচাৰ্য নৰেন্দ্ৰ দেৱৰ জয়ন্তী; চৰ্দাৰ বল্লভভাই পেটেলৰ জয়ন্তী"),
            ("2018-11-01", "কুট; কৰ্ণাটক ৰাজ্যোৎসৱ; নতুন পঞ্জাব দিৱস; পুডুচেৰী মুক্তি দিৱস; হাৰিয়ানা দিৱস"),
            ("2018-11-02", "অল ছউলছ ডে"),
            ("2018-11-06", "কালী পূজা; দীপাৱলী (দক্ষিণ ভাৰত); নৰক চতুৰ্দশী"),
            ("2018-11-07", "দীপাৱলী"),
            ("2018-11-08", "গোৱৰ্ধন পূজা; দীপাৱলী (বলি প্ৰতিপদা); বিক্ৰম সংবৎ নৱবৰ্ষ; বিশ্বকৰ্মা দিৱস"),
            ("2018-11-09", "চিত্ৰগুপ্ত জয়ন্তী; ভাতৃ-দ্বিতীয়া; ৱাংগালা উৎসৱ"),
            ("2018-11-13", "ছট পূজা; প্ৰতিহাৰ ষষ্ঠী বা সূৰ্য ষষ্ঠী (ছট পূজা)"),
            ("2018-11-15", "জনজাতীয় গৌৰৱ দিৱস; বিৰছা মুণ্ডাৰ জয়ন্তী"),
            ("2018-11-16", "কৰতাৰ সিং সৰাভাৰ শ্বহীদ দিৱস; বীৰাংগনা উদা দেৱীৰ শ্বহীদ দিৱস"),
            ("2018-11-21", "মিলাদ-উন-নবী"),
            ("2018-11-22", "দেৱ দীপাৱলী"),
            ("2018-11-23", "গুৰু নানক জয়ন্তী; চেং কুট স্নেম; পুট্টাপৰ্থীৰ সত্য সাই বাবাৰ জয়ন্তী"),
            ("2018-11-24", "গুৰু তেগ বাহাদুৰৰ শ্বহীদ দিৱস; লাচিত দিৱস"),
            ("2018-12-01", "খিলঞ্জীয়া বিশ্বাস দিৱস; শ্বহীদ বীৰ নাৰায়ণ সিঙৰ শ্বহীদ দিৱস"),
            ("2018-12-02", "অসম দিৱস"),
            ("2018-12-03", "ছেইণ্ট ফ্ৰান্সিছ জেভিয়াৰ দিৱস; বিশ্ব দিব্যাংগ দিৱস; ৰাজেন্দ্ৰ প্ৰসাদৰ জয়ন্তী"),
            ("2018-12-08", "মেৰীৰ নিষ্কলংক গৰ্ভধাৰণ উৎসৱ"),
            ("2018-12-10", "শ্বহীদ দিৱস"),
            ("2018-12-12", "নুপি-লাল; পা টগান নেংমিনজা চাংমাৰ মৃত্যু বাৰ্ষিকী"),
            ("2018-12-18", "ইউ ছ'ছ' থামাৰ মৃত্যু বাৰ্ষিকী; গুৰু ঘাছিদাসৰ জয়ন্তী"),
            ("2018-12-19", "গোৱা মুক্তি দিৱস"),
            ("2018-12-22", "দত্তাত্ৰেয় জয়ন্তী"),
            ("2018-12-23", "চৌধুৰী চৰণ সিঙৰ জয়ন্তী"),
            ("2018-12-24", "বৰদিনৰ আগদিন; বৰদিনৰ উৎসৱ"),
            ("2018-12-25", "বৰদিন"),
            (
                "2018-12-26",
                "জোৰ মেলা ফতেহগড় চাহিব; বক্সিং ডে; বৰদিনৰ উৎসৱ; বৰদিনৰ পিছৰ দিন; "
                "লিংগ্ৰি নিকি ছি ডনি প'ল' য়ুল্ল'; শ্বহীদ উধম সিঙৰ জয়ন্তী",
            ),
            ("2018-12-27", "জোৰ মেলা ফতেহগড় চাহিব; বৰদিনৰ উৎসৱ; বৰদিনৰ পিছৰ দিন (তৃতীয় দিন)"),
            ("2018-12-28", "জোৰ মেলা ফতেহগড় চাহিব; বৰদিনৰ পিছৰ দিন (চতুৰ্থ দিন)"),
            (
                "2018-12-30",
                "ইউ কিয়াং নংবাহৰ মৃত্যু বাৰ্ষিকী; তামু লোছাৰ; "
                "নেতাজী সুভাষ চন্দ্ৰ বসুৰ দ্বাৰা স্বাধীন ভাৰতৰ প্ৰথম পতাকা উত্তোলন",
            ),
            ("2018-12-31", "বৰ্ষশেষৰ দিন"),
        )

    def test_l10n_bn(self):
        self.assertLocalizedHolidays(
            "bn",
            ("2018-01-01", "নববর্ষের দিন"),
            ("2018-01-02", "ছেরছেরা; নববর্ষ-পরবর্তী দিন; মা শাকম্ভরী জয়ন্তী; মান্নামের জন্মজয়ন্তী"),
            ("2018-01-03", "সাবিত্রীবাই ফুলে জয়ন্তী"),
            ("2018-01-06", "মহর্ষি গুরু গোকুলদাস জয়ন্তী"),
            ("2018-01-09", "মহারাজা গম্ভীর সিংহের মৃত্যুবার্ষিকী"),
            ("2018-01-11", "মিশনারি দিবস"),
            ("2018-01-12", "স্বামী বিবেকানন্দের জন্মজয়ন্তী"),
            ("2018-01-13", "ভোগি; লোহরি"),
            ("2018-01-14", "উত্তরায়ণ; পোঙ্গল; মকর সংক্রান্তি; মাঘ বিহু"),
            ("2018-01-15", "কানুমা; তিরুভাল্লুভার দিবস; বাসি উত্তরায়ণ"),
            ("2018-01-16", "উঝাভার থিরুনাল; সেন্ট জোসেফ ভাজ দিবস"),
            ("2018-01-17", "শিল্পী দিবস"),
            ("2018-01-18", "সোনাম লোছার"),
            ("2018-01-20", "গেন্দ সিংয়ের শহীদ দিবস"),
            ("2018-01-21", "হেমু কালানির শহীদ দিবস"),
            (
                "2018-01-22",
                "বসন্ত পঞ্চমী / শ্রী পঞ্চমী; সতগুরু রাম সিংয়ের জন্মজয়ন্তী; স্যার ছোট্টু রামের জন্মজয়ন্তী",
            ),
            ("2018-01-23", "নেতাজি সুভাষচন্দ্র বসু জয়ন্তী"),
            ("2018-01-24", "কর্পূরী ঠাকুর জয়ন্তী"),
            ("2018-01-25", "রাজ্য প্রতিষ্ঠা দিবস"),
            ("2018-01-26", "প্রজাতন্ত্র দিবস"),
            ("2018-01-31", "গুরু রবি দাসের জন্মদিন; মে-ডাম-মে-ফি"),
            ("2018-02-10", "স্বামী দয়ানন্দ সরস্বতী জয়ন্তী"),
            ("2018-02-13", "মহাশিবরাত্রি"),
            ("2018-02-15", "লুই নগাই নি"),
            ("2018-02-19", "ছত্রপতি শিবাজি মহারাজের জন্মজয়ন্তী; শিবাজীর জয়ন্তী"),
            ("2018-02-20", "জোমি নামনি; রাজ্য প্রতিষ্ঠা দিবস"),
            ("2018-02-23", "গাডগে মহারাজ জয়ন্তী"),
            ("2018-02-25", "ক্রীড়াবিদ দিবস"),
            ("2018-02-26", "অখিল সিকিম খাস ছেত্রী বাহুন কল্যাণ সংঘের প্রতিষ্ঠা দিবস"),
            ("2018-03-01", "দোল পূর্ণিমা; দোলযাত্রা; হোলিকা দহন"),
            ("2018-03-02", "চাপচার কুট; হোলা মোহল্লা; হোলি"),
            ("2018-03-08", "আন্তর্জাতিক নারী দিবস"),
            ("2018-03-18", "উগাদি; গুড়ি পাড়ওয়া; চেতি চাঁদ; চৈত্র শুক্লাদি; নবরাত্রির প্রথম দিন"),
            ("2018-03-20", "বীরাঙ্গনা অবন্তীবাইয়ের শহীদ দিবস; ভগবান মীনেশ জয়ন্তী"),
            ("2018-03-21", "নওরোজ"),
            ("2018-03-23", "শহীদ-এ-আজম ভগত সিং, সুখদেব ও রাজগুরুর শহীদ দিবস"),
            ("2018-03-25", "রাম নবমী"),
            ("2018-03-29", "মন্ডি বৃহস্পতিবার; মহাবীর জয়ন্তী"),
            ("2018-03-30", "গুড ফ্রাইডে; হাটকেশ্বর জয়ন্তী"),
            ("2018-03-31", "পবিত্র শনিবার; হনুমান জয়ন্তী"),
            ("2018-04-01", "ইস্টার রবিবার; উৎকল দিবস; হযরত আলীর জন্মদিন"),
            ("2018-04-02", "ইস্টারের পরের সোমবার"),
            ("2018-04-05", "বাবু জগজীবন রামের জন্মজয়ন্তী; মহর্ষি কশ্যপ ও মহারাজ নিষাদ রাজের গ্রহ জয়ন্তী"),
            ("2018-04-08", "গুরু নাভা দাসের জন্মজয়ন্তী"),
            ("2018-04-11", "মহাত্মা জ্যোতিবা ফুলে জয়ন্তী"),
            ("2018-04-12", "শ্রী বল্লভাচার্য জয়ন্তী"),
            (
                "2018-04-14",
                "ড. বি. আর. আম্বেদকর জয়ন্তী; পুত্থান্ডু; বিশু; বৈশাখী; বোহাগ বিহু; মহা বিষুব"
                " সংক্রান্তি; মেশাদি (তামিল নববর্ষের দিন); শবে মেরাজ (আনুমানিক)",
            ),
            ("2018-04-15", "পহেলা বৈশাখ; বিষু (দ্বিতীয় দিন); বৈশাখাদি; বোহাগ বিহু; হিমাচল দিবস"),
            ("2018-04-16", "বোহাগ বিহু"),
            ("2018-04-17", "চন্দ্রশেখর জয়ন্তী"),
            ("2018-04-18", "অক্ষয় তৃতীয়া; গুরুদেব কালিচরণ ব্রহ্মের জন্মজয়ন্তী; ভগবান শ্রী পরশুরামের জন্মজয়ন্তী"),
            ("2018-04-20", "আদি শঙ্করাচার্য জয়ন্তী"),
            ("2018-04-21", "গড়িয়া পূজা; সতী সাধনী দিবস"),
            ("2018-04-23", "খোংজোম দিবস"),
            ("2018-04-30", "বুদ্ধ পূর্ণিমা"),
            ("2018-05-01", "মহারাষ্ট্র দিবস; মে দিবস; শ্রমিক দিবস"),
            ("2018-05-03", "বীর কেশরী চাঁদের শহীদ দিবস"),
            ("2018-05-09", "গুরু রবীন্দ্রনাথের জয়ন্তী; রবীন্দ্রনাথ ঠাকুরের জন্মজয়ন্তী"),
            ("2018-05-16", "সিকিম প্রতিষ্ঠা দিবস"),
            ("2018-05-29", "প্রয়াত তেনজিং নোরগে শেরপার জন্মজয়ন্তী"),
            ("2018-06-08", "যিশুর পবিত্র হৃদয়ের পর্ব"),
            ("2018-06-15", "ইয়ং মিজো অ্যাসোসিয়েশনের দিবস; জামাত-উল-ভিদা"),
            ("2018-06-16", "ঈদ-উল-ফিতর; মহারানা প্রতাপ জয়ন্তী"),
            ("2018-06-17", "গুরু অর্জুন দেবের শহীদ দিবস"),
            ("2018-06-20", "বিষ্ণু প্রসাদ রাভার মৃত্যুবার্ষিকী"),
            ("2018-06-21", "মহেশ নবমী"),
            ("2018-06-24", "নির্জলা একাদশী; বীরাঙ্গনা দুর্গাবতীর শহীদ দিবস"),
            ("2018-06-27", "মহারাজা রণজিৎ সিংয়ের মৃত্যুবার্ষিকী"),
            ("2018-06-28", "সন্ত কবীরের জন্মজয়ন্তী"),
            ("2018-06-30", "রেমনা নি; হুল দিবস"),
            ("2018-07-06", "দালাই লামার জন্মজয়ন্তী; মিজো হমেইচে ইনসুইহখাম পলের দিবস"),
            ("2018-07-13", "ভানুর জন্মজয়ন্তী"),
            ("2018-07-14", "রথযাত্রা"),
            ("2018-07-16", "হরেলা"),
            ("2018-07-17", "উ তিরোত সিংয়ের মৃত্যুবার্ষিকী"),
            ("2018-07-21", "খারচি পূজা"),
            ("2018-07-27", "গুরু পূর্ণিমা; চালক দিবস"),
            ("2018-07-31", "শহীদ উধম সিংয়ের শহীদ দিবস"),
            ("2018-08-04", "কের পূজা"),
            ("2018-08-06", "বোনালু"),
            ("2018-08-09", "আদিবাসী জনগোষ্ঠীর আন্তর্জাতিক দিবস"),
            ("2018-08-11", "কর্কটক বাভু; হারেলি"),
            ("2018-08-13", "দুর্গাদাস রাঠোর জয়ন্তী; দেশপ্রেমিক দিবস"),
            ("2018-08-15", "নাগ পঞ্চমী; স্বাধীনতা দিবস"),
            ("2018-08-16", "পুদুচেরি আইনি হস্তান্তর দিবস"),
            ("2018-08-17", "তুলসীদাস জয়ন্তী; পারসি নববর্ষ (শাহেনশাহী); পার্সি নববর্ষ"),
            ("2018-08-19", "মহারাজা বীর বিক্রম কিশোর মানিক্য বাহাদুর জয়ন্তী"),
            ("2018-08-20", "নেপালি ভাষা স্বীকৃতি দিবস"),
            ("2018-08-22", "ঈদ-উল-জুহা (বকরিদ)"),
            ("2018-08-24", "ওনম (প্রথম দিন); বরলক্ষ্মী ব্রত"),
            ("2018-08-25", "ওনম (দ্বিতীয় দিন); ওনাম"),
            ("2018-08-26", "ওনম (তৃতীয় দিন); রাখি বন্ধন"),
            ("2018-08-27", "ওনম (চতুর্থ দিন); শ্রী নারায়ণ গুরু জয়ন্তী"),
            ("2018-08-28", "অয়্যঙ্কালী জয়ন্তী"),
            ("2018-08-30", "ঈদে গাদির (আনুমানিক)"),
            ("2018-09-01", "হরছঠ"),
            ("2018-09-03", "জন্মাষ্টমী (বৈষ্ণব)"),
            ("2018-09-11", "খেজরলির শহীদ দিবস"),
            ("2018-09-12", "সারাগড়ি দিবস; হরতালিকা তীজ"),
            ("2018-09-13", "গণেশ চতুর্থী; গণেশ চতুর্থী / বিনায়ক চতুর্থী"),
            ("2018-09-14", "গণেশ চতুর্থী (দ্বিতীয় দিন); সংবৎসরী দিবস"),
            ("2018-09-17", "বিশ্বকর্মা পূজা"),
            ("2018-09-20", "করম পূজা; ডোল গিয়ারস"),
            ("2018-09-21", "মহরম; শ্রী নারায়ণ গুরুর মৃত্যুবার্ষিকী"),
            ("2018-09-23", "মহারাজা হরি সিংয়ের জন্মজয়ন্তী; হরিয়ানার যুদ্ধবীরদের শহীদ দিবস"),
            ("2018-09-24", "অনন্ত চতুর্দশী"),
            ("2018-09-28", "ভগত সিংয়ের জন্মজয়ন্তী"),
            ("2018-10-02", "মহাত্মা গান্ধী জয়ন্তী"),
            ("2018-10-05", "প্রয়াত নার বাহাদুর ভাণ্ডারীর জন্মজয়ন্তী"),
            ("2018-10-08", "বতুকাম্মা; মহালয়া; সর্ব পিতৃ মোক্ষ অমাবস্যা"),
            ("2018-10-10", "মহারাজা অগ্রসেনের জন্মজয়ন্তী; মেরা চাওরেন হৌবা; শারদ নবরাত্রি"),
            ("2018-10-16", "দশেরা (সপ্তমী); বাবা বান্দা সিং বাহাদুরের জন্মজয়ন্তী; মহাসপ্তমী"),
            ("2018-10-17", "আয়ুধ পূজা; দশেরা (মহানবমী); দশেরা (মহাষ্টমী); দুর্গাষ্টমী; মহানবমী; মহাষ্টমী"),
            ("2018-10-19", "বিজয়া দশমী"),
            (
                "2018-10-24",
                "মহারাজ আজমোঢ় দেব জয়ন্তী; মহার্ষি বাল্মীকি জয়ন্তী; সন্ত গুরু টেকচাঁদ মহারাজ সমাধি উৎসব",
            ),
            ("2018-10-26", "সংযুক্তি দিবস"),
            ("2018-10-27", "করওয়া চৌথ; কারাকা চতুর্থী (কারওয়া চৌথ)"),
            ("2018-10-30", "চেহলুম (আনুমানিক)"),
            ("2018-10-31", "আচার্য নরেন্দ্র দেব জয়ন্তী; সর্দার বল্লভভাই প্যাটেল জয়ন্তী"),
            ("2018-11-01", "কর্ণাটক রাজ্যোৎসব; কুট; নতুন পাঞ্জাব দিবস; পুদুচেরি মুক্তি দিবস; হরিয়ানা দিবস"),
            ("2018-11-02", "সকল আত্মার দিবস"),
            ("2018-11-06", "কালী পূজা; দীপাবলি (দক্ষিণ ভারত); নরক চতুর্দশী"),
            ("2018-11-07", "দীপাবলি"),
            ("2018-11-08", "গুজরাটি নববর্ষ; গোবর্ধন পূজা; দীপাবলি (বলি প্রতিপদা); বিশ্বকর্মা দিবস"),
            ("2018-11-09", "ওয়াংলা উৎসব; চিত্রগুপ্ত জয়ন্তী; ভাই দুজ"),
            ("2018-11-13", "ছঠ পূজা; প্রতিহার ষষ্ঠী বা সূর্য ষষ্ঠী (ছট পূজা)"),
            ("2018-11-15", "জনজাতীয় গৌরব দিবস; বীরসা মুন্ডার জন্মজয়ন্তী"),
            ("2018-11-16", "কর্তার সিং সারাভার শহীদ দিবস; বীরাঙ্গনা ঊদা দেবীর শহীদ দিবস"),
            ("2018-11-21", "মিলাদ-উন-নবী"),
            ("2018-11-22", "দেব দীপাবলি"),
            ("2018-11-23", "গুরু নানক জয়ন্তী; পুট্টাপর্তির সত্য সাই বাবার জন্মজয়ন্তী; সেং কুট স্নেম"),
            ("2018-11-24", "গুরু তেগ বাহাদুরের শাহাদত দিবস; লাচিত দিবস"),
            ("2018-12-01", "আদিবাসী বিশ্বাস দিবস; শহীদ বীর নারায়ণ সিংয়ের শহীদ দিবস"),
            ("2018-12-02", "অসম দিবস"),
            ("2018-12-03", "বিশ্ব দিব্যাঙ্গ দিবস; রাজেন্দ্র প্রসাদের জন্মজয়ন্তী; সেন্ট ফ্রান্সিস জেভিয়ারের পর্ব"),
            ("2018-12-08", "মরিয়মের নিষ্কলঙ্ক গর্ভধারণের পর্ব"),
            ("2018-12-10", "শহিদ দিবস"),
            ("2018-12-12", "নুপি-লাল; পা টোগান নেংমিনজা সাংমার মৃত্যুবার্ষিকী"),
            ("2018-12-18", "উ সোশো থামার মৃত্যুবার্ষিকী; গুরু ঘাসীদাস জয়ন্তী"),
            ("2018-12-19", "গোয়া মুক্তি দিবস"),
            ("2018-12-22", "দত্তাত্রেয় জয়ন্তী"),
            ("2018-12-23", "চৌধুরী চরণ সিং জয়ন্তী"),
            ("2018-12-24", "ক্রিসমাস উৎসব; বড়দিনের আগের দিন"),
            ("2018-12-25", "বড়দিন"),
            (
                "2018-12-26",
                "ক্রিসমাস উৎসব; জোড় মেলা ফতেহগড় সাহিব; বক্সিং ডে; বড়দিন-পরবর্তী দিন; লিংরি "
                "নিকি সি ডোনি পোলো ইউল্লো; শহীদ উধম সিংয়ের জন্মজয়ন্তী",
            ),
            ("2018-12-27", "ক্রিসমাস উৎসব; জোড় মেলা ফতেহগড় সাহিব; বড়দিনের পরের দিন (তৃতীয় দিন)"),
            ("2018-12-28", "জোড় মেলা ফতেহগড় সাহিব; বড়দিন-পরবর্তী দিন (৪র্থ দিন)"),
            (
                "2018-12-30",
                "উ কিয়াং নংবাহের মৃত্যুবার্ষিকী; তামু লোছার; নেতাজি সুভাষচন্দ্র বসুর দ্বারা "
                "স্বাধীন ভারতের প্রথম পতাকা উত্তোলন",
            ),
            ("2018-12-31", "নববর্ষের প্রাক্কাল"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2018-01-01", "New Year's Day"),
            (
                "2018-01-02",
                "Cherchera; Maa Shakambhari's Birthday; Mannam's Birthday; Post New Year",
            ),
            ("2018-01-03", "Savitribai Phule's Birthday"),
            ("2018-01-06", "Maharishi Guru Gokuldas's Birthday"),
            ("2018-01-09", "Maharaja Gambhir Singh's Death Anniversary"),
            ("2018-01-11", "Missionary Day"),
            ("2018-01-12", "Swami Vivekananda's Birthday"),
            ("2018-01-13", "Bhogi; Lohri"),
            ("2018-01-14", "Magh Bihu; Makar Sankranti; Pongal; Uttarayan"),
            ("2018-01-15", "Kanuma; Thiruvalluvar Day; Vassi Uttarayan"),
            ("2018-01-16", "Saint Joseph Vaz's Day; Uzhavar Thirunal"),
            ("2018-01-17", "Silpi Day"),
            ("2018-01-18", "Sonam Lochhar"),
            ("2018-01-20", "Gend Singh's Martyrdom Day"),
            ("2018-01-21", "Hemu Kalani's Martyrdom Day"),
            (
                "2018-01-22",
                "Basant Panchami / Shri Panchami; Satguru Ram Singh's Birthday; "
                "Sir Chottu Ram's Birthday",
            ),
            ("2018-01-23", "Netaji Subhas Chandra Bose's Birthday"),
            ("2018-01-24", "Karpuri Thakur's Birthday"),
            ("2018-01-25", "Statehood Day"),
            ("2018-01-26", "Republic Day"),
            ("2018-01-31", "Guru Ravi Das's Birthday; Me-Dam-Me-Phi"),
            ("2018-02-10", "Swami Dayanand Saraswati's Birthday"),
            ("2018-02-13", "Maha Shivaratri"),
            ("2018-02-15", "Lui Ngai Ni"),
            ("2018-02-19", "Chhatrapati Shivaji Maharaj's Birthday; Shivaji's Birthday"),
            ("2018-02-20", "Statehood Day; Zomi Namni"),
            ("2018-02-23", "Gadge Maharaj's Birthday"),
            ("2018-02-25", "Players' Day"),
            ("2018-02-26", "Akhil Sikkim Khas Chettri Bahun Kalyan Sangh's Foundation Day"),
            ("2018-03-01", "Dola Purnima; Dolyatra; Holika Dahan"),
            ("2018-03-02", "Chapchar Kut; Hola Mohalla; Holi"),
            ("2018-03-08", "International Women's Day"),
            ("2018-03-18", "1st Navratra; Chaitra Sukladi; Cheti Chand; Gudi Padwa; Ugadi"),
            ("2018-03-20", "Lord Meenesh's Birthday; Veerangana Avantibai's Martyrdom Day"),
            ("2018-03-21", "Nowruz"),
            ("2018-03-23", "Shaheed-e-Azam Bhagat Singh, Sukhdev and Rajguru's Martyrdom Day"),
            ("2018-03-25", "Ram Navami"),
            ("2018-03-29", "Mahavira's Birthday; Maundy Thursday"),
            ("2018-03-30", "Good Friday; Hatkeshwar's Birthday"),
            ("2018-03-31", "Hanuman's Birthday; Holy Saturday"),
            ("2018-04-01", "Ali's Birthday; Easter Sunday; Utkal Day"),
            ("2018-04-02", "Easter Monday"),
            (
                "2018-04-05",
                "Babu Jagjivan Ram's Birthday; "
                "Maharishi Kashyap and Maharaj Nishad Raj's Graha Birthday",
            ),
            ("2018-04-08", "Guru Nabha Dass's Birthday"),
            ("2018-04-11", "Mahatma Jyotiba Phule's Birthday"),
            ("2018-04-12", "Shri Vallabhacharya's Birthday"),
            (
                "2018-04-14",
                "Baisakhi; Bohag Bihu; Dr. B. R. Ambedkar's Birthday; "
                "Isra' and Mi'raj (estimated); Maha Visuva Sankranti; "
                "Meshadi (Tamil New Year's Day); Tamil New Year; Vaisakhi; Vishu",
            ),
            (
                "2018-04-15",
                "Bengali New Year; Bohag Bihu; Himachal Day; Vaisakhadi; Vishu (Day 2)",
            ),
            ("2018-04-16", "Bohag Bihu"),
            ("2018-04-17", "Chandrashekhar's Birthday"),
            (
                "2018-04-18",
                "Akshay Tritiya; Gurudev Kalicharan Brahma's Birthday; "
                "Lord Shri Parshuram's Birthday",
            ),
            ("2018-04-20", "Adi Shankaracharya's Birthday"),
            ("2018-04-21", "Garia Puja; Sati Sadhani Day"),
            ("2018-04-23", "Khongjom Day"),
            ("2018-04-30", "Buddha Purnima"),
            ("2018-05-01", "Labor Day; Maharashtra Day; May Day"),
            ("2018-05-03", "Veer Kesari Chand's Martyrdom Day"),
            ("2018-05-09", "Guru Rabindranath's Birthday; Rabindranath Tagore's Birthday"),
            ("2018-05-16", "Sikkim State Day"),
            ("2018-05-29", "Late Tenzing Norgay Sherpa's Birthday"),
            ("2018-06-08", "Sacred Heart"),
            ("2018-06-15", "Jumu'atul-Wida; Young Mizo Association's Day"),
            ("2018-06-16", "Eid al-Fitr; Maharana Pratap's Birthday"),
            ("2018-06-17", "Guru Arjun Dev's Martyrdom Day"),
            ("2018-06-20", "Bishnu Prasad Rabha's Death Anniversary"),
            ("2018-06-21", "Mahesh Navami"),
            ("2018-06-24", "Nirjala Ekadashi; Veerangana Durgavati's Martyrdom Day"),
            ("2018-06-27", "Maharaja Ranjit Singh's Death Anniversary"),
            ("2018-06-28", "Sant Kabir's Birthday"),
            ("2018-06-30", "Hul Diwas; Peace Accord Day"),
            ("2018-07-06", "Mizo Hmeichhe Insuihkhawm Pawl's Day; The Dalai Lama's Birthday"),
            ("2018-07-13", "Bhanu's Birthday"),
            ("2018-07-14", "Rath Yatra"),
            ("2018-07-16", "Harela"),
            ("2018-07-17", "U Tirot Sing's Death Anniversary"),
            ("2018-07-21", "Kharchi Puja"),
            ("2018-07-27", "Drivers' Day; Guru Purnima"),
            ("2018-07-31", "Shaheed Udham Singh's Martyrdom Day"),
            ("2018-08-04", "Ker Puja"),
            ("2018-08-06", "Bonalu"),
            ("2018-08-09", "International Day of the World's Indigenous Peoples"),
            ("2018-08-11", "Hareli; Karkadaka Vavu"),
            ("2018-08-13", "Durgadas Rathore's Birthday; Patriot's Day"),
            ("2018-08-15", "Independence Day; Naag Panchami"),
            ("2018-08-16", "Puducherry De Jure Transfer Day"),
            ("2018-08-17", "Parsi New Year; Parsi New Year (Shahenshahi); Tulsidas's Birthday"),
            ("2018-08-19", "Maharaja Bir Bikram Kishore Manikya Bahadur's Birthday"),
            ("2018-08-20", "Nepali Bhasa Manyata Day"),
            ("2018-08-22", "Eid al-Adha"),
            ("2018-08-24", "Onam (Day 1); Varalakshmi Vratam"),
            ("2018-08-25", "Onam; Onam (Day 2)"),
            ("2018-08-26", "Onam (Day 3); Raksha Bandhan"),
            ("2018-08-27", "Onam (Day 4); Shri Narayana Guru's Birthday"),
            ("2018-08-28", "Ayyankali's Birthday"),
            ("2018-08-30", "Eid al-Ghadir (estimated)"),
            ("2018-09-01", "Harchath"),
            ("2018-09-03", "Janmashtami (Vaishnava)"),
            ("2018-09-11", "Khejarli's Martyrdom Day"),
            ("2018-09-12", "Hartalika Teej; Saragarhi Day"),
            ("2018-09-13", "Ganesh Chaturthi; Ganesh Chaturthi / Vinayak Chaturthi"),
            ("2018-09-14", "Ganesh Chaturthi (Day 2); Samvatsari Day"),
            ("2018-09-17", "Vishwakarma Puja"),
            ("2018-09-20", "Dol Gyaras; Karma Puja"),
            ("2018-09-21", "Ashura; Shri Narayana Guru's Death Anniversary"),
            ("2018-09-23", "Haryana War Heroes' Martyrdom Day; Maharaja Hari Singh's Birthday"),
            ("2018-09-24", "Anant Chaturdashi"),
            ("2018-09-28", "Bhagat Singh's Birthday"),
            ("2018-10-02", "Mahatma Gandhi's Birthday"),
            ("2018-10-05", "Late Nar Bahadur Bhandari's Birthday"),
            ("2018-10-08", "Bathukamma; Mahalaya; Sarva Pitra Moksha Amavasya"),
            ("2018-10-10", "Maharaj Agrasen's Birthday; Mera Chaoren Houba; Sharad Navratri"),
            ("2018-10-16", "Baba Banda Singh Bahadur's Birthday; Dussehra (Saptami); Mahasaptami"),
            (
                "2018-10-17",
                "Ayudha Puja; Durgashtami; Dussehra (Mahanavami); Dussehra (Mahashtami); "
                "Mahanavami; Mahashtami",
            ),
            ("2018-10-19", "Dussehra; Vijayadashami"),
            (
                "2018-10-24",
                "Maharaj Ajmodh Dev's Birthday; Maharishi Valmiki's Birthday; Sant Guru Tekchand "
                "Maharaj Samadhi Utsav",
            ),
            ("2018-10-26", "Accession Day"),
            ("2018-10-27", "Karaka Chaturthi (Karwa Chouth); Karwa Chouth"),
            ("2018-10-30", "Arbaeen (estimated)"),
            ("2018-10-31", "Acharya Narendra Dev's Birthday; Sardar Vallabhbhai Patel's Birthday"),
            (
                "2018-11-01",
                "Haryana Day; Karnataka Rajyotsava; Kut; New Punjab Day; "
                "Puducherry Liberation Day",
            ),
            ("2018-11-02", "All Souls' Day"),
            ("2018-11-06", "Diwali (South India); Kali Puja; Naraka Chaturdashi"),
            ("2018-11-07", "Diwali"),
            (
                "2018-11-08",
                "Diwali (Bali Pratipada); Govardhan Puja; Gujarati New Year; Vishwakarma Day",
            ),
            ("2018-11-09", "Bhai Duj; Chitragupt's Birthday; Wangala Festival"),
            ("2018-11-13", "Chhath Puja; Pratihar Shashthi or Surya Shashthi (Chhath Puja)"),
            ("2018-11-15", "Birsa Munda's Birthday; Tribal Pride Day"),
            (
                "2018-11-16",
                "Kartar Singh Sarabha's Martyrdom Day; Veerangana Uda Devi's Martyrdom Day",
            ),
            ("2018-11-21", "Prophet's Birthday"),
            ("2018-11-22", "Dev Diwali"),
            (
                "2018-11-23",
                "Guru Nanak's Birthday; Satya Sai Baba of Puttaparthi's Birthday; Seng Kut Snem",
            ),
            ("2018-11-24", "Guru Tegh Bahadur's Martyrdom Day; Lachit Day"),
            ("2018-12-01", "Indigenous Faith Day; Shaheed Veer Narayan Singh's Martyrdom Day"),
            ("2018-12-02", "Assam Day"),
            (
                "2018-12-03",
                "International Day of Persons with Disabilities; Rajendra Prasad's Birthday; "
                "Saint Francis Xavier's Day",
            ),
            ("2018-12-08", "Immaculate Conception"),
            ("2018-12-10", "Martyrs' Day"),
            ("2018-12-12", "Nupi-Lal; Pa Togan Nengminja Sangma's Death Anniversary"),
            ("2018-12-18", "Guru Ghasidas's Birthday; U Soso Thama's Death Anniversary"),
            ("2018-12-19", "Goa Liberation Day"),
            ("2018-12-22", "Dattatreya's Birthday"),
            ("2018-12-23", "Chaudhary Charan Singh's Birthday"),
            ("2018-12-24", "Christmas Eve; Christmas Festival"),
            ("2018-12-25", "Christmas"),
            (
                "2018-12-26",
                "Boxing Day; Christmas Festival; Jor Mela Fatehgarh Sahib; Lingri Niki Sii Donyi "
                "Polo Yullo; Post Christmas; Shaheed Udham Singh's Birthday",
            ),
            ("2018-12-27", "Christmas Festival; Jor Mela Fatehgarh Sahib; Post Christmas (Day 3)"),
            ("2018-12-28", "Jor Mela Fatehgarh Sahib; Post Christmas (Day 4)"),
            (
                "2018-12-30",
                "First Flag Hoisting of Independent India by Netaji Subhas Chandra Bose; Tamu "
                "Lochhar; U Kiang Nongbah's Death Anniversary",
            ),
            ("2018-12-31", "New Year's Eve"),
        )

    def test_l10n_gu(self):
        self.assertLocalizedHolidays(
            "gu",
            ("2018-01-01", "નવા વર્ષનો દિવસ"),
            ("2018-01-02", "છેરછેરા; નવા વર્ષ પછીનો દિવસ; મન્નમ જયંતી; મા શાકંભરી જયંતિ"),
            ("2018-01-03", "સાવિત્રીબાઈ ફુલે જયંતિ"),
            ("2018-01-06", "મહર્ષિ ગુરુ ગોકુલદાસ જયંતિ"),
            ("2018-01-09", "મહારાજા ગંભીર સિંહની પુણ્યતિથિ"),
            ("2018-01-11", "મિશનરી દિવસ"),
            ("2018-01-12", "સ્વામી વિવેકાનંદ જયંતી"),
            ("2018-01-13", "ભોગી; લોહરી"),
            ("2018-01-14", "ઉત્તરાયણ; પોંગલ; મકરસંક્રાંતિ; માઘ બિહુ"),
            ("2018-01-15", "કાનુમા; તિરુવલ્લુવર દિવસ; વાસી ઉત્તરાયણ"),
            ("2018-01-16", "ઉઝાવર થિરુનલ; સંત જોસેફ વાઝ દિવસ"),
            ("2018-01-17", "શિલ્પી દિવસ"),
            ("2018-01-18", "સોનમ લોસાર"),
            ("2018-01-20", "ગેંદ સિંહ શહીદી દિવસ"),
            ("2018-01-21", "હેમુ કલાણી શહીદી દિવસ"),
            ("2018-01-22", "વસંત પંચમી / શ્રી પંચમી; સતગુરુ રામ સિંહ જયંતિ; સર છોટુ રામ જયંતિ"),
            ("2018-01-23", "નેતાજી સુભાષચંદ્ર બોઝ જયંતિ"),
            ("2018-01-24", "કર્પૂરી ઠાકુર જયંતિ"),
            ("2018-01-25", "રાજ્ય સ્થાપના દિવસ"),
            ("2018-01-26", "પ્રજાસત્તાક દિવસ"),
            ("2018-01-31", "ગુરુ રવિદાસનો જન્મદિવસ; મે-ડામ-મે-ફી"),
            ("2018-02-10", "સ્વામી દયાનંદ સરસ્વતી જયંતિ"),
            ("2018-02-13", "મહાશિવરાત્રી"),
            ("2018-02-15", "લુઈ નગાઈ ની"),
            ("2018-02-19", "છત્રપતિ શિવાજી મહારાજ જયંતી; શિવાજીની જયંતિ"),
            ("2018-02-20", "ઝોમી નામની; રાજ્ય સ્થાપના દિવસ"),
            ("2018-02-23", "ગાડગે મહારાજ જયંતિ"),
            ("2018-02-25", "રમતવીરોનો દિવસ"),
            ("2018-02-26", "અખિલ સિક્કિમ ખાસ છેત્રી બહૂન કલ્યાણ સંઘનો સ્થાપના દિવસ"),
            ("2018-03-01", "Dolyatra; ડોલા પૂર્ણિમા; હોલિકા દહન"),
            ("2018-03-02", "ચાપચર કુટ; હોળા મોહલ્લા; હોળી"),
            ("2018-03-08", "આંતરરાષ્ટ્રીય મહિલા દિવસ"),
            ("2018-03-18", "ઉગાડી; ગુડી પડવો; ચેતી ચંદ; ચૈત્ર શુક્લાડી; પ્રથમ નવરાત્રી"),
            ("2018-03-20", "ભગવાન મીનેશ જયંતિ; વીરાંગના અવંતીબાઈ શહીદી દિવસ"),
            ("2018-03-21", "નવરોઝ"),
            ("2018-03-23", "શહીદ-એ-આઝમ ભગત સિંહ, સુખદેવ અને રાજગુરુનો શહીદી દિવસ"),
            ("2018-03-25", "રામ નવમી"),
            ("2018-03-29", "મહાવીર જયંતિ; મોન્ડી ગુરુવાર"),
            ("2018-03-30", "ગુડ ફ્રાઈડે; હાટકેશ્વર જયંતિ"),
            ("2018-03-31", "પવિત્ર શનિવાર; હનુમાન જયંતિ"),
            ("2018-04-01", "ઈસ્ટર સન્ડે; ઉત્કલ દિવસ; હઝરત અલીનો જન્મદિવસ"),
            ("2018-04-02", "ઈસ્ટર સોમવાર"),
            ("2018-04-05", "બાબુ જગજીવન રામ જયંતી; મહર્ષિ કશ્યપ અને મહારાજ નિષાદ રાજની ગ્રહ જયંતિ"),
            ("2018-04-08", "ગુરુ નાભા દાસ જયંતિ"),
            ("2018-04-11", "મહાત્મા જ્યોતિબા ફુલે જયંતિ"),
            ("2018-04-12", "શ્રી વલ્લભાચાર્ય જયંતિ"),
            (
                "2018-04-14",
                "ડૉ. બી. આર. આંબેડકર જયંતિ; પુથંડુ; બોહાગ બિહુ; મહા વિષુવ સંક્રાંતિ; મેશાદી (તમિલ"
                " નવા વર્ષનો દિવસ); વિશુ; વૈશાખી; વૈસાખી; શબ-એ-મિરાજ (અંદાજિત)",
            ),
            ("2018-04-15", "પોહેલા બોઈશાખ; બોહાગ બિહુ; વિષુ (દિવસ 2); વૈશાખડી; હિમાચલ દિવસ"),
            ("2018-04-16", "બોહાગ બિહુ"),
            ("2018-04-17", "ચંદ્રશેખર જયંતિ"),
            ("2018-04-18", "અક્ષય તૃતીયા; ગુરુદેવ કાલિચરણ બ્રહ્મ જયંતિ; ભગવાન શ્રી પરશુરામ જયંતિ"),
            ("2018-04-20", "આદિ શંકરાચાર્ય જયંતિ"),
            ("2018-04-21", "ગડિયા પૂજા; સતી સાધની દિવસ"),
            ("2018-04-23", "ખોંગજોમ દિવસ"),
            ("2018-04-30", "બુદ્ધ પૂર્ણિમા"),
            ("2018-05-01", "મજૂર દિવસ; મહારાષ્ટ્ર દિવસ; મે દિવસ"),
            ("2018-05-03", "વીર કેસરી ચંદનો શહીદી દિવસ"),
            ("2018-05-09", "ગુરુ રવીન્દ્રનાથ જયંતિ; રવીન્દ્રનાથ ટાગોર જયંતી"),
            ("2018-05-16", "સિક્કિમ રાજ્ય દિવસ"),
            ("2018-05-29", "સ્વ. તેન્ઝિંગ નોર્ગે શેરપા જયંતી"),
            ("2018-06-08", "ઈસુના પવિત્ર હૃદયની પર્વ"),
            ("2018-06-15", "જમાત-ઉલ-વિદા; યંગ મિઝો એસોસિએશન દિવસ"),
            ("2018-06-16", "ઈદ-ઉલ-ફિત્ર; મહારાણા પ્રતાપ જયંતિ"),
            ("2018-06-17", "ગુરુ અર્જન દેવ શહીદી દિવસ"),
            ("2018-06-20", "બિષ્ણુ પ્રસાદ રાભાની પુણ્યતિથિ"),
            ("2018-06-21", "મહેશ નવમી"),
            ("2018-06-24", "નિર્જળા એકાદશી; વીરાંગના દુર્ગાવતી શહીદી દિવસ"),
            ("2018-06-27", "મહારાજા રણજીત સિંહની પુણ્યતિથિ"),
            ("2018-06-28", "સંત કબીર જયંતિ"),
            ("2018-06-30", "રેમના ની; હુલ દિવસ"),
            ("2018-07-06", "દલાઈ લામા જયંતી; મિઝો હ્મેઇચ્હે ઇન્સુઇહખામ પૉલ દિવસ"),
            ("2018-07-13", "ભાનુ જયંતી"),
            ("2018-07-14", "રથ યાત્રા"),
            ("2018-07-16", "હરેલા"),
            ("2018-07-17", "યુ તિરોત સિંહની પુણ્યતિથિ"),
            ("2018-07-21", "ખારચી પૂજા"),
            ("2018-07-27", "ગુરુ પૂર્ણિમા; ચાલક દિવસ"),
            ("2018-07-31", "શહીદ ઊધમ સિંહનો શહીદી દિવસ"),
            ("2018-08-04", "કેર પૂજા"),
            ("2018-08-06", "બોનાલુ"),
            ("2018-08-09", "આદિવાસી લોકોનો આંતરરાષ્ટ્રીય દિવસ"),
            ("2018-08-11", "કર્કટક વાવુ; હરેલી"),
            ("2018-08-13", "દુર્ગાદાસ રાઠોડ જયંતિ; દેશભક્ત દિવસ"),
            ("2018-08-15", "નાગ પંચમી; સ્વતંત્રતા દિવસ"),
            ("2018-08-16", "પુડુચેરી ડી જ્યુર ટ્રાન્સફર દિવસ"),
            ("2018-08-17", "તુલસીદાસ જયંતિ; પારસી નવું વર્ષ; પારસી નવું વર્ષ (શાહેનશાહી)"),
            ("2018-08-19", "મહારાજા બીર વિક્રમ કિશોર માણિક્ય બહાદુર જયંતિ"),
            ("2018-08-20", "નેપાળી ભાષા માન્યતા દિવસ"),
            ("2018-08-22", "ઈદ-ઉલ-ઝુહા (બકરી ઈદ)"),
            ("2018-08-24", "ઓણમ (પહેલો દિવસ); વરલક્ષ્મી વ્રત"),
            ("2018-08-25", "ઓણમ; ઓણમ (બીજો દિવસ)"),
            ("2018-08-26", "ઓણમ (ત્રીજો દિવસ); રક્ષાબંધન"),
            ("2018-08-27", "ઓણમ (ચોથો દિવસ); શ્રી નારાયણ ગુરુ જયંતિ"),
            ("2018-08-28", "અય્યંકાળી જયંતિ"),
            ("2018-08-30", "ઈદ-એ-ગદીર (અંદાજિત)"),
            ("2018-09-01", "હરછઠ"),
            ("2018-09-03", "જન્માષ્ટમી (વૈષ્ણવ)"),
            ("2018-09-11", "ખેજરલી શહીદી દિવસ"),
            ("2018-09-12", "સારાગઢી દિવસ; હરતાલિકા તીજ"),
            ("2018-09-13", "ગણેશ ચતુર્થી; ગણેશ ચતુર્થી / વિનાયક ચતુર્થી"),
            ("2018-09-14", "ગણેશ ચતુર્થી (બીજો દિવસ); સંવત્સરી દિવસ"),
            ("2018-09-17", "વિશ્વકર્મા પૂજા"),
            ("2018-09-20", "કર્મ પૂજા; ડોલ ગ્યારસ"),
            ("2018-09-21", "મોહરમ; શ્રી નારાયણ ગુરુની પુણ્યતિથિ"),
            ("2018-09-23", "મહારાજા હરિ સિંહ જયંતિ; હરિયાણાના યુદ્ધવીરોનો શહીદી દિવસ"),
            ("2018-09-24", "અનંત ચતુર્દશી"),
            ("2018-09-28", "ભગત સિંહ જયંતિ"),
            ("2018-10-02", "મહાત્મા ગાંધી જયંતિ"),
            ("2018-10-05", "સ્વ. નર બહાદુર ભંડારી જયંતી"),
            ("2018-10-08", "બતુકમ્મા; મહાલય; સર્વ પિતૃ મોક્ષ અમાવસ્યા"),
            ("2018-10-10", "મહારાજા અગ્રસેન જયંતિ; મેરા ચાઓરેન હૌબા; શારદ નવરાત્રી"),
            ("2018-10-16", "દશેરા (સપ્તમી); બાબા બંદા સિંહ બહાદુર જયંતિ; મહાસપ્તમી"),
            ("2018-10-17", "આયુધ પૂજા; દશેરા (મહાનવમી); દશેરા (મહાષ્ટમી); દુર્ગાષ્ટમી; મહાનવમી; મહાષ્ટમી"),
            ("2018-10-19", "દશેરા; વિજયાદશમી"),
            (
                "2018-10-24",
                "મહર્ષિ વાલ્મિકી જયંતિ; મહારાજ અજમોઢ દેવ જયંતિ; સંત ગુરુ ટેકચંદ મહારાજ સમાધિ ઉત્સવ",
            ),
            ("2018-10-26", "વિલય દિવસ"),
            ("2018-10-27", "કરકા ચતુર્થી (કરવા ચોથ); કરવા ચોથ"),
            ("2018-10-30", "ચેહલુમ (અંદાજિત)"),
            ("2018-10-31", "આચાર્ય નરેન્દ્ર દેવ જયંતિ; સરદાર વલ્લભભાઈ પટેલ જયંતિ"),
            ("2018-11-01", "કર્ણાટક રાજ્યોત્સવ; કુટ; નવો પંજાબ દિવસ; પુડુચેરી મુક્તિ દિવસ; હરિયાણા દિવસ"),
            ("2018-11-02", "તમામ આત્માઓનો દિવસ"),
            ("2018-11-06", "કાળી પૂજા; દીપાવલી (દક્ષિણ ભારત); નરક ચતુર્દશી"),
            ("2018-11-07", "દિવાળી (દીપાવલી)"),
            ("2018-11-08", "ગોવર્ધન પૂજા; દિવાળી (બલિ પ્રતિપદા); વિક્રમ સંવત નૂતન વર્ષ; વિશ્વકર્મા દિવસ"),
            ("2018-11-09", "ચિત્રગુપ્ત જયંતિ; ભાઈ દૂજ; વાંગલા ઉત્સવ"),
            ("2018-11-13", "છઠ પૂજા; પ્રતિહાર ષષ્ઠી અથવા સૂર્ય ષષ્ઠી (છઠ પૂજા)"),
            ("2018-11-15", "જનજાતીય ગૌરવ દિવસ; બિરસા મુંડા જયંતી"),
            ("2018-11-16", "કરતાર સિંહ સરાભાનો શહીદી દિવસ; વીરાંગના ઊદા દેવી શહીદી દિવસ"),
            ("2018-11-21", "મિલાદ-ઉન-નબી"),
            ("2018-11-22", "દેવ દિવાળી"),
            ("2018-11-23", "ગુરુ નાનક જયંતિ; પુટ્ટપર્થીના સત્ય સાઈ બાબા જયંતી; સેંગ કુટ સ્નેમ"),
            ("2018-11-24", "ગુરુ તેગ બહાદુરનો શહીદ દિવસ; લાચિત દિવસ"),
            ("2018-12-01", "આદિવાસી આસ્થા દિવસ; શહીદ વીર નારાયણ સિંહ શહીદી દિવસ"),
            ("2018-12-02", "આસામ દિવસ"),
            ("2018-12-03", "રાજેન્દ્ર પ્રસાદ જયંતી; વિશ્વ દિવ્યાંગ દિવસ; સેન્ટ ફ્રાન્સિસ ઝેવિયરની તિથિ"),
            ("2018-12-08", "મરિયમના નિષ્કલંક ગર્ભધારણની પર્વ"),
            ("2018-12-10", "શહીદ દિવસ"),
            ("2018-12-12", "નુપી-લાલ; પા ટોગન નંગમિંજા સંગમાની પુણ્યતિથિ"),
            ("2018-12-18", "ગુરુ ઘાસીદાસ જયંતિ; યુ સોસો થામાની પુણ્યતિથિ"),
            ("2018-12-19", "ગોવા મુક્તિ દિવસ"),
            ("2018-12-22", "દત્તાત્રેય જયંતિ"),
            ("2018-12-23", "ચૌધરી ચરણ સિંહ જયંતિ"),
            ("2018-12-24", "ક્રિસમસ પર્વ; નાતાલની પૂર્વસંધ્યાએ"),
            ("2018-12-25", "નાતાલ"),
            (
                "2018-12-26",
                "ક્રિસમસ પછીનો દિવસ; ક્રિસમસ પર્વ; જોડ મેળો ફતેહગઢ સાહિબ; બોક્સિંગ ડે; લિંગરી "
                "નિકી સી ડોની પોલો યુલ્લો; શહીદ ઊધમ સિંહ જયંતિ",
            ),
            ("2018-12-27", "ક્રિસમસ પછીનો દિવસ (ત્રીજો દિવસ); ક્રિસમસ પર્વ; જોડ મેળો ફતેહગઢ સાહિબ"),
            ("2018-12-28", "જોડ મેળો ફતેહગઢ સાહિબ; નાતાલ પછીનો દિવસ (ચોથો દિવસ)"),
            (
                "2018-12-30",
                "તામુ લોસાર; નેતાજી સુભાષચંદ્ર બોઝ દ્વારા સ્વતંત્ર ભારતનું પ્રથમ ધ્વજારોહણ; યુ "
                "કિયાંગ નૉંગબાહની પુણ્યતિથિ",
            ),
            ("2018-12-31", "નવા વર્ષની પૂર્વસંધ્યા"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2018-01-01", "नए साल का दिन"),
            ("2018-01-02", "छेरछेरा; नववर्ष के बाद का दिन; मन्नम जयंती; माँ शाकंभरी जयंती"),
            ("2018-01-03", "सावित्रीबाई फुले जयंती"),
            ("2018-01-06", "महर्षि गुरु गोकुलदास जयंती"),
            ("2018-01-09", "महाराजा गंभीर सिंह की पुण्यतिथि"),
            ("2018-01-11", "मिशनरी दिवस"),
            ("2018-01-12", "स्वामी विवेकानंद जयंती"),
            ("2018-01-13", "भोगी; लोहड़ी"),
            ("2018-01-14", "उत्तरायण; पोंगल; मकर संक्रांति; माघ बिहू"),
            ("2018-01-15", "कनुमा; तिरुवल्लुवर दिवस; वासी उत्तरायण"),
            ("2018-01-16", "उझावर थिरुनल; संत जोसेफ वाज़ दिवस"),
            ("2018-01-17", "शिल्पी दिवस"),
            ("2018-01-18", "सोनम लोछार"),
            ("2018-01-20", "गेंद सिंह शहीदी दिवस"),
            ("2018-01-21", "हेमू कालाणी शहीदी दिवस"),
            ("2018-01-22", "बसंत पंचमी / श्री पंचमी; सतगुरु राम सिंह जयंती; सर छोटू राम जयंती"),
            ("2018-01-23", "नेताजी सुभाष चंद्र बोस जयंती"),
            ("2018-01-24", "कर्पूरी ठाकुर जयंती"),
            ("2018-01-25", "राज्य स्थापना दिवस"),
            ("2018-01-26", "गणतंत्र दिवस"),
            ("2018-01-31", "गुरु रविदास का जन्मदिन; मे-डाम-मे-फी"),
            ("2018-02-10", "स्वामी दयानंद सरस्वती जयंती"),
            ("2018-02-13", "महाशिवरात्रि"),
            ("2018-02-15", "लुई नगाई नी"),
            ("2018-02-19", "छत्रपति शिवाजी महाराज जयंती; शिवाजी जयंती"),
            ("2018-02-20", "जोमी नामनी; राज्य स्थापना दिवस"),
            ("2018-02-23", "गाडगे महाराज जयंती"),
            ("2018-02-25", "खिलाड़ियों का दिवस"),
            ("2018-02-26", "अखिल सिक्किम खास छेत्री बहुन कल्याण संघ का स्थापना दिवस"),
            ("2018-03-01", "डोला पूर्णिमा; दोलयात्रा; होलिका दहन"),
            ("2018-03-02", "चापचर कुट; होला मोहल्ला; होली"),
            ("2018-03-08", "अंतर्राष्ट्रीय महिला दिवस"),
            ("2018-03-18", "उगादि; गुड़ी पड़वा; चेटी चंड; चैत्र शुक्लादि; प्रथम नवरात्र"),
            ("2018-03-20", "भगवान मीनेश जयंती; वीरांगना अवंतीबाई शहीदी दिवस"),
            ("2018-03-21", "नौरोज़"),
            ("2018-03-23", "शहीद-ए-आज़म भगत सिंह, सुखदेव और राजगुरु शहीदी दिवस"),
            ("2018-03-25", "रामनवमी"),
            ("2018-03-29", "महावीर जयंती; मॉन्डी गुरुवार"),
            ("2018-03-30", "गुड फ्राइडे; हाटकेश्वर जयंती"),
            ("2018-03-31", "पवित्र शनिवार; हनुमान जयंती"),
            ("2018-04-01", "ईस्टर रविवार; उत्कल दिवस; हज़रत अली का जन्मदिन"),
            ("2018-04-02", "ईस्टर सोमवार"),
            ("2018-04-05", "बाबू जगजीवन राम जयंती; महर्षि कश्यप और महाराज निषाद राज गुह जयंती"),
            ("2018-04-08", "गुरु नाभा दास जयंती"),
            ("2018-04-11", "महात्मा ज्योतिबा फुले जयंती"),
            ("2018-04-12", "श्री वल्लभाचार्य जयंती"),
            (
                "2018-04-14",
                "डॉ. बी.आर. आम्बेडकर जयंती; पुत्ताण्डु; बैसाखी; बोहाग बिहू; महा विषुव संक्रांति;"
                " मेषदी (तमिल नव वर्ष दिवस); विशु; वैसाखी; शब-ए-मेराज (अनुमानित)",
            ),
            ("2018-04-15", "पोहेला बोइशाख; बोहाग बिहू; विषु (दूसरा दिन); वैसाखडी; हिमाचल दिवस"),
            ("2018-04-16", "बोहाग बिहू"),
            ("2018-04-17", "चंद्रशेखर जयंती"),
            ("2018-04-18", "अक्षय तृतीया; गुरुदेव कालिचरण ब्रह्म जयंती; भगवान श्री परशुराम जयंती"),
            ("2018-04-20", "आदि शंकराचार्य जयंती"),
            ("2018-04-21", "गारिया पूजा; सती साधनी दिवस"),
            ("2018-04-23", "खोंगजोम दिवस"),
            ("2018-04-30", "बुद्ध पूर्णिमा"),
            ("2018-05-01", "मई दिवस; मजदूर दिवस; महाराष्ट्र दिवस"),
            ("2018-05-03", "वीर केसरी चंद शहीदी दिवस"),
            ("2018-05-09", "गुरु रवींद्रनाथ जयंती; रवींद्रनाथ टैगोर जयंती"),
            ("2018-05-16", "सिक्किम राज्य दिवस"),
            ("2018-05-29", "दिवंगत तेनजिंग नोर्गे शेरपा जयंती"),
            ("2018-06-08", "यीशु के पवित्र हृदय का पर्व"),
            ("2018-06-15", "जमात-उल-विदा; यंग मिज़ो एसोसिएशन दिवस"),
            ("2018-06-16", "ईद-उल-फितर; महाराणा प्रताप जयंती"),
            ("2018-06-17", "गुरु अर्जन देव शहीदी दिवस"),
            ("2018-06-20", "विष्णु प्रसाद राभा की पुण्यतिथि"),
            ("2018-06-21", "महेश नवमी"),
            ("2018-06-24", "निर्जला एकादशी; वीरांगना दुर्गावती शहीदी दिवस"),
            ("2018-06-27", "महाराज रणजीत सिंह पुण्यतिथि"),
            ("2018-06-28", "संत कबीर जयंती"),
            ("2018-06-30", "रेमना नी; हुल दिवस"),
            ("2018-07-06", "दलाई लामा जयंती; मिज़ो हमेइच्हे इंसुइहखाम पॉल दिवस"),
            ("2018-07-13", "भानु जयंती"),
            ("2018-07-14", "रथ यात्रा"),
            ("2018-07-16", "हरेला"),
            ("2018-07-17", "यू तिरोत सिंह की पुण्यतिथि"),
            ("2018-07-21", "खारची पूजा"),
            ("2018-07-27", "गुरु पूर्णिमा; सारथी दिवस"),
            ("2018-07-31", "शहीद ऊधम सिंह शहीदी दिवस"),
            ("2018-08-04", "केर पूजा"),
            ("2018-08-06", "बोनालु"),
            ("2018-08-09", "आदिवासी लोगों का अंतर्राष्ट्रीय दिवस"),
            ("2018-08-11", "कर्कटक वावु; हरेली"),
            ("2018-08-13", "दुर्गादास राठौड़ जयंती; देशभक्त दिवस"),
            ("2018-08-15", "नाग पंचमी; स्वतंत्रता दिवस"),
            ("2018-08-16", "पुडुचेरी डी ज्यूर स्थानांतरण दिवस"),
            ("2018-08-17", "तुलसीदास जयंती; पारसी नव वर्ष; पारसी नव वर्ष (शहंशाही)"),
            ("2018-08-19", "महाराजा बीर बिक्रम किशोर माणिक्य बहादुर जयंती"),
            ("2018-08-20", "नेपाली भाषा मान्यता दिवस"),
            ("2018-08-22", "ईद-उल-ज़ुहा (बकरीद)"),
            ("2018-08-24", "ओणम (पहला दिन); वरलक्ष्मी व्रतम"),
            ("2018-08-25", "ओणम; ओणम (दूसरा दिन)"),
            ("2018-08-26", "ओणम (तीसरा दिन); रक्षाबंधन"),
            ("2018-08-27", "ओणम (चौथा दिन); श्री नारायण गुरु जयंती"),
            ("2018-08-28", "अय्यंकाली जयंती"),
            ("2018-08-30", "ईद-ए-गदीर (अनुमानित)"),
            ("2018-09-01", "हरछठ"),
            ("2018-09-03", "जन्माष्टमी (वैष्णव)"),
            ("2018-09-11", "खेजड़ली शहीदी दिवस"),
            ("2018-09-12", "सारागढ़ी दिवस; हरतालिका तीज"),
            ("2018-09-13", "गणेश चतुर्थी; गणेश चतुर्थी / विनायक चतुर्थी"),
            ("2018-09-14", "गणेश चतुर्थी (दूसरा दिन); संवत्सरी दिवस"),
            ("2018-09-17", "विश्वकर्मा पूजा"),
            ("2018-09-20", "करमा पूजा; डोल ग्यारस"),
            ("2018-09-21", "मुहर्रम; श्री नारायण गुरु की पुण्यतिथि"),
            ("2018-09-23", "महाराजा हरि सिंह जयंती; हरियाणा के युद्ध वीरों का शहीदी दिवस"),
            ("2018-09-24", "अनंत चतुर्दशी"),
            ("2018-09-28", "भगत सिंह जयंती"),
            ("2018-10-02", "महात्मा गांधी जयंती"),
            ("2018-10-05", "दिवंगत नर बहादुर भंडारी जयंती"),
            ("2018-10-08", "बथुकम्मा; महालया; सर्व पितृ मोक्ष अमावस्या"),
            ("2018-10-10", "महाराज अग्रसेन जयंती; मेरा चाओरेन हौबा; शारदीय नवरात्रि"),
            ("2018-10-16", "दशहरा (सप्तमी); बाबा बंदा सिंह बहादुर जयंती; महासप्तमी"),
            (
                "2018-10-17",
                "आयुध पूजा; दशहरा (महानवमी); दशहरा (महाष्टमी); दुर्गाष्टमी; महानवमी; महाष्टमी",
            ),
            ("2018-10-19", "दशहरा; विजयादशमी"),
            (
                "2018-10-24",
                "महर्षि वाल्मीकि जयंती; महाराज अजमोढ़ देव जयंती; संत गुरु टेकचंद महाराज समाधि उत्सव",
            ),
            ("2018-10-26", "विलय दिवस"),
            ("2018-10-27", "करक चतुर्थी (करवा चौथ); करवा चौथ"),
            ("2018-10-30", "चेहल्लुम (अनुमानित)"),
            ("2018-10-31", "आचार्य नरेंद्र देव जयंती; सरदार वल्लभभाई पटेल जयंती"),
            ("2018-11-01", "कर्नाटक राज्योत्सव; कुट; नया पंजाब दिवस; पुडुचेरी मुक्ति दिवस; हरियाणा दिवस"),
            ("2018-11-02", "सर्व आत्माओं का दिवस"),
            ("2018-11-06", "काली पूजा; दीपावली (दक्षिण भारत); नरक चतुर्दशी"),
            ("2018-11-07", "दिवाली (दीपावली)"),
            ("2018-11-08", "गुजराती नव वर्ष; गोवर्धन पूजा; दीवाली (बलि प्रतिपदा); विश्वकर्मा दिवस"),
            ("2018-11-09", "चित्रगुप्त जयंती; भाई दूज; वांगला उत्सव"),
            ("2018-11-13", "छठ पूजा; प्रतिहार षष्ठी या सूर्य षष्ठी (छठ पूजा)"),
            ("2018-11-15", "जनजातीय गौरव दिवस; बिरसा मुंडा जयंती"),
            ("2018-11-16", "करतार सिंह सराभा शहीदी दिवस; वीरांगना ऊदा देवी शहीदी दिवस"),
            ("2018-11-21", "मिलाद-उन-नबी"),
            ("2018-11-22", "देव दीपावली"),
            ("2018-11-23", "गुरु नानक जयंती; पुट्टपर्थी के सत्य साई बाबा जयंती; सेंग कुट स्नेम"),
            ("2018-11-24", "गुरु तेग बहादुर का शहीदी दिवस; लाचित दिवस"),
            ("2018-12-01", "शहीद वीर नारायण सिंह शहीदी दिवस; स्वदेशी आस्था दिवस"),
            ("2018-12-02", "असम दिवस"),
            ("2018-12-03", "राजेंद्र प्रसाद जयंती; विश्व दिव्यांग दिवस; संत फ्रांसिस जेवियर का पर्व"),
            ("2018-12-08", "मरियम के निष्कलंक गर्भाधान का पर्व"),
            ("2018-12-10", "शहीदी दिवस"),
            ("2018-12-12", "नूपी-लाल; पा टोगन नेंगमिंजा संगमा की पुण्यतिथि"),
            ("2018-12-18", "गुरु घासीदास जयंती; यू सोसो थामा की पुण्यतिथि"),
            ("2018-12-19", "गोवा मुक्ति दिवस"),
            ("2018-12-22", "दत्तात्रेय जयंती"),
            ("2018-12-23", "चौधरी चरण सिंह जयंती"),
            ("2018-12-24", "क्रिसमस की पूर्व संध्या; क्रिसमस पर्व"),
            ("2018-12-25", "क्रिसमस"),
            (
                "2018-12-26",
                "क्रिसमस के बाद का दिन; क्रिसमस पर्व; जोड़ मेला फतेहगढ़ साहिब; बॉक्सिंग डे; "
                "लिंगरी निकी सी डोनी पोलो युल्लो; शहीद ऊधम सिंह जयंती",
            ),
            ("2018-12-27", "क्रिसमस के बाद का दिन (तीसरा दिन); क्रिसमस पर्व; जोड़ मेला फतेहगढ़ साहिब"),
            ("2018-12-28", "क्रिसमस के बाद का दिन (चौथा दिन); जोड़ मेला फतेहगढ़ साहिब"),
            (
                "2018-12-30",
                "तामु लोछार; नेताजी सुभाष चंद्र बोस द्वारा स्वतंत्र भारत में प्रथम ध्वजारोहण; यू "
                "कियांग नोंगबह की पुण्यतिथि",
            ),
            ("2018-12-31", "नववर्ष की पूर्व संध्या"),
        )

    def test_l10n_kn(self):
        self.assertLocalizedHolidays(
            "kn",
            ("2018-01-01", "ಹೊಸ ವರ್ಷದ ದಿನ"),
            ("2018-01-02", "ಛೇರ್ಛೇರಾ; ಮನ್ನಂ ಜಯಂತಿ; ಮಾ ಶಾಕಂಭರಿ ಜಯಂತಿ; ಹೊಸ ವರ್ಷದ ನಂತರದ ದಿನ"),
            ("2018-01-03", "ಸಾವಿತ್ರಿಬಾಯಿ ಫುಲೆ ಜಯಂತಿ"),
            ("2018-01-06", "ಮಹರ್ಷಿ ಗುರು ಗೋಕುಲದಾಸ್ ಜಯಂತಿ"),
            ("2018-01-09", "ಮಹಾರಾಜ ಗಂಭೀರ್ ಸಿಂಗ್ ಅವರ ಪುಣ್ಯತಿಥಿ"),
            ("2018-01-11", "ಮಿಷನರಿ ದಿನ"),
            ("2018-01-12", "ಸ್ವಾಮಿ ವಿವೇಕಾನಂದ ಜಯಂತಿ"),
            ("2018-01-13", "ಭೋಗಿ; ಲೋಹ್ರಿ"),
            ("2018-01-14", "ಉತ್ತರಾಯಣ; ಪೊಂಗಲ್; ಮಕರ ಸಂಕ್ರಾಂತಿ; ಮಾಘ್ ಬಿಹು"),
            ("2018-01-15", "ಕನುಮ; ತಿರುವಳ್ಳುವರ್ ದಿನೋತ್ಸವ; ವಾಸಿ ಉತ್ತರಾಯಣ"),
            ("2018-01-16", "ಉಳವರ್ ತಿರುನಾಲ್; ಸಂತ ಜೋಸೆಫ್ ವಾಜ್ ದಿನ"),
            ("2018-01-17", "ಶಿಲ್ಪಿ ದಿನ"),
            ("2018-01-18", "ಸೋನಂ ಲೋಛಾರ್"),
            ("2018-01-20", "ಗೆಂದ್ ಸಿಂಗ್ ಶಹೀದಿ ದಿನ"),
            ("2018-01-21", "ಹೇಮು ಕಲಾನಿ ಶಹೀದಿ ದಿನ"),
            ("2018-01-22", "ವಸಂತ ಪಂಚಮಿ / ಶ್ರೀ ಪಂಚಮಿ; ಸತ್ಗುರು ರಾಮ್ ಸಿಂಗ್ ಜಯಂತಿ; ಸರ್ ಛೋಟು ರಾಮ್ ಜಯಂತಿ"),
            ("2018-01-23", "ನೇತಾಜಿ ಸುಭಾಷ್ ಚಂದ್ರ ಬೋಸ್ ಜಯಂತಿ"),
            ("2018-01-24", "ಕರ್ಪೂರಿ ಠಾಕೂರ್ ಜಯಂತಿ"),
            ("2018-01-25", "ರಾಜ್ಯ ಸ್ಥಾಪನಾ ದಿನ"),
            ("2018-01-26", "ಗಣರಾಜ್ಯೋತ್ಸವ"),
            ("2018-01-31", "ಗುರು ರವಿದಾಸರ ಜನ್ಮದಿನ; ಮೇ-ಡಾಮ್-ಮೇ-ಫಿ"),
            ("2018-02-10", "ಸ್ವಾಮಿ ದಯಾನಂದ ಸರಸ್ವತಿ ಜಯಂತಿ"),
            ("2018-02-13", "ಮಹಾ ಶಿವರಾತ್ರಿ"),
            ("2018-02-15", "ಲುಯಿ ನ್ಗಾಯಿ ನಿ"),
            ("2018-02-19", "ಛತ್ರಪತಿ ಶಿವಾಜಿ ಮಹಾರಾಜ್ ಜಯಂತಿ; ಶಿವಾಜಿ ಜಯಂತಿ"),
            ("2018-02-20", "ಜೋಮಿ ನಾಮ್ನಿ; ರಾಜ್ಯ ಸ್ಥಾಪನಾ ದಿನ"),
            ("2018-02-23", "ಗಾಡ್ಗೆ ಮಹಾರಾಜ್ ಜಯಂತಿ"),
            ("2018-02-25", "ಆಟಗಾರರ ದಿನ"),
            ("2018-02-26", "ಅಖಿಲ ಸಿಕ್ಕಿಂ ಖಾಸ್ ಛೆಟ್ರಿ ಬಹುನ್ ಕಲ್ಯಾಣ ಸಂಘದ ಸಂಸ್ಥಾಪನಾ ದಿನ"),
            ("2018-03-01", "ದೋಲಯಾತ್ರೆ; ದೋಲಾ ಪೂರ್ಣಿಮೆ; ಹೋಲಿಕಾ ದಹನ್"),
            ("2018-03-02", "ಚಾಪ್ಚರ್ ಕುಟ್; ಹೋಲಾ ಮೊಹಲ್ಲಾ; ಹೋಳಿ ಹಬ್ಬ"),
            ("2018-03-08", "ಅಂತರರಾಷ್ಟ್ರೀಯ ಮಹಿಳಾ ದಿನ"),
            ("2018-03-18", "ಗುಡಿ ಪಾಡ್ವ; ಚೇಟಿ ಚಂದ್; ಚೈತ್ರ ಸುಕ್ಲಾಡಿ; ಮೊದಲ ನವರಾತ್ರಿ; ಯುಗಾದಿ ಹಬ್ಬ"),
            ("2018-03-20", "ಭಗವಾನ್ ಮೀನೇಶ್ ಜಯಂತಿ; ವೀರಾಂಗನಾ ಅವಂತಿಬಾಯಿ ಶಹೀದಿ ದಿನ"),
            ("2018-03-21", "ನೌರೋಜ್"),
            ("2018-03-23", "ಶಹೀದ್-ಎ-ಆಝಂ ಭಗತ್ ಸಿಂಗ್, ಸುಖದೇವ್ ಮತ್ತು ರಾಜಗುರು ಶಹೀದಿ ದಿನ"),
            ("2018-03-25", "ಶ್ರೀ ರಾಮನವಮಿ"),
            ("2018-03-29", "ಮಹಾವೀರ ಜಯಂತಿ; ಮಾಂಡಿ ಗುರುವಾರ"),
            ("2018-03-30", "ಗುಡ್ ಫ್ರೈಡೆ; ಹಾಟಕೇಶ್ವರ ಜಯಂತಿ"),
            ("2018-03-31", "ಪವಿತ್ರ ಶನಿವಾರ; ಹನುಮಾನ್ ಜಯಂತಿ"),
            ("2018-04-01", "ಈಸ್ಟರ್ ಭಾನುವಾರ; ಉತ್ಕಲ ದಿನ; ಹಜರತ್ ಅಲಿಯವರ ಜನ್ಮದಿನ"),
            ("2018-04-02", "ಈಸ್ಟರ್ ಸೋಮವಾರ"),
            ("2018-04-05", "ಬಾಬು ಜಗಜೀವನ್ ರಾಮ್ ಜಯಂತಿ; ಮಹರ್ಷಿ ಕಶ್ಯಪ ಮತ್ತು ಮಹಾರಾಜ ನಿಷಾದ್ ರಾಜ್ ಗ್ರಹ ಜಯಂತಿ"),
            ("2018-04-08", "ಗುರು ನಾಭಾ ದಾಸ್ ಜಯಂತಿ"),
            ("2018-04-11", "ಮಹಾತ್ಮ ಜ್ಯೋತಿಬಾ ಫುಲೆ ಜಯಂತಿ"),
            ("2018-04-12", "ಶ್ರೀ ವಲ್ಲಭಾಚಾರ್ಯ ಜಯಂತಿ"),
            (
                "2018-04-14",
                "ಡಾ ಬಿ.ಆರ್.ಅಂಬೇಡ್ಕರ್ ಜಯಂತಿ; ಪುತ್ತಾಂಡು; ಬೋಹಾಗ್ ಬಿಹು; ಮಹಾ ವಿಷುವ ಸಂಕ್ರಾಂತಿ; ಮೇಷಾದಿ "
                "(ತಮಿಳು ಹೊಸ ವರ್ಷದ ದಿನ); ವಿಷು; ವೈಶಾಖಿ; ವೈಸಾಖಿ; ಶಬ್-ಎ-ಮಿರಾಜ್ (ಅಂದಾಜು)",
            ),
            ("2018-04-15", "ಪೊಹೆಲಾ ಬೊಯಿಶಾಖ್; ಬೋಹಾಗ್ ಬಿಹು; ವಿಷು (2ನೇ ದಿನ); ವೈಶಾಖಾದಿ; ಹಿಮಾಚಲ್ ದಿನೋತ್ಸವ"),
            ("2018-04-16", "ಬೋಹಾಗ್ ಬಿಹು"),
            ("2018-04-17", "ಚಂದ್ರಶೇಖರ್ ಜಯಂತಿ"),
            ("2018-04-18", "ಅಕ್ಷಯ ತೃತೀಯೆ; ಗುರುದೇವ ಕಾಲಿಚರಣ ಬ್ರಹ್ಮ ಜಯಂತಿ; ಭಗವಾನ್ ಶ್ರೀ ಪರಶುರಾಮ ಜಯಂತಿ"),
            ("2018-04-20", "ಆದಿ ಶಂಕರಾಚಾರ್ಯ ಜಯಂತಿ"),
            ("2018-04-21", "ಗಾರಿಯಾ ಪೂಜೆ; ಸತಿ ಸಾಧನಿ ದಿನ"),
            ("2018-04-23", "ಖೋಂಗ್ಜೋಮ್ ದಿನ"),
            ("2018-04-30", "ಬುದ್ಧ ಪೂರ್ಣಿಮೆ"),
            ("2018-05-01", "ಕಾರ್ಮಿಕರ ದಿನ; ಮಹಾರಾಷ್ಟ್ರ ದಿನೋತ್ಸವ; ಮೇ ದಿನ"),
            ("2018-05-03", "ವೀರ ಕೇಸರಿ ಚಂದ್ ಶಹೀದಿ ದಿನ"),
            ("2018-05-09", "ಗುರು ರವೀಂದ್ರನಾಥ್ ಜಯಂತಿ; ರವೀಂದ್ರನಾಥ ಟ್ಯಾಗೋರ್ ಜಯಂತಿ"),
            ("2018-05-16", "ಸಿಕ್ಕಿಂ ರಾಜ್ಯ ದಿನೋತ್ಸವ"),
            ("2018-05-29", "ದಿವಂಗತ ತೆನ್ಜಿಂಗ್ ನಾರ್ಗೇ ಶೆರ್ಪಾ ಜಯಂತಿ"),
            ("2018-06-08", "ಯೇಸುವಿನ ಪವಿತ್ರ ಹೃದಯದ ಹಬ್ಬ"),
            ("2018-06-15", "ಜಮಾತ್-ಉಲ್-ವಿದಾ; ಯಂಗ್ ಮಿಜೋ ಅಸೋಸಿಯೇಷನ್ ದಿನ"),
            ("2018-06-16", "ಈದ್-ಉಲ್-ಫಿತರ್; ಮಹಾರಾಣಾ ಪ್ರತಾಪ್ ಜಯಂತಿ"),
            ("2018-06-17", "ಗುರು ಅರ್ಜನ್ ದೇವ್ ಶಹೀದಿ ದಿನ"),
            ("2018-06-20", "ವಿಷ್ಣು ಪ್ರಸಾದ್ ರಾಭಾ ಅವರ ಪುಣ್ಯತಿಥಿ"),
            ("2018-06-21", "ಮಹೇಶ್ ನವಮಿ"),
            ("2018-06-24", "ನಿರ್ಜಲ ಏಕಾದಶಿ; ವೀರಾಂಗನಾ ದುರ್ಗಾವತಿ ಶಹೀದಿ ದಿನ"),
            ("2018-06-27", "ಮಹಾರಾಜ ರಣಜಿತ್ ಸಿಂಗ್ ಪುಣ್ಯತಿಥಿ"),
            ("2018-06-28", "ಸಂತ ಕಬೀರ ಜಯಂತಿ"),
            ("2018-06-30", "ರೆಮ್ನಾ ನಿ; ಹುಲ್ ದಿವಸ್"),
            ("2018-07-06", "ದಲೈ ಲಾಮಾ ಜಯಂತಿ; ಮಿಜೋ ಹ್ಮೇಇಚ್ಹೆ ಇನ್ಸುಇಹ್ಖಾಮ್ ಪಾವಲ್ ದಿನ"),
            ("2018-07-13", "ಭಾನು ಜಯಂತಿ"),
            ("2018-07-14", "ರಥ ಯಾತ್ರೆ"),
            ("2018-07-16", "ಹರೇಲಾ"),
            ("2018-07-17", "ಯು ತಿರೋತ್ ಸಿಂಗ್ ಅವರ ಪುಣ್ಯತಿಥಿ"),
            ("2018-07-21", "ಖಾರ್ಚಿ ಪೂಜೆ"),
            ("2018-07-27", "ಗುರು ಪೂರ್ಣಿಮೆ; ಚಾಲಕರ ದಿನ"),
            ("2018-07-31", "ಶಹೀದ್ ಉದಮ್ ಸಿಂಗ್ ಶಹೀದಿ ದಿನ"),
            ("2018-08-04", "ಕೇರ್ ಪೂಜೆ"),
            ("2018-08-06", "ಬೋನಾಲು"),
            ("2018-08-09", "ಆದಿವಾಸಿ ಜನರ ಅಂತರರಾಷ್ಟ್ರೀಯ ದಿನ"),
            ("2018-08-11", "ಕರ್ಕಟಕ ವಾವು; ಹರೇಲಿ"),
            ("2018-08-13", "ದುರ್ಗಾದಾಸ್ ರಾಠೋಡ್ ಜಯಂತಿ; ದೇಶಭಕ್ತರ ದಿನ"),
            ("2018-08-15", "ನಾಗ ಪಂಚಮಿ; ಸ್ವಾತಂತ್ರ್ಯ ದಿನಾಚರಣೆ"),
            ("2018-08-16", "ಪುದುಚ್ಚೇರಿ ಕಾನೂನು ಹಸ್ತಾಂತರ ದಿನೋತ್ಸವ"),
            ("2018-08-17", "ತುಳಸಿದಾಸ ಜಯಂತಿ; ಪಾರ್ಸಿ ಹೊಸ ವರ್ಷ; ಪಾರ್ಸಿ ಹೊಸ ವರ್ಷ (ಶಹನ್ಶಾಹಿ)"),
            ("2018-08-19", "ಮಹಾರಾಜ ಬಿರ್ ಬಿಕ್ರಮ್ ಕಿಶೋರ್ ಮಾಣಿಕ್ಯ ಬಹಾದೂರ್ ಜಯಂತಿ"),
            ("2018-08-20", "ನೇಪಾಳಿ ಭಾಷಾ ಮಾನ್ಯತಾ ದಿನ"),
            ("2018-08-22", "ಈದ್-ಉಲ್-ಜುಹಾ (ಬಕ್ರೀದ್)"),
            ("2018-08-24", "ಓಣಂ (ಮೊದಲನೇ ದಿನ); ವರಲಕ್ಷ್ಮೀ ವ್ರತ"),
            ("2018-08-25", "ಓಣಂ; ಓಣಂ (ಎರಡನೇ ದಿನ)"),
            ("2018-08-26", "ಓಣಂ (ಮೂರನೇ ದಿನ); ರಕ್ಷಾ ಬಂಧನ"),
            ("2018-08-27", "ಓಣಂ (ನಾಲ್ಕನೇ ದಿನ); ಶ್ರೀ ನಾರಾಯಣ ಗುರು ಜಯಂತಿ"),
            ("2018-08-28", "ಅಯ್ಯಂಕಾಳಿ ಜಯಂತಿ"),
            ("2018-08-30", "ಈದ್-ಎ-ಘದೀರ್ (ಅಂದಾಜು)"),
            ("2018-09-01", "ಹರ್ಛಠ್"),
            ("2018-09-03", "ಜನ್ಮಾಷ್ಟಮಿ (ವೈಷ್ಣವ)"),
            ("2018-09-11", "ಖೇಜರ್ಲಿ ಶಹೀದಿ ದಿನ"),
            ("2018-09-12", "ಸಾರಾಗಢಿ ದಿನ; ಹರತಾಲಿಕಾ ತೀಜ್"),
            ("2018-09-13", "ಗಣೇಶ ಚತುರ್ಥಿ; ಗಣೇಶ ಚತುರ್ಥಿ / ವಿನಾಯಕ ಚತುರ್ಥಿ"),
            ("2018-09-14", "ಗಣೇಶ ಚತುರ್ಥಿ (ಎರಡನೇ ದಿನ); ಸಂವತ್ಸರಿ ದಿನ"),
            ("2018-09-17", "ವಿಶ್ವಕರ್ಮ ಪೂಜೆ"),
            ("2018-09-20", "ಕರ್ಮ ಪೂಜೆ; ಡೋಲ್ ಗ್ಯಾರಸ್"),
            ("2018-09-21", "ಮೊಹರಂ; ಶ್ರೀ ನಾರಾಯಣ ಗುರುಗಳ ಪುಣ್ಯತಿಥಿ"),
            ("2018-09-23", "ಮಹಾರಾಜ ಹರಿ ಸಿಂಗ್ ಜಯಂತಿ; ಹರಿಯಾಣದ ಯುದ್ಧ ವೀರರ ಶಹೀದಿ ದಿನ"),
            ("2018-09-24", "ಅನಂತ ಚತುರ್ಧಶಿ"),
            ("2018-09-28", "ಭಗತ್ ಸಿಂಗ್ ಜಯಂತಿ"),
            ("2018-10-02", "ಮಹಾತ್ಮ ಗಾಂಧಿ ಜಯಂತಿ"),
            ("2018-10-05", "ದಿವಂಗತ ನರ್ ಬಹಾದುರ್ ಭಂಡಾರಿ ಜಯಂತಿ"),
            ("2018-10-08", "ಬತುಕಮ್ಮ; ಮಹಾಲಯ; ಸರ್ವ ಪಿತೃ ಮೋಕ್ಷ ಅಮಾವಾಸ್ಯೆ"),
            ("2018-10-10", "ಮಹಾರಾಜ ಅಗ್ರಸೇನ್ ಜಯಂತಿ; ಮೇರಾ ಚಾಓರೆನ್ ಹೌಬಾ; ಶಾರದ ನವರಾತ್ರಿ"),
            ("2018-10-16", "ದಸರಾ (ಸಪ್ತಮಿ); ಬಾಬಾ ಬಂದಾ ಸಿಂಗ್ ಬಹಾದೂರ್ ಜಯಂತಿ; ಮಹಾಸಪ್ತಮಿ"),
            ("2018-10-17", "ಆಯುಧ ಪೂಜೆ; ದಸರಾ (ಮಹಾನವಮಿ); ದಸರಾ (ಮಹಾಷ್ಟಮಿ); ದುರ್ಗಾಷ್ಟಮಿ; ಮಹಾನವಮಿ; ಮಹಾಷ್ಟಮಿ"),
            ("2018-10-19", "ವಿಜಯದಶಮಿ"),
            (
                "2018-10-24",
                "ಮಹರ್ಷಿ ವಾಲ್ಮೀಕಿ ಜಯಂತಿ; ಮಹಾರಾಜ ಅಜ್ಮೋಢ್ ದೇವ್ ಜಯಂತಿ; ಸಂತ ಗುರು ಟೇಕ್ಚಂದ್ ಮಹಾರಾಜ್ ಸಮಾಧಿ ಉತ್ಸವ",
            ),
            ("2018-10-26", "ವಿಲೀನ ದಿನ"),
            ("2018-10-27", "ಕರಕ ಚತುರ್ಥಿ (ಕರ್ವಾ ಚೌತ್); ಕರ್ವಾ ಚೌತ್"),
            ("2018-10-30", "ಚೆಹ್ಲುಮ್ (ಅಂದಾಜು)"),
            ("2018-10-31", "ಆಚಾರ್ಯ ನರೇಂದ್ರ ದೇವ್ ಜಯಂತಿ; ಸರ್ದಾರ್ ವಲ್ಲಭಭಾಯಿ ಪಟೇಲ್ ಜಯಂತಿ"),
            ("2018-11-01", "ಕರ್ನಾಟಕ ರಾಜ್ಯೋತ್ಸವ; ಕುಟ್; ಪುದುಚ್ಚೇರಿ ವಿಮೋಚನ ದಿನೋತ್ಸವ; ಹರ್ಯಾಣ ದಿನ; ಹೊಸ ಪಂಜಾಬ್ ದಿನೋತ್ಸವ"),
            ("2018-11-02", "ಎಲ್ಲಾ ಆತ್ಮಗಳ ದಿನ"),
            ("2018-11-06", "ಕಾಳಿ ಪೂಜೆ; ದೀಪಾವಳಿ (ದಕ್ಷಿಣ ಭಾರತ); ನರಕ ಚತುರ್ದಶಿ"),
            ("2018-11-07", "ದೀಪಾವಳಿ"),
            ("2018-11-08", "ಗುಜರಾತಿ ಹೊಸ ವರ್ಷ; ಗೋವರ್ಧನ ಪೂಜೆ; ದೀಪಾವಳಿ (ಬಲಿ ಪಾಡ್ಯಮಿ); ವಿಶ್ವಕರ್ಮ ದಿನ"),
            ("2018-11-09", "ಚಿತ್ರಗುಪ್ತ ಜಯಂತಿ; ಭಾಯಿ ದೂಜ್; ವಾಂಗಲಾ ಹಬ್ಬ"),
            ("2018-11-13", "ಛಠ್ ಪೂಜೆ; ಪ್ರತಿಹಾರ ಷಷ್ಠಿ ಅಥವಾ ಸೂರ್ಯ ಷಷ್ಠಿ (ಛಠ್ ಪೂಜೆ)"),
            ("2018-11-15", "ಆದಿವಾಸಿ ಗೌರವ ದಿನ; ಬಿರ್ಸಾ ಮುಂಡಾ ಜಯಂತಿ"),
            ("2018-11-16", "ಕರ್ತಾರ್ ಸಿಂಗ್ ಸರಾಭಾ ಶಹೀದಿ ದಿನ; ವೀರಾಂಗನಾ ಊದಾ ದೇವಿ ಶಹೀದಿ ದಿನ"),
            ("2018-11-21", "ಈದ್-ಮಿಲಾದ್"),
            ("2018-11-22", "ದೇವ ದೀಪಾವಳಿ"),
            ("2018-11-23", "ಗುರು ನಾನಕ್ ಜಯಂತಿ; ಪುಟ್ಟಪರ್ತಿಯ ಸತ್ಯ ಸಾಯಿ ಬಾಬಾ ಜಯಂತಿ; ಸೆಂಗ್ ಕುಟ್ ಸ್ನೆಮ್"),
            ("2018-11-24", "ಗುರು ತೇಜ್ ಬಹದ್ದೂರ್ ಅವರ ಹುತಾತ್ಮ ದಿನ; ಲಾಚಿತ್ ದಿನ"),
            ("2018-12-01", "ಶಹೀದ್ ವೀರ ನಾರಾಯಣ್ ಸಿಂಗ್ ಶಹೀದಿ ದಿನ; ಸ್ಥಳೀಯ ನಂಬಿಕೆ ದಿನ"),
            ("2018-12-02", "ಅಸ್ಸಾಂ ದಿನ"),
            ("2018-12-03", "ರಾಜೇಂದ್ರ ಪ್ರಸಾದ್ ಜಯಂತಿ; ವಿಶ್ವ ದಿವ್ಯಾಂಗ ದಿನ; ಸಂತ ಫ್ರಾನ್ಸಿಸ್ ಜೇವಿಯರ್ ಅವರ ಹಬ್ಬ"),
            ("2018-12-08", "ಮರಿಯಳ ನಿರ್ಮಲ ಗರ್ಭಧಾರಣೆಯ ಹಬ್ಬ"),
            ("2018-12-10", "ಶಹೀದಿ ದಿನ"),
            ("2018-12-12", "ನುಪಿ-ಲಾಲ್; ಪಾ ಟೋಗನ್ ನೆಂಗ್ಮಿಂಜಾ ಸಂಗ್ಮಾ ಅವರ ಪುಣ್ಯತಿಥಿ"),
            ("2018-12-18", "ಗುರು ಘಾಸಿದಾಸ್ ಜಯಂತಿ; ಯು ಸೋಸೊ ಥಾಮಾ ಅವರ ಪುಣ್ಯತಿಥಿ"),
            ("2018-12-19", "ಗೋವಾ ವಿಮೋಚನ ದಿನೋತ್ಸವ"),
            ("2018-12-22", "ದತ್ತಾತ್ರೇಯ ಜಯಂತಿ"),
            ("2018-12-23", "ಚೌಧರಿ ಚರಣ್ ಸಿಂಗ್ ಜಯಂತಿ"),
            ("2018-12-24", "ಕ್ರಿಸ್ಮಸ್ ಈವ್; ಕ್ರಿಸ್ಮಸ್ ಹಬ್ಬ"),
            ("2018-12-25", "ಕ್ರಿಸ್ಮಸ್"),
            (
                "2018-12-26",
                "ಕ್ರಿಸ್ಮಸ್ ನಂತರದ ದಿನ; ಕ್ರಿಸ್ಮಸ್ ಹಬ್ಬ; ಜೋರ್ ಮೇಳಾ ಫತೇಹಗಢ ಸಾಹಿಬ್; ಬಾಕ್ಸಿಂಗ್ ಡೇ; "
                "ಲಿಂಗ್ರಿ ನಿಕಿ ಸೀ ಡೋನಿ ಪೋಲೋ ಯುಲ್ಲೋ; ಶಹೀದ್ ಉದಮ್ ಸಿಂಗ್ ಜಯಂತಿ",
            ),
            ("2018-12-27", "ಕ್ರಿಸ್ಮಸ್ ನಂತರದ ದಿನ (ಮೂರನೇ ದಿನ); ಕ್ರಿಸ್ಮಸ್ ಹಬ್ಬ; ಜೋರ್ ಮೇಳಾ ಫತೇಹಗಢ ಸಾಹಿಬ್"),
            ("2018-12-28", "ಕ್ರಿಸ್ಮಸ್ ನಂತರದ ದಿನ (4ನೇ ದಿನ); ಜೋರ್ ಮೇಳಾ ಫತೇಹಗಢ ಸಾಹಿಬ್"),
            (
                "2018-12-30",
                "ತಾಮು ಲೋಛಾರ್; ನೇತಾಜಿ ಸುಭಾಷ್ ಚಂದ್ರ ಬೋಸ್ ಅವರಿಂದ ಸ್ವತಂತ್ರ ಭಾರತದ ಮೊದಲ ಧ್ವಜಾರೋಹಣ; ಯು "
                "ಕಿಯಾಂಗ್ ನಾಂಗ್ಬಾಹ್ ಅವರ ಪುಣ್ಯತಿಥಿ",
            ),
            ("2018-12-31", "ಹೊಸ ವರ್ಷದ ಮುನ್ನಾದಿನ"),
        )

    def test_l10n_ml(self):
        self.assertLocalizedHolidays(
            "ml",
            ("2018-01-01", "പുതുവത്സര ദിനം"),
            ("2018-01-02", "ഛേർഛേരാ; പുതുവത്സരത്തിന് ശേഷമുള്ള ദിവസം; മന്നം ജയന്തി; മാ ശാകംഭരി ജയന്തി"),
            ("2018-01-03", "സാവിത്രിബായി ഫുലെ ജയന്തി"),
            ("2018-01-06", "മഹർഷി ഗുരു ഗോകുൽദാസ് ജയന്തി"),
            ("2018-01-09", "മഹാരാജാ ഗംഭീർ സിങ്ങിന്റെ ചരമവാർഷികം"),
            ("2018-01-11", "മിഷനറി ദിനം"),
            ("2018-01-12", "സ്വാമി വിവേകാനന്ദ ജയന്തി"),
            ("2018-01-13", "ഭോഗി; ലോഹരി"),
            ("2018-01-14", "ഉത്തരായൻ; പൊങ്കൽ; മകര സംക്രാന്തി; മാഘ് ബിഹു"),
            ("2018-01-15", "കനുമ; തിരുവള്ളുവർ ദിനം; വാസി ഉത്തരായണം"),
            ("2018-01-16", "ഉഴവർ തിരുനാൾ; വിശുദ്ധ ജോസഫ് വാസ് ദിനം"),
            ("2018-01-17", "ശിൽപി ദിവസ്"),
            ("2018-01-18", "സോനം ലോഛാർ"),
            ("2018-01-20", "ഗേന്ദ് സിംഗിന്റെ ശഹീദ് ദിനം"),
            ("2018-01-21", "ഹേമു കലാനിയുടെ ശഹീദ് ദിനം"),
            ("2018-01-22", "വസന്ത പഞ്ചമി / ശ്രീ പഞ്ചമി; സത്ഗുരു റാം സിംഗ് ജയന്തി; സർ ഛോട്ടു റാം ജയന്തി"),
            ("2018-01-23", "നേതാജി സുഭാഷ് ചന്ദ്ര ബോസ് ജയന്തി"),
            ("2018-01-24", "കർപൂരി ഠാക്കൂർ ജയന്തി"),
            ("2018-01-25", "സംസ്ഥാന രൂപീകരണ ദിനം"),
            ("2018-01-26", "റിപ്പബ്ലിക് ദിനം"),
            ("2018-01-31", "ഗുരു രവി ദാസിന്റെ ജന്മദിനം; മേ-ഡാം-മേ-ഫി"),
            ("2018-02-10", "സ്വാമി ദയാനന്ദ സരസ്വതി ജയന്തി"),
            ("2018-02-13", "മഹാ ശിവരാത്രി"),
            ("2018-02-15", "ലുയി ങായി നി"),
            ("2018-02-19", "ഛത്രപതി ശിവാജി മഹാരാജ് ജയന്തി; ശിവാജി ജയന്തി"),
            ("2018-02-20", "സംസ്ഥാന രൂപീകരണ ദിനം; സോമി നാമ്നി"),
            ("2018-02-23", "ഗാഡ്ഗെ മഹാരാജ് ജയന്തി"),
            ("2018-02-25", "കളിക്കാരുടെ ദിനം"),
            ("2018-02-26", "അഖിൽ സിക്കിം ഖാസ് ഛേത്രി ബഹുൻ കല്യാൺ സംഘത്തിന്റെ സ്ഥാപക ദിനം"),
            ("2018-03-01", "ഡോള പൂർണിമ; ദോലയാത്ര; ഹോളിക ദഹൻ"),
            ("2018-03-02", "ചാപ്ചർ കുട്ട്; ഹോലാ മൊഹല്ലാ; ഹോളി"),
            ("2018-03-08", "അന്താരാഷ്ട്ര വനിതാ ദിനം"),
            ("2018-03-18", "ആദ്യ നവരാത്രി; ഉഗാദി; ഗുഡി പദ്വ; ചേതി ചന്ദ്; ചൈത്ര ശുക്ലദി"),
            ("2018-03-20", "ഭഗവാൻ മീനേഷ് ജയന്തി; വീരാംഗന അവന്തിബായിയുടെ ശഹീദ് ദിനം"),
            ("2018-03-21", "നൗറോസ്"),
            ("2018-03-23", "ഷഹീദ്-എ-ആസം ഭഗത് സിംഗ്, സുഖ്ദേവ്, രാജ്ഗുരു എന്നിവരുടെ ശഹീദ് ദിനം"),
            ("2018-03-25", "രാമ നവമി"),
            ("2018-03-29", "പെസഹാ വ്യാഴം; മഹാവീർ ജയന്തി"),
            ("2018-03-30", "ദുഃഖവെള്ളി; ഹാട്കേശ്വർ ജയന്തി"),
            ("2018-03-31", "ദുഃഖശനി; ഹനുമാൻ ജയന്തി"),
            ("2018-04-01", "ഈസ്റ്റർ; ഉത്കൾ ദിനം; ഹസ്രത്ത് അലിയുടെ ജന്മദിനം"),
            ("2018-04-02", "ഈസ്റ്റർ തിങ്കളാഴ്ച"),
            ("2018-04-05", "ബാബു ജഗ്ജീവൻ റാം ജയന്തി; മഹർഷി കശ്യപിന്റെയും മഹാരാജ് നിഷാദ് രാജിന്റെയും ഗ്രഹ ജയന്തി"),
            ("2018-04-08", "ഗുരു നാഭാ ദാസ് ജയന്തി"),
            ("2018-04-11", "മഹാത്മാ ജ്യോതിബാ ഫുലെ ജയന്തി"),
            ("2018-04-12", "ശ്രീ വല്ലഭാചാര്യ ജയന്തി"),
            (
                "2018-04-14",
                "ഡോ. ബി. ആർ. അംബേദ്കർ ജയന്തി; പുത്താണ്ട്; ബൊഹാഗ് ബിഹു; മഹാ വിഷുവ സംക്രാന്തി; മേഷാദി"
                " (തമിഴ് പുതുവത്സര ദിനം); വിഷു; വൈശാഖി; വൈസാഖി; ശബെ മിറാജ് (അനുമാനം)",
            ),
            ("2018-04-15", "പൊഹേലാ ബൈശാഖ്; ബൊഹാഗ് ബിഹു; വിഷു (രണ്ടാം ദിവസം); വൈശാഖാദി; ഹിമാചൽ ദിനം"),
            ("2018-04-16", "ബൊഹാഗ് ബിഹു"),
            ("2018-04-17", "ചന്ദ്രശേഖർ ജയന്തി"),
            ("2018-04-18", "അക്ഷയ തൃതീയ; ഗുരുദേവ് കാലിചരൺ ബ്രഹ്മ ജയന്തി; ഭഗവാൻ ശ്രീ പരശുരാമ ജയന്തി"),
            ("2018-04-20", "ആദി ശങ്കരാചാര്യ ജയന്തി"),
            ("2018-04-21", "ഗാരിയ പൂജ; സതി സാധനി ദിനം"),
            ("2018-04-23", "ഖോങ്ജോം ദിനം"),
            ("2018-04-30", "ബുദ്ധ പൂർണ്ണിമ"),
            ("2018-05-01", "തൊഴിലാളി ദിനം; മഹാരാഷ്ട്ര ദിനം; മേയ് ദിനം"),
            ("2018-05-03", "വീർ കേസരി ചന്ദിന്റെ ശഹീദ് ദിനം"),
            ("2018-05-09", "ഗുരു രവീന്ദ്രനാഥ് ജയന്തി; രവീന്ദ്രനാഥ ടാഗോറിന്റെ ജയന്തി"),
            ("2018-05-16", "സിക്കിം സംസ്ഥാനദിനം"),
            ("2018-05-29", "പരേതനായ ടെൻസിങ് നോർഗേ ഷെർപ്പയുടെ ജയന്തി"),
            ("2018-06-08", "ഈശോയുടെ തിരുഹൃദയ തിരുനാൾ"),
            ("2018-06-15", "ജമാഅത്ത്-ഉൽ-വിദ; യംഗ് മിസോ അസോസിയേഷൻ ദിനം"),
            ("2018-06-16", "ഈദ്-ഉൽ-ഫിത്തർ; മഹാരാണ പ്രതാപ് ജയന്തി"),
            ("2018-06-17", "ഗുരു അർജൻ ദേവ് ശഹീദ് ദിനം"),
            ("2018-06-20", "ബിഷ്ണു പ്രസാദ് റാഭയുടെ ചരമവാർഷികം"),
            ("2018-06-21", "മഹേഷ് നവമി"),
            ("2018-06-24", "നിർജല ഏകാദശി; വീരാംഗന ദുർഗാവതിയുടെ ശഹീദ് ദിനം"),
            ("2018-06-27", "മഹാരാജാ രഞ്ജിത് സിംഗിന്റെ ചരമവാർഷികം"),
            ("2018-06-28", "സന്ത് കബീർ ജയന്തി"),
            ("2018-06-30", "റെമ്ന നി; ഹൂൾ ദിനം"),
            ("2018-07-06", "ദലൈ ലാമയുടെ ജയന്തി; മിസോ ഹ്മെയ്ചെ ഇൻസുഇഹ്ഖാം പാൾ ദിനം"),
            ("2018-07-13", "ഭാനു ജയന്തി"),
            ("2018-07-14", "രഥയാത്ര"),
            ("2018-07-16", "ഹരേല"),
            ("2018-07-17", "യു തിരോത് സിംഗിന്റെ ചരമവാർഷികം"),
            ("2018-07-21", "ഖാർചി പൂജ"),
            ("2018-07-27", "ഗുരു പൂർണിമ; ഡ്രൈവർമാരുടെ ദിനം"),
            ("2018-07-31", "ശഹീദ് ഉദം സിംഗിന്റെ ശഹീദ് ദിനം"),
            ("2018-08-04", "കേർ പൂജ"),
            ("2018-08-06", "ബോനാലു"),
            ("2018-08-09", "ആദിവാസി ജനതയുടെ അന്താരാഷ്ട്ര ദിനം"),
            ("2018-08-11", "കർക്കിടക വാവ്; ഹരേലി"),
            ("2018-08-13", "ദുർഗാദാസ് റാത്തോഡ് ജയന്തി; ദേശസ്നേഹികളുടെ ദിനം"),
            ("2018-08-15", "നാഗ പഞ്ചമി; സ്വാതന്ത്ര്യദിനം"),
            ("2018-08-16", "പുതുച്ചേരി നിയമപരമായ കൈമാറ്റദിനം"),
            ("2018-08-17", "തുളസീദാസ് ജയന്തി; പാർസി പുതുവർഷം; പാർസി പുതുവർഷം (ഷഹൻഷാഹി)"),
            ("2018-08-19", "മഹാരാജ ബീർ ബിക്രം കിഷോർ മണിക്യ ബഹാദൂർ ജയന്തി"),
            ("2018-08-20", "നേപ്പാളി ഭാഷാ അംഗീകാര ദിനം"),
            ("2018-08-22", "ഈദുൽ സുഹ (ബക്രീദ്)"),
            ("2018-08-24", "ഓണം (ഒന്നാം ദിവസം); വരലക്ഷ്മി വ്രതം"),
            ("2018-08-25", "ഓണം; ഓണം (രണ്ടാം ദിവസം)"),
            ("2018-08-26", "ഓണം (മൂന്നാം ദിവസം); രക്ഷാ ബന്ധൻ"),
            ("2018-08-27", "ഓണം (നാലാം ദിവസം); ശ്രീ നാരായണ ഗുരു ജയന്തി"),
            ("2018-08-28", "അയ്യങ്കാളി ജയന്തി"),
            ("2018-08-30", "ഈദ്-എ-ഗദീർ (അനുമാനം)"),
            ("2018-09-01", "ഹർഛഠ്"),
            ("2018-09-03", "ജന്മാഷ്ടമി (വൈഷ്ണവ)"),
            ("2018-09-11", "ഖേജർലിയുടെ ശഹീദ് ദിനം"),
            ("2018-09-12", "സാരാഗഢി ദിനം; ഹർത്താലിക തീജ്"),
            ("2018-09-13", "ഗണേശ ചതുർത്ഥി; ഗണേശ ചതുർത്ഥി / വിനായക ചതുർത്ഥി"),
            ("2018-09-14", "ഗണേശ ചതുർത്ഥി (രണ്ടാം ദിവസം); സംവത്സരി ദിനം"),
            ("2018-09-17", "വിശ്വകർമ പൂജ"),
            ("2018-09-20", "കർമ പൂജ; ഡോൾ ഗ്യാരസ്"),
            ("2018-09-21", "മുഹറം; ശ്രീ നാരായണ ഗുരുവിന്റെ സമാധി ദിനം"),
            ("2018-09-23", "മഹാരാജാ ഹരി സിംഗ് ജയന്തി; ഹരിയാനയിലെ യുദ്ധവീരരുടെ ശഹീദ് ദിനം"),
            ("2018-09-24", "അനന്ത ചതുർദശി"),
            ("2018-09-28", "ഭഗത് സിംഗ് ജയന്തി"),
            ("2018-10-02", "മഹാത്മാ ഗാന്ധി ജയന്തി"),
            ("2018-10-05", "പരേതനായ നർ ബഹാദുർ ഭണ്ഡാരിയുടെ ജയന്തി"),
            ("2018-10-08", "ബതുകമ്മ; മഹാലയ; സർവ പിതൃ മോക്ഷ അമാവാസി"),
            ("2018-10-10", "മഹാരാജ അഗ്രസേൻ ജയന്തി; മേര ചാവോറെൻ ഹൗബ; ശാരദ നവരാത്രി"),
            ("2018-10-16", "ദസറ (സപ്തമി); ബാബാ ബന്ദാ സിംഗ് ബഹാദൂർ ജയന്തി; മഹാസപ്തമി"),
            ("2018-10-17", "ആയുധ പൂജ; ദസറ (മഹാനവമി); ദസറ (മഹാഷ്ടമി); ദുർഗാഷ്ടമി; മഹാനവമി; മഹാഷ്ടമി"),
            ("2018-10-19", "ദശര; വിജയദശമി"),
            (
                "2018-10-24",
                "മഹാരാജ് അജ്മോഢ് ദേവ് ജയന്തി; മഹർഷി വാൽമീകി ജയന്തി; സന്ത് ഗുരു ടെക്ചന്ദ് മഹാരാജ് സമാധി ഉത്സവം",
            ),
            ("2018-10-26", "ലയന ദിനം"),
            ("2018-10-27", "കാരക ചതുർത്ഥി (കർവാ ചൗത്ത്); കർവാ ചൗത്"),
            ("2018-10-30", "ചെഹ്ലും (അനുമാനം)"),
            ("2018-10-31", "ആചാര്യ നരേന്ദ്ര ദേവ് ജയന്തി; സർദാർ വല്ലഭ്ഭായി പട്ടേൽ ജയന്തി"),
            ("2018-11-01", "കുട്ട്; കർണാടക രാജ്യോത്സവം; പുതിയ പഞ്ചാബ് ദിനം; പുതുച്ചേരി മോചനദിനം; ഹരിയാന ദിനം"),
            ("2018-11-02", "സകല മരിച്ച വിശ്വാസികളുടെയും ഓർമ്മദിനം"),
            ("2018-11-06", "കാളി പൂജ; ദീപാവലി (ദക്ഷിണേന്ത്യ); നരക ചതുർദസി"),
            ("2018-11-07", "ദീപാവലി"),
            ("2018-11-08", "ഗുജറാത്തി പുതുവർഷം; ഗോവർധന പൂജ; ദീപാവലി (ബലി പ്രതിപദ); വിശ്വകർമ ദിനം"),
            ("2018-11-09", "ചിത്രഗുപ്ത ജയന്തി; ഭായ് ദൂജ്; വാംഗല ഉത്സവം"),
            ("2018-11-13", "ഛഠ് പൂജ; പ്രതിഹാര ഷഷ്ഠി അഥവാ സൂര്യ ഷഷ്ഠി (ഛഠ് പൂജ)"),
            ("2018-11-15", "ആദിവാസി അഭിമാന ദിനം; ബിർസ മുണ്ട ജയന്തി"),
            ("2018-11-16", "കർത്താർ സിംഗ് സരാഭയുടെ ശഹീദ് ദിനം; വീരാംഗന ഊദാ ദേവിയുടെ ശഹീദ് ദിനം"),
            ("2018-11-21", "മിലാദ്-ഉന്നബി"),
            ("2018-11-22", "ദേവ ദീപാവലി"),
            ("2018-11-23", "ഗുരു നാനക് ജയന്തി; പുട്ടപർത്തിയിലെ സത്യ സായി ബാബയുടെ ജയന്തി; സെങ് കൂട്ട് സ്നെം"),
            ("2018-11-24", "ഗുരു തേജ് ബഹാദൂറിൻ്റെ രക്തസാക്ഷിത്വ ദിനം; ലാചിത് ദിനം"),
            ("2018-12-01", "തദ്ദേശീയ വിശ്വാസ ദിനം; ശഹീദ് വീർ നാരായൺ സിംഗിന്റെ ശഹീദ് ദിനം"),
            ("2018-12-02", "അസം ദിനം"),
            ("2018-12-03", "രാജേന്ദ്ര പ്രസാദ് ജയന്തി; വിശുദ്ധ ഫ്രാൻസിസ് സേവ്യറിന്റെ തിരുനാൾ; വിശ്വ ദിവ്യാംഗ് ദിനം"),
            ("2018-12-08", "പരിശുദ്ധ മറിയത്തിന്റെ അമലോത്ഭവ തിരുനാൾ"),
            ("2018-12-10", "രക്തസാക്ഷി ദിനം"),
            ("2018-12-12", "നുപി-ലാൽ; പാ ടോഗൻ നെങ്മിൻജ സംഗ്മയുടെ ചരമവാർഷികം"),
            ("2018-12-18", "ഗുരു ഘാസിദാസ് ജയന്തി; യു സോസോ തമയുടെ ചരമവാർഷികം"),
            ("2018-12-19", "ഗോവ മോചനദിനം"),
            ("2018-12-22", "ദത്താത്രേയ ജയന്തി"),
            ("2018-12-23", "ചൗധരി ചരൺ സിംഗ് ജയന്തി"),
            ("2018-12-24", "ക്രിസ്മസ് ഉത്സവം; ക്രിസ്മസ് തലേന്ന്"),
            ("2018-12-25", "ക്രിസ്തുമസ്"),
            (
                "2018-12-26",
                "ക്രിസ്മസിന് ശേഷമുള്ള ദിവസം; ക്രിസ്മസ് ഉത്സവം; ജോർ മേള ഫതേഹ്ഗഡ് സാഹിബ്; ബോക്സിംഗ് "
                "ഡേ; ലിംഗ്രി നിക്കി സീ ഡോണി പോളോ യൂല്ലോ; ശഹീദ് ഉദം സിംഗ് ജയന്തി",
            ),
            (
                "2018-12-27",
                "ക്രിസ്മസിന് ശേഷമുള്ള ദിവസം (മൂന്നാം ദിവസം); ക്രിസ്മസ് ഉത്സവം; ജോർ മേള ഫതേഹ്ഗഡ് സാഹിബ്",
            ),
            ("2018-12-28", "ക്രിസ്മസിന് ശേഷമുള്ള ദിവസം (നാലാം ദിവസം); ജോർ മേള ഫതേഹ്ഗഡ് സാഹിബ്"),
            (
                "2018-12-30",
                "താമു ലോഛാർ; നേതാജി സുഭാഷ് ചന്ദ്രബോസ് സ്വതന്ത്ര ഇന്ത്യയുടെ ആദ്യ പതാക ഉയർത്തിയ "
                "ദിനം; യു കിയാങ് നൊങ്ബാഹിന്റെ ചരമവാർഷികം",
            ),
            ("2018-12-31", "പുതുവത്സരത്തലേന്ന്"),
        )

    def test_l10n_mr(self):
        self.assertLocalizedHolidays(
            "mr",
            ("2018-01-01", "नवीन वर्षाचा दिवस"),
            ("2018-01-02", "छेरछेरा; नववर्षानंतरचा दिवस; मन्नम जयंती; माता शाकंभरी जयंती"),
            ("2018-01-03", "सावित्रीबाई फुले जयंती"),
            ("2018-01-06", "महर्षी गुरू गोकुळदास जयंती"),
            ("2018-01-09", "महाराजा गंभीर सिंह पुण्यतिथी"),
            ("2018-01-11", "मिशनरी दिन"),
            ("2018-01-12", "स्वामी विवेकानंद जयंती"),
            ("2018-01-13", "भोगी; लोहरी"),
            ("2018-01-14", "उत्तरायण; पोंगल; मकर संक्रांत; माघ बिहू"),
            ("2018-01-15", "कनुमा; तिरुवल्लुवर दिन; वासी उत्तरायण"),
            ("2018-01-16", "उझावर थिरुनल; संत जोसेफ वाझ दिवस"),
            ("2018-01-17", "शिल्पी दिवस"),
            ("2018-01-18", "सोनम लोछार"),
            ("2018-01-20", "गेंद सिंह शहीद दिन"),
            ("2018-01-21", "हेमू कलानी शहीद दिन"),
            ("2018-01-22", "बसंत पंचमी / श्री पंचमी; सतगुरू राम सिंह जयंती; सर छोटू राम जयंती"),
            ("2018-01-23", "नेताजी सुभाषचंद्र बोस जयंती"),
            ("2018-01-24", "कर्पुरी ठाकूर जयंती"),
            ("2018-01-25", "राज्य स्थापना दिवस"),
            ("2018-01-26", "प्रजासत्ताक दिन"),
            ("2018-01-31", "गुरू रविदास जयंती; मे-डाम-मे-फी"),
            ("2018-02-10", "स्वामी दयानंद सरस्वती जयंती"),
            ("2018-02-13", "महाशिवरात्री"),
            ("2018-02-15", "लुई नगाई नी"),
            ("2018-02-19", "छत्रपती शिवाजी महाराज जयंती; शिवाजी जयंती"),
            ("2018-02-20", "जोमी नामनी; राज्य स्थापना दिवस"),
            ("2018-02-23", "गाडगे महाराज जयंती"),
            ("2018-02-25", "खेळाडू दिन"),
            ("2018-02-26", "अखिल सिक्कीम खास छेत्री बहुन कल्याण संघाचा स्थापना दिवस"),
            ("2018-03-01", "डोला पौर्णिमा; दोलयात्रा; होलिका दहन"),
            ("2018-03-02", "चापचर कुट; होला मोहल्ला; होळी"),
            ("2018-03-08", "आंतरराष्ट्रीय महिला दिन"),
            ("2018-03-18", "उगाडी; गुढीपाडवा; चेटी चंड; चैत्र शुक्लादि; पहिली नवरात्र"),
            ("2018-03-20", "भगवान मीनेश जयंती; वीरांगना अवंतीबाई शहीद दिन"),
            ("2018-03-21", "नौरोज"),
            ("2018-03-23", "शहीद-ए-आझम भगतसिंह, सुखदेव आणि राजगुरू शहीद दिन"),
            ("2018-03-25", "रामनवमी"),
            ("2018-03-29", "महावीर जन्म कल्याणक; मॉंडी गुरुवार"),
            ("2018-03-30", "गुड फ्रायडे; हाटकेश्वर जयंती"),
            ("2018-03-31", "पवित्र शनिवार; हनुमान जयंती"),
            ("2018-04-01", "ईस्टर रविवार; उत्कल दिन; हजरत अली यांचा वाढदिवस"),
            ("2018-04-02", "ईस्टर सोमवार"),
            ("2018-04-05", "बाबू जगजीवन राम जयंती; महर्षी कश्यप आणि महाराज निषाद राज ग्रह जयंती"),
            ("2018-04-08", "गुरू नाभा दास जयंती"),
            ("2018-04-11", "महात्मा ज्योतिबा फुले जयंती"),
            ("2018-04-12", "श्री वल्लभाचार्य जयंती"),
            (
                "2018-04-14",
                "डॉ. बाबासाहेब आंबेडकर जयंती; पुथंडू; बैसाखी; बोहाग बिहू; महा विषुव संक्रांत;"
                " मेशादी (तमिळ नववर्षाचा दिवस); विशू; वैशाखी; शब-ए-मेराज (अंदाजे)",
            ),
            ("2018-04-15", "पोहेला बैशाख; बोहाग बिहू; विषू (दिवस 2); वैशाखाडी; हिमाचल दिन"),
            ("2018-04-16", "बोहाग बिहू"),
            ("2018-04-17", "चंद्रशेखर जयंती"),
            ("2018-04-18", "अक्षय तृतीया; गुरुदेव कालिचरण ब्रह्म जयंती; भगवान श्री परशुराम जयंती"),
            ("2018-04-20", "आदि शंकराचार्य जयंती"),
            ("2018-04-21", "गारिया पूजा; सती साधनी दिन"),
            ("2018-04-23", "खोंगजोम दिन"),
            ("2018-04-30", "बुद्ध पौर्णिमा"),
            ("2018-05-01", "कामगार दिन; महाराष्ट्र दिन; मे दिन"),
            ("2018-05-03", "वीर केसरी चंद शहीद दिन"),
            ("2018-05-09", "गुरू रवींद्रनाथ जयंती; रवींद्रनाथ टागोर जयंती"),
            ("2018-05-16", "सिक्कीम राज्य दिन"),
            ("2018-05-29", "दिवंगत तेनसिंग नोर्गे शेर्पा जयंती"),
            ("2018-06-08", "येशूच्या पवित्र हृदयाचा सण"),
            ("2018-06-15", "जमात-उल-विदा; यंग मिझो असोसिएशन दिन"),
            ("2018-06-16", "महाराणा प्रताप जयंती; रमझान ईद (ईद-उल-फितर)"),
            ("2018-06-17", "गुरू अर्जन देव शहीद दिन"),
            ("2018-06-20", "विष्णु प्रसाद राभा पुण्यतिथी"),
            ("2018-06-21", "महेश नवमी"),
            ("2018-06-24", "निर्जला एकादशी; वीरांगना दुर्गावती शहीद दिन"),
            ("2018-06-27", "महाराज रणजीत सिंह पुण्यतिथी"),
            ("2018-06-28", "संत कबीर जयंती"),
            ("2018-06-30", "रेमना नी; हुल दिन"),
            ("2018-07-06", "दलाई लामा जयंती; मिझो ह्मेइच्हे इनसुइहखाम पॉल दिन"),
            ("2018-07-13", "भानु जयंती"),
            ("2018-07-14", "रथ यात्रा"),
            ("2018-07-16", "हरेला"),
            ("2018-07-17", "यू तिरोत सिंह पुण्यतिथी"),
            ("2018-07-21", "खारची पूजा"),
            ("2018-07-27", "गुरुपौर्णिमा; सारथी दिवस"),
            ("2018-07-31", "शहीद उधम सिंह शहीद दिन"),
            ("2018-08-04", "केर पूजा"),
            ("2018-08-06", "बोनालू"),
            ("2018-08-09", "आदिवासी लोकांचा आंतरराष्ट्रीय दिवस"),
            ("2018-08-11", "कर्कटक वावु; हरेली"),
            ("2018-08-13", "दुर्गादास राठोड जयंती; देशभक्त दिन"),
            ("2018-08-15", "नाग पंचमी; स्वातंत्र्य दिन"),
            ("2018-08-16", "पुदुचेरी कायदेशीर हस्तांतरण दिन"),
            ("2018-08-17", "तुलसीदास जयंती; पारशी नववर्ष; पारसी नवीन वर्ष (शहेनशाही)"),
            ("2018-08-19", "महाराजा बीर बिक्रम किशोर माणिक्य बहादूर जयंती"),
            ("2018-08-20", "नेपाळी भाषा मान्यता दिवस"),
            ("2018-08-22", "ईद-उल-जुहा (बकरीद)"),
            ("2018-08-24", "ओणम (पहिला दिवस); वरलक्ष्मी व्रत"),
            ("2018-08-25", "ओणम; ओणम (दुसरा दिवस)"),
            ("2018-08-26", "ओणम (तिसरा दिवस); रक्षाबंधन"),
            ("2018-08-27", "ओणम (चौथा दिवस); श्री नारायण गुरु जयंती"),
            ("2018-08-28", "अय्यंकाळी जयंती"),
            ("2018-08-30", "ईद-ए-गदीर (अंदाजे)"),
            ("2018-09-01", "हरछठ"),
            ("2018-09-03", "गोकुळाष्टमी (वैष्णव)"),
            ("2018-09-11", "खेजरली शहीद दिन"),
            ("2018-09-12", "सारागढी दिन; हरतालिका तीज"),
            ("2018-09-13", "गणेश चतुर्थी; गणेश चतुर्थी / विनायक चतुर्थी"),
            ("2018-09-14", "गणेश चतुर्थी (दुसरा दिवस); संवत्सरी दिन"),
            ("2018-09-17", "विश्वकर्मा पूजा"),
            ("2018-09-20", "करमा पूजा; डोल ग्यारस"),
            ("2018-09-21", "मोहरम; श्री नारायण गुरु पुण्यतिथी"),
            ("2018-09-23", "महाराजा हरि सिंह जयंती; हरियाणाच्या युद्धवीरांचा शहीद दिन"),
            ("2018-09-24", "अनंत चतुर्दशी"),
            ("2018-09-28", "भगतसिंह जयंती"),
            ("2018-10-02", "महात्मा गांधी जयंती"),
            ("2018-10-05", "दिवंगत नर बहादुर भंडारी जयंती"),
            ("2018-10-08", "बथुकम्मा; महालय; सर्व पितृ मोक्ष अमावस्या"),
            ("2018-10-10", "महाराज अग्रसेन जयंती; मेरा चाओरेन हौबा; शारदीय नवरात्र"),
            ("2018-10-16", "दसरा (सप्तमी); बाबा बंदा सिंह बहादूर जयंती; महासप्तमी"),
            ("2018-10-17", "आयुध पूजा; दसरा (महानवमी); दसरा (महाष्टमी); दुर्गाष्टमी; महानवमी; महाष्टमी"),
            ("2018-10-19", "दसरा; विजयादशमी"),
            (
                "2018-10-24",
                "महर्षी वाल्मिकी जयंती; महाराज अजमोढ देव जयंती; संत गुरू टेकचंद महाराज समाधी उत्सव",
            ),
            ("2018-10-26", "विलीनीकरण दिन"),
            ("2018-10-27", "करक चतुर्थी (करवा चौथ); करवा चौथ"),
            ("2018-10-30", "चेहल्लुम (अंदाजे)"),
            ("2018-10-31", "आचार्य नरेंद्र देव जयंती; सरदार वल्लभभाई पटेल जयंती"),
            ("2018-11-01", "कर्नाटक राज्योत्सव; कुट; नवीन पंजाब दिन; पुदुचेरी मुक्ती दिन; हरियाणा दिन"),
            ("2018-11-02", "सर्व आत्म्यांचा दिवस"),
            ("2018-11-06", "काली पूजा; दीपावली (दक्षिण भारत); नरक चतुर्दशी"),
            ("2018-11-07", "दिवाळी (दीपवाली)"),
            ("2018-11-08", "गुजराती नववर्ष; गोवर्धन पूजा; दिवाळी (बलिप्रतिपदा); विश्वकर्मा दिन"),
            ("2018-11-09", "चित्रगुप्त जयंती; भाई दूज; वांगला उत्सव"),
            ("2018-11-13", "छठ पूजा; प्रतिहार षष्ठी किंवा सूर्य षष्ठी (छठ पूजा)"),
            ("2018-11-15", "जनजातीय गौरव दिवस; बिरसा मुंडा जयंती"),
            ("2018-11-16", "करतार सिंह सराभा शहीद दिन; वीरांगना ऊदा देवी शहीद दिन"),
            ("2018-11-21", "ईद-ए-मिलाद"),
            ("2018-11-22", "देव दिवाळी"),
            ("2018-11-23", "गुरू नानक जयंती; पुट्टपर्थीचे सत्य साई बाबा जयंती; सेंग कुट स्नेम"),
            ("2018-11-24", "गुरू तेग बहादूर यांचा हुतात्मा दिन; लाचित दिन"),
            ("2018-12-01", "शहीद वीर नारायण सिंह शहीद दिन; स्वदेशी श्रद्धा दिन"),
            ("2018-12-02", "आसाम दिन"),
            ("2018-12-03", "राजेंद्र प्रसाद जयंती; विश्व दिव्यांग दिवस; संत फ्रान्सिस झेवियर यांचा सण"),
            ("2018-12-08", "मरियेच्या निष्कलंक गर्भधारणेचा सण"),
            ("2018-12-10", "शहीद दिवस"),
            ("2018-12-12", "नुपी-लाल; पा टोगन नेंगमिंजा संगमा पुण्यतिथी"),
            ("2018-12-18", "गुरू घासीदास जयंती; यू सोसो थामा यांची पुण्यतिथी"),
            ("2018-12-19", "गोवा मुक्ती दिन"),
            ("2018-12-22", "दत्तात्रेय जयंती"),
            ("2018-12-23", "चौधरी चरण सिंह जयंती"),
            ("2018-12-24", "ख्रिसमस सण; ख्रिसमसची पूर्वसंध्या"),
            ("2018-12-25", "ख्रिसमस"),
            (
                "2018-12-26",
                "ख्रिसमस सण; ख्रिसमसनंतरचा दिवस; जोर मेळा फतेहगढ साहिब; बॉक्सिंग डे; लिंगरी निकी "
                "सी डोनी पोलो युल्लो; शहीद उधम सिंह जयंती",
            ),
            ("2018-12-27", "ख्रिसमस सण; ख्रिसमसनंतरचा दिवस (तिसरा दिवस); जोर मेळा फतेहगढ साहिब"),
            ("2018-12-28", "ख्रिसमसनंतरचा दिवस (चौथा दिवस); जोर मेळा फतेहगढ साहिब"),
            (
                "2018-12-30",
                "तामु लोछार; नेताजी सुभाषचंद्र बोस यांनी स्वतंत्र भारतात प्रथम ध्वजारोहण केलेला "
                "दिवस; यू कियांग नोंगबह यांची पुण्यतिथी",
            ),
            ("2018-12-31", "नववर्षाची पूर्वसंध्या"),
        )

    def test_l10n_ne(self):
        self.assertLocalizedHolidays(
            "ne",
            ("2018-01-01", "नयाँ वर्षको दिन"),
            ("2018-01-02", "छेरछेरा; नयाँ वर्ष पछिको दिन; मन्नम जयन्ती; माता शाकम्भरी जयन्ती"),
            ("2018-01-03", "सावित्रीबाई फुले जयन्ती"),
            ("2018-01-06", "महर्षि गुरु गोकुलदास जयन्ती"),
            ("2018-01-09", "महाराजा गम्भीर सिंह पुण्यतिथि"),
            ("2018-01-11", "मिसनरी दिवस"),
            ("2018-01-12", "स्वामी विवेकानन्द जयन्ती"),
            ("2018-01-13", "भोगी; लोहडी"),
            ("2018-01-14", "उत्तरायण; पोंगल; माघ बिहु; माघे संक्रान्ति"),
            ("2018-01-15", "कनुमा; तिरुवल्लुवर दिवस; वासी उत्तरायण"),
            ("2018-01-16", "उझवर तिरुनाल; सेन्ट जोसेफ भाज दिवस"),
            ("2018-01-17", "शिल्पी दिवस"),
            ("2018-01-18", "सोनम ल्होछार"),
            ("2018-01-20", "गेन्द सिंह शहीद दिवस"),
            ("2018-01-21", "हेमु कलानी शहीद दिवस"),
            ("2018-01-22", "वसन्त पञ्चमी / श्री पञ्चमी; सतगुरु राम सिंह जयन्ती; सर छोटू राम जयन्ती"),
            ("2018-01-23", "नेताजी सुभाषचन्द्र बोस जयन्ती"),
            ("2018-01-24", "कर्पूरी ठाकुर जयन्ती"),
            ("2018-01-25", "राज्य स्थापना दिवस"),
            ("2018-01-26", "गणतन्त्र दिवस"),
            ("2018-01-31", "गुरु रविदास जयन्ती; मे-डाम-मे-फी"),
            ("2018-02-10", "स्वामी दयानन्द सरस्वती जयन्ती"),
            ("2018-02-13", "महाशिवरात्रि"),
            ("2018-02-15", "लुई ङ्गाई नी"),
            ("2018-02-19", "छत्रपति शिवाजी महाराज जयन्ती; शिवाजी जयन्ती"),
            ("2018-02-20", "जोमी नाम्नी; राज्य स्थापना दिवस"),
            ("2018-02-23", "गाडगे महाराज जयन्ती"),
            ("2018-02-25", "खेलाडी दिवस"),
            ("2018-02-26", "अखिल सिक्किम खस क्षेत्री बाहुन कल्याण संघ स्थापना दिवस"),
            ("2018-03-01", "डोलयात्रा; दोल पूर्णिमा; होलिका दहन"),
            ("2018-03-02", "चापचार कुट; होला मोहल्ला; होली"),
            ("2018-03-08", "अन्तर्राष्ट्रिय महिला दिवस"),
            ("2018-03-18", "उगादी; गुडी पाडवा; चेटी चन्द; चैत्र शुक्लादि; प्रथम नवरात्र"),
            ("2018-03-20", "भगवान मीनेश जयन्ती; वीराङ्गना अवन्तीबाई शहीद दिवस"),
            ("2018-03-21", "नवरोज"),
            ("2018-03-23", "शहीद-ए-आजम भगत सिंह, सुखदेव र राजगुरु शहीद दिवस"),
            ("2018-03-25", "राम नवमी"),
            ("2018-03-29", "महावीर जयन्ती; मोन्डी बिहीबार"),
            ("2018-03-30", "गुड फ्राइडे; हाटकेश्वर जयन्ती"),
            ("2018-03-31", "पवित्र शनिबार; हनुमान जयन्ती"),
            ("2018-04-01", "ईस्टर आइतबार; उत्कल दिवस; हजरत अलीको जन्मदिन"),
            ("2018-04-02", "ईस्टर सोमबार"),
            ("2018-04-05", "बाबु जगजीवन राम जयन्ती; महर्षि कश्यप र महाराज निषाद राज ग्रह जयन्ती"),
            ("2018-04-08", "गुरु नाभा दास जयन्ती"),
            ("2018-04-11", "महात्मा ज्योतिबा फुले जयन्ती"),
            ("2018-04-12", "श्री वल्लभाचार्य जयन्ती"),
            (
                "2018-04-14",
                "डा. बी. आर. अम्बेडकर जयन्ती; पुथान्डु; बोहाग बिहु; महाविषुव संक्रान्ति; "
                "मेषादि (तमिल नयाँ वर्ष); विशु; वैशाखी; शब-ए-मिराज (अनुमानित)",
            ),
            ("2018-04-15", "पोहेला वैशाख; बोहाग बिहु; विशु (दोस्रो दिन); वैशाखादि; हिमाचल दिवस"),
            ("2018-04-16", "बोहाग बिहु"),
            ("2018-04-17", "चन्द्रशेखर जयन्ती"),
            ("2018-04-18", "अक्षय तृतीया; गुरुदेव कालीचरण ब्रह्म जयन्ती; भगवान श्री परशुराम जयन्ती"),
            ("2018-04-20", "आदि शङ्कराचार्य जयन्ती"),
            ("2018-04-21", "गरिया पूजा; सती साधनी दिवस"),
            ("2018-04-23", "खोङ्जोम दिवस"),
            ("2018-04-30", "बुद्ध पूर्णिमा"),
            ("2018-05-01", "मजदुर दिवस; महाराष्ट्र दिवस"),
            ("2018-05-03", "वीर केसरी चन्द शहीद दिवस"),
            ("2018-05-09", "गुरु रवीन्द्रनाथ जयन्ती; रवीन्द्रनाथ ट्यागोर जयन्ती"),
            ("2018-05-16", "सिक्किम राज्य दिवस"),
            ("2018-05-29", "स्वर्गीय तेन्जिङ नोर्गे शेर्पा जयन्ती"),
            ("2018-06-08", "येशूको पवित्र हृदयको पर्व"),
            ("2018-06-15", "जमात-उल-विदा; यङ मिजो एसोसिएसन दिवस"),
            ("2018-06-16", "ईद-उल-फित्र; महाराणा प्रताप जयन्ती"),
            ("2018-06-17", "गुरु अर्जुन देव शहीद दिवस"),
            ("2018-06-20", "विष्णुप्रसाद राभा पुण्यतिथि"),
            ("2018-06-21", "महेश नवमी"),
            ("2018-06-24", "निर्जला एकादशी; वीराङ्गना दुर्गावती शहीद दिवस"),
            ("2018-06-27", "महाराजा रणजीत सिंह पुण्यतिथि"),
            ("2018-06-28", "सन्त कबीर जयन्ती"),
            ("2018-06-30", "रेम्ना नी; हुल दिवस"),
            ("2018-07-06", "दलाई लामा जयन्ती; मिजो मेइछे इन्सुइखावम पावल दिवस"),
            ("2018-07-13", "भानु जयन्ती"),
            ("2018-07-14", "रथ यात्रा"),
            ("2018-07-16", "हरेला"),
            ("2018-07-17", "यू तिरोत सिंह पुण्यतिथि"),
            ("2018-07-21", "खर्ची पूजा"),
            ("2018-07-27", "गुरु पूर्णिमा; सारथी दिवस"),
            ("2018-07-31", "शहीद उधम सिंह शहीद दिवस"),
            ("2018-08-04", "केर पूजा"),
            ("2018-08-06", "बोनालु"),
            ("2018-08-09", "अन्तर्राष्ट्रिय आदिवासी दिवस"),
            ("2018-08-11", "कर्कटक वावु; हरेली"),
            ("2018-08-13", "दुर्गादास राठौर जयन्ती; देशभक्त दिवस"),
            ("2018-08-15", "नाग पञ्चमी; स्वतन्त्रता दिवस"),
            ("2018-08-16", "पुदुचेरी कानुनी हस्तान्तरण दिवस"),
            ("2018-08-17", "तुलसीदास जयन्ती; पारसी नयाँ वर्ष; पारसी नयाँ वर्ष (शहंशाही)"),
            ("2018-08-19", "महाराजा वीर विक्रम किशोर माणिक्य बहादुर जयन्ती"),
            ("2018-08-20", "नेपाली भाषा मान्यता दिवस"),
            ("2018-08-22", "ईद-उल-अजहा (बकर ईद)"),
            ("2018-08-24", "ओणम (पहिलो दिन); वरलक्ष्मी व्रतम्"),
            ("2018-08-25", "ओणम; ओणम (दोस्रो दिन)"),
            ("2018-08-26", "ओणम (तेस्रो दिन); रक्षा बन्धन"),
            ("2018-08-27", "ओणम (चौथो दिन); श्री नारायण गुरु जयन्ती"),
            ("2018-08-28", "अय्यङ्काली जयन्ती"),
            ("2018-08-30", "ईद-ए-गदीर (अनुमानित)"),
            ("2018-09-01", "हरछठ"),
            ("2018-09-03", "जन्माष्टमी (वैष्णव)"),
            ("2018-09-11", "खेजडली शहीद दिवस"),
            ("2018-09-12", "सारागढी दिवस; हरितालिका तीज"),
            ("2018-09-13", "गणेश चतुर्थी; गणेश चतुर्थी / विनायक चतुर्थी"),
            ("2018-09-14", "गणेश चतुर्थी (दोस्रो दिन); संवत्सरी दिवस"),
            ("2018-09-17", "विश्वकर्मा पूजा"),
            ("2018-09-20", "कर्मा पूजा; डोल ग्यारस"),
            ("2018-09-21", "मुहर्रम; श्री नारायण गुरु पुण्यतिथि"),
            ("2018-09-23", "महाराजा हरि सिंह जयन्ती; हरियाणा युद्ध वीर शहीद दिवस"),
            ("2018-09-24", "अनन्त चतुर्दशी"),
            ("2018-09-28", "भगत सिंह जयन्ती"),
            ("2018-10-02", "महात्मा गान्धी जयन्ती"),
            ("2018-10-05", "स्वर्गीय नरबहादुर भण्डारी जयन्ती"),
            ("2018-10-08", "बथुकम्मा; महालया; सर्व पितृ मोक्ष अमावस्या"),
            ("2018-10-10", "महाराज अग्रसेन जयन्ती; मेरा चाओरेन हौबा; शरद नवरात्र"),
            ("2018-10-16", "दशैं (सप्तमी); बाबा बन्दा सिंह बहादुर जयन्ती; महासप्तमी"),
            ("2018-10-17", "आयुध पूजा; दशैं (महानवमी); दशैं (महाष्टमी); दुर्गाष्टमी; महानवमी; महाष्टमी"),
            ("2018-10-19", "दशैं; विजयादशमी"),
            (
                "2018-10-24",
                "महर्षि वाल्मीकि जयन्ती; महाराज अजमोध देव जयन्ती; सन्त गुरु टेकचन्द महाराज समाधि उत्सव",
            ),
            ("2018-10-26", "विलय दिवस"),
            ("2018-10-27", "करक चतुर्थी (करवा चौथ); करवा चौथ"),
            ("2018-10-30", "चेहलुम (अनुमानित)"),
            ("2018-10-31", "आचार्य नरेन्द्र देव जयन्ती; सरदार वल्लभभाई पटेल जयन्ती"),
            ("2018-11-01", "कर्नाटक राज्योत्सव; कुट; नयाँ पञ्जाब दिवस; पुदुचेरी मुक्ति दिवस; हरियाणा दिवस"),
            ("2018-11-02", "अल सोल्स डे"),
            ("2018-11-06", "काली पूजा; दीपावली (दक्षिण भारत); नरक चतुर्दशी"),
            ("2018-11-07", "तिहार (दीपावली)"),
            ("2018-11-08", "गोवर्धन पूजा; दीपावली (बलि प्रतिपदा); विक्रम संवत् नयाँ वर्ष; विश्वकर्मा दिवस"),
            ("2018-11-09", "चित्रगुप्त जयन्ती; भाइ टीका; वाङ्गाला पर्व"),
            ("2018-11-13", "छठ पर्व; प्रतिहार षष्ठी वा सूर्य षष्ठी (छठ पर्व)"),
            ("2018-11-15", "जनजातीय गौरव दिवस; बिरसा मुण्डा जयन्ती"),
            ("2018-11-16", "करतार सिंह सराभा शहीद दिवस; वीराङ्गना उदा देवी शहीद दिवस"),
            ("2018-11-21", "मिलाद-उन-नबी"),
            ("2018-11-22", "देव दीपावली"),
            ("2018-11-23", "गुरु नानक जयन्ती; पुट्टपर्थीका सत्य साई बाबा जयन्ती; सेङ कुट स्नेम"),
            ("2018-11-24", "गुरु तेग बहादुर शहीद दिवस; लाचित दिवस"),
            ("2018-12-01", "आदिवासी आस्था दिवस; शहीद वीर नारायण सिंह शहीद दिवस"),
            ("2018-12-02", "असम दिवस"),
            ("2018-12-03", "राजेन्द्र प्रसाद जयन्ती; विश्व अपाङ्गता दिवस; सेन्ट फ्रान्सिस जेभियर दिवस"),
            ("2018-12-08", "मरियमको निष्कलङ्क गर्भाधान पर्व"),
            ("2018-12-10", "शहीद दिवस"),
            ("2018-12-12", "नुपी-लाल; पा टोगन नेङ्मिन्जा साङ्मा पुण्यतिथि"),
            ("2018-12-18", "गुरु घासीदास जयन्ती; यू सोसो थामा पुण्यतिथि"),
            ("2018-12-19", "गोवा मुक्ति दिवस"),
            ("2018-12-22", "दत्तात्रेय जयन्ती"),
            ("2018-12-23", "चौधरी चरण सिंह जयन्ती"),
            ("2018-12-24", "क्रिसमस पर्व; क्रिसमसको पूर्वसन्ध्या"),
            ("2018-12-25", "क्रिसमस"),
            (
                "2018-12-26",
                "क्रिसमस पछिको दिन; क्रिसमस पर्व; जोड मेला फतेहगढ साहिब; बक्सिङ डे; "
                "लिङ्ग्री निकी सी दोन्यी पोलो युल्लो; शहीद उधम सिंह जयन्ती",
            ),
            ("2018-12-27", "क्रिसमस पछिको दिन (तेस्रो दिन); क्रिसमस पर्व; जोड मेला फतेहगढ साहिब"),
            ("2018-12-28", "क्रिसमस पछिको दिन (चौथो दिन); जोड मेला फतेहगढ साहिब"),
            (
                "2018-12-30",
                "तमु ल्होसार; नेताजी सुभाषचन्द्र बोसद्वारा स्वतन्त्र भारतको पहिलो झण्डोत्तोलन; "
                "यू कियाङ नोङ्बाह पुण्यतिथि",
            ),
            ("2018-12-31", "नयाँ वर्षको पूर्वसन्ध्या"),
        )

    def test_l10n_or(self):
        self.assertLocalizedHolidays(
            "or",
            ("2018-01-01", "ନୂତନ ବର୍ଷ ଦିବସ"),
            ("2018-01-02", "ଛେରଛେରା; ନୂତନ ବର୍ଷ ପରବର୍ତ୍ତୀ ଦିନ; ମନ୍ନମଙ୍କ ଜୟନ୍ତୀ; ମା ଶାକମ୍ଭରୀଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-01-03", "ସାବିତ୍ରୀବାଈ ଫୁଲେଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-01-06", "ମହର୍ଷି ଗୁରୁ ଗୋକୁଳଦାସଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-01-09", "ମହାରାଜା ଗମ୍ଭୀର ସିଂହଙ୍କ ଦେହାନ୍ତ ବାର୍ଷିକୀ"),
            ("2018-01-11", "ମିଶନାରୀ ଦିବସ"),
            ("2018-01-12", "ସ୍ୱାମୀ ବିବେକାନନ୍ଦଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-01-13", "ଭୋଗୀ; ଲୋହ୍ରି"),
            ("2018-01-14", "ଉତ୍ତରାୟଣ; ପୋଙ୍ଗଲ; ମକର ସଂକ୍ରାନ୍ତି; ମାଘ ବିହୁ"),
            ("2018-01-15", "କନୁମା; ତିରୁବଲ୍ଲୁବର ଦିବସ; ବାସି ଉତ୍ତରାୟଣ"),
            ("2018-01-16", "ଉଳବର ତିରୁନାଳ; ସନ୍ଥ ଜୋସେଫ ଭାଜଙ୍କ ଦିବସ"),
            ("2018-01-17", "ଶିଳ୍ପୀ ଦିବସ"),
            ("2018-01-18", "ସୋନମ ଲୋଛାର"),
            ("2018-01-20", "ଗେଣ୍ଡ ସିଂହଙ୍କ ଶହୀଦୀ ଦିବସ"),
            ("2018-01-21", "ହେମୁ କଳାଣୀଙ୍କ ଶହୀଦୀ ଦିବସ"),
            ("2018-01-22", "ବସନ୍ତ ପଞ୍ଚମୀ / ଶ୍ରୀ ପଞ୍ଚମୀ; ସତ୍ଗୁରୁ ରାମ ସିଂହଙ୍କ ଜୟନ୍ତୀ; ସାର୍ ଛୋଟୁ ରାମଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-01-23", "ନେତାଜୀ ସୁଭାଷ ଚନ୍ଦ୍ର ବୋଷଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-01-24", "କର୍ପୁରୀ ଠାକୁରଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-01-25", "ରାଜ୍ୟ ପ୍ରତିଷ୍ଠା ଦିବସ"),
            ("2018-01-26", "ଗଣତନ୍ତ୍ର ଦିବସ"),
            ("2018-01-31", "ଗୁରୁ ରବିଦାସଙ୍କ ଜୟନ୍ତୀ; ମେ-ଡାମ୍-ମେ-ଫି"),
            ("2018-02-10", "ସ୍ୱାମୀ ଦୟାନନ୍ଦ ସରସ୍ୱତୀଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-02-13", "ମହାଶିବରାତ୍ରି"),
            ("2018-02-15", "ଲୁଇ ଙ୍ଗାଇ ନି"),
            ("2018-02-19", "ଛତ୍ରପତି ଶିବାଜୀ ମହାରାଜଙ୍କ ଜୟନ୍ତୀ; ଶିବାଜୀଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-02-20", "ଜୋମି ନାମନି; ରାଜ୍ୟ ପ୍ରତିଷ୍ଠା ଦିବସ"),
            ("2018-02-23", "ଗାଡଗେ ମହାରାଜଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-02-25", "ଖେଳାଳି ଦିବସ"),
            ("2018-02-26", "ଅଖିଳ ସିକ୍କିମ ଖସ ଛେତ୍ରୀ ବାହୁନ କଲ୍ୟାଣ ସଂଘର ପ୍ରତିଷ୍ଠା ଦିବସ"),
            ("2018-03-01", "ଦୋଳ ପୂର୍ଣ୍ଣିମା; ଦୋଳଯାତ୍ରା; ହୋଲିକା ଦହନ"),
            ("2018-03-02", "ଚାପଚାର କୁଟ; ହୋଲା ମହଲ୍ଲା; ହୋଲି"),
            ("2018-03-08", "ଅନ୍ତର୍ଜାତୀୟ ମହିଳା ଦିବସ"),
            ("2018-03-18", "ଉଗାଦି; ଗୁଡ଼ି ପଡ଼ୱା; ଚେଟୀ ଚାଣ୍ଡ; ଚୈତ୍ର ଶୁକ୍ଲାଦି; ପ୍ରଥମ ନବରାତ୍ର"),
            ("2018-03-20", "ବୀରାଙ୍ଗନା ଅବନ୍ତୀବାଈଙ୍କ ଶହୀଦୀ ଦିବସ; ଭଗବାନ ମୀନେଶଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-03-21", "ନୌରୋଜ"),
            ("2018-03-23", "ଶହୀଦ-ଏ-ଆଜମ ଭଗତ ସିଂହ, ସୁଖଦେବ ଓ ରାଜଗୁରୁଙ୍କ ଶହୀଦୀ ଦିବସ"),
            ("2018-03-25", "ରାମ ନବମୀ"),
            ("2018-03-29", "ମହାବୀର ଜୟନ୍ତୀ; ମାଣ୍ଡି ଗୁରୁବାର"),
            ("2018-03-30", "ଗୁଡ୍ ଫ୍ରାଇଡେ; ହାଟକେଶ୍ୱରଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-03-31", "ପବିତ୍ର ଶନିବାର; ହନୁମାନଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-04-01", "ଇଷ୍ଟର ରବିବାର; ଉତ୍କଳ ଦିବସ; ହଜରତ ଅଲିଙ୍କ ଜନ୍ମଦିନ"),
            ("2018-04-02", "ଇଷ୍ଟର ସୋମବାର"),
            ("2018-04-05", "ବାବୁ ଜଗଜୀବନ ରାମଙ୍କ ଜୟନ୍ତୀ; ମହର୍ଷି କଶ୍ୟପ ଓ ମହାରାଜ ନିଷାଦ ରାଜଙ୍କ ଗ୍ରହ ଜୟନ୍ତୀ"),
            ("2018-04-08", "ଗୁରୁ ନାଭା ଦାସଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-04-11", "ମହାତ୍ମା ଜ୍ୟୋତିବା ଫୁଲେଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-04-12", "ଶ୍ରୀ ବଲ୍ଲଭାଚାର୍ଯ୍ୟଙ୍କ ଜୟନ୍ତୀ"),
            (
                "2018-04-14",
                "ଡକ୍ଟର ବି. ଆର. ଆମ୍ବେଦକରଙ୍କ ଜୟନ୍ତୀ; ପୁତାଣ୍ଡୁ; ବାଇଶାଖୀ; ବିଷୁ; ବୈଶାଖୀ; ବୋହାଗ ବିହୁ; "
                "ମହାବିଷୁବ ସଂକ୍ରାନ୍ତି; ମେଷାଦି (ତାମିଲ ନବବର୍ଷ ଦିବସ); ଶବ-ଇ-ମିରାଜ (ଆନୁମାନିକ)",
            ),
            ("2018-04-15", "ପହେଲା ବୋଇଶାଖ; ବିଷୁ (ଦ୍ୱିତୀୟ ଦିନ); ବୈଶାଖାଦି; ବୋହାଗ ବିହୁ; ହିମାଚଳ ଦିବସ"),
            ("2018-04-16", "ବୋହାଗ ବିହୁ"),
            ("2018-04-17", "ଚନ୍ଦ୍ରଶେଖରଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-04-18", "ଅକ୍ଷୟ ତୃତୀୟା; ଗୁରୁଦେବ କାଳୀଚରଣ ବ୍ରହ୍ମଙ୍କ ଜୟନ୍ତୀ; ଭଗବାନ ଶ୍ରୀ ପରଶୁରାମଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-04-20", "ଆଦି ଶଙ୍କରାଚାର୍ଯ୍ୟଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-04-21", "ଗରିଆ ପୂଜା; ସତୀ ସାଧନୀ ଦିବସ"),
            ("2018-04-23", "ଖୋଙ୍ଗଜମ ଦିବସ"),
            ("2018-04-30", "ବୁଦ୍ଧ ପୂର୍ଣ୍ଣିମା"),
            ("2018-05-01", "ମହାରାଷ୍ଟ୍ର ଦିବସ; ମେ ଦିବସ; ଶ୍ରମିକ ଦିବସ"),
            ("2018-05-03", "ବୀର କେଶରୀ ଚାନ୍ଦଙ୍କ ଶହୀଦୀ ଦିବସ"),
            ("2018-05-09", "ଗୁରୁ ରବୀନ୍ଦ୍ରନାଥଙ୍କ ଜୟନ୍ତୀ; ରବୀନ୍ଦ୍ରନାଥ ଠାକୁରଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-05-16", "ସିକ୍କିମ ରାଜ୍ୟ ଦିବସ"),
            ("2018-05-29", "ସ୍ୱର୍ଗତ ତେନ୍ଜିଙ୍ଗ ନୋର୍ଗେ ଶେର୍ପାଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-06-08", "ଯୀଶୁଙ୍କ ପବିତ୍ର ହୃଦୟର ପର୍ବ"),
            ("2018-06-15", "ଜମାତ୍-ଉଲ୍-ବିଦା; ୟଙ୍ଗ ମିଜୋ ଆସୋସିଏସନ ଦିବସ"),
            ("2018-06-16", "ଈଦ୍-ଉଲ୍-ଫିତର; ମହାରାଣା ପ୍ରତାପଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-06-17", "ଗୁରୁ ଅର୍ଜୁନ ଦେବଙ୍କ ଶହୀଦୀ ଦିବସ"),
            ("2018-06-20", "ବିଷ୍ଣୁ ପ୍ରସାଦ ରାଭାଙ୍କ ଦେହାନ୍ତ ବାର୍ଷିକୀ"),
            ("2018-06-21", "ମହେଶ ନବମୀ"),
            ("2018-06-24", "ନିର୍ଜଳା ଏକାଦଶୀ; ବୀରାଙ୍ଗନା ଦୁର୍ଗାବତୀଙ୍କ ଶହୀଦୀ ଦିବସ"),
            ("2018-06-27", "ମହାରାଜା ରଣଜିତ ସିଂହଙ୍କ ଦେହାନ୍ତ ବାର୍ଷିକୀ"),
            ("2018-06-28", "ସନ୍ଥ କବୀରଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-06-30", "ରେମନା ନି; ହୁଲ ଦିବସ"),
            ("2018-07-06", "ଦଲାଇ ଲାମାଙ୍କ ଜୟନ୍ତୀ; ମିଜୋ ହ୍ମେଇଚେ ଇନ୍ସୁଇଖାଉମ ପାଉଲ ଦିବସ"),
            ("2018-07-13", "ଭାନୁଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-07-14", "ରଥଯାତ୍ରା"),
            ("2018-07-16", "ହରେଲା"),
            ("2018-07-17", "ୟୁ ତିରୋଟ ସିଂଙ୍କ ଦେହାନ୍ତ ବାର୍ଷିକୀ"),
            ("2018-07-21", "ଖାର୍ଚି ପୂଜା"),
            ("2018-07-27", "ଗୁରୁ ପୂର୍ଣ୍ଣିମା; ସାରଥୀ ଦିବସ"),
            ("2018-07-31", "ଶହୀଦ ଉଧମ ସିଂହଙ୍କ ଶହୀଦୀ ଦିବସ"),
            ("2018-08-04", "କେର ପୂଜା"),
            ("2018-08-06", "ବୋନାଲୁ"),
            ("2018-08-09", "ଅନ୍ତର୍ଜାତୀୟ ଆଦିବାସୀ ଦିବସ"),
            ("2018-08-11", "କର୍କଟକ ବାବୁ; ହରେଲି"),
            ("2018-08-13", "ଦୁର୍ଗାଦାସ ରାଠୋରଙ୍କ ଜୟନ୍ତୀ; ଦେଶଭକ୍ତ ଦିବସ"),
            ("2018-08-15", "ନାଗ ପଞ୍ଚମୀ; ସ୍ୱାଧୀନତା ଦିବସ"),
            ("2018-08-16", "ପୁଡୁଚେରୀ ଆଇନତଃ ହସ୍ତାନ୍ତର ଦିବସ"),
            ("2018-08-17", "ତୁଳସୀଦାସଙ୍କ ଜୟନ୍ତୀ; ପାର୍ସୀ ନବବର୍ଷ; ପାର୍ସୀ ନବବର୍ଷ (ଶାହେନଶାହୀ)"),
            ("2018-08-19", "ମହାରାଜା ବୀର ବିକ୍ରମ କିଶୋର ମାଣିକ୍ୟ ବାହାଦୁରଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-08-20", "ନେପାଳୀ ଭାଷା ମାନ୍ୟତା ଦିବସ"),
            ("2018-08-22", "ଈଦ୍-ଉଲ୍-ଜୁହା (ବକ୍ରିଦ୍)"),
            ("2018-08-24", "ଓଣମ (ପ୍ରଥମ ଦିନ); ବରଲକ୍ଷ୍ମୀ ବ୍ରତ"),
            ("2018-08-25", "ଓଣମ; ଓଣମ (ଦ୍ୱିତୀୟ ଦିନ)"),
            ("2018-08-26", "ଓଣମ (ତୃତୀୟ ଦିନ); ରକ୍ଷା ବନ୍ଧନ"),
            ("2018-08-27", "ଓଣମ (ଚତୁର୍ଥ ଦିନ); ଶ୍ରୀ ନାରାୟଣ ଗୁରୁଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-08-28", "ଅୟ୍ୟଙ୍କାଳୀଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-08-30", "ଈଦ୍-ଏ-ଗଦୀର (ଆନୁମାନିକ)"),
            ("2018-09-01", "ହରଛଠ"),
            ("2018-09-03", "ଜନ୍ମାଷ୍ଟମୀ (ବୈଷ୍ଣବ)"),
            ("2018-09-11", "ଖେଜଡ଼ଲୀ ଶହୀଦୀ ଦିବସ"),
            ("2018-09-12", "ସାରାଗଢ଼ି ଦିବସ; ହରତାଳିକା ତିଜ"),
            ("2018-09-13", "ଗଣେଶ ଚତୁର୍ଥୀ; ଗଣେଶ ଚତୁର୍ଥୀ / ବିନାୟକ ଚତୁର୍ଥୀ"),
            ("2018-09-14", "ଗଣେଶ ଚତୁର୍ଥୀ (ଦ୍ୱିତୀୟ ଦିନ); ସମ୍ବତ୍ସରୀ ଦିବସ"),
            ("2018-09-17", "ବିଶ୍ୱକର୍ମା ପୂଜା"),
            ("2018-09-20", "କର୍ମା ପୂଜା; ଡୋଲ ଗ୍ୟାରସ"),
            ("2018-09-21", "ମହରମ; ଶ୍ରୀ ନାରାୟଣ ଗୁରୁଙ୍କ ଦେହାନ୍ତ ବାର୍ଷିକୀ"),
            ("2018-09-23", "ମହାରାଜା ହରି ସିଂହଙ୍କ ଜୟନ୍ତୀ; ହରିୟାଣା ଯୁଦ୍ଧ ବୀରମାନଙ୍କ ଶହୀଦୀ ଦିବସ"),
            ("2018-09-24", "ଅନନ୍ତ ଚତୁର୍ଦ୍ଦଶୀ"),
            ("2018-09-28", "ଭଗତ ସିଂହଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-10-02", "ମହାତ୍ମା ଗାନ୍ଧୀଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-10-05", "ସ୍ୱର୍ଗତ ନର ବାହାଦୁର ଭଣ୍ଡାରୀଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-10-08", "ବାଥୁକମ୍ମା; ମହାଳୟା; ସର୍ବ ପିତୃ ମୋକ୍ଷ ଅମାବାସ୍ୟା"),
            ("2018-10-10", "ମହାରାଜ ଅଗ୍ରସେନଙ୍କ ଜୟନ୍ତୀ; ମେରା ଚାଓରେନ ହୌବା; ଶାରଦ ନବରାତ୍ରି"),
            ("2018-10-16", "ଦଶହରା (ସପ୍ତମୀ); ବାବା ବାନ୍ଦା ସିଂହ ବାହାଦୁରଙ୍କ ଜୟନ୍ତୀ; ମହାସପ୍ତମୀ"),
            (
                "2018-10-17",
                "ଆୟୁଧ ପୂଜା; ଦଶହରା (ମହାନବମୀ); ଦଶହରା (ମହାଷ୍ଟମୀ); ଦୁର୍ଗାଷ୍ଟମୀ; ମହାନବମୀ; ମହାଷ୍ଟମୀ",
            ),
            ("2018-10-19", "ଦଶହରା; ବିଜୟା ଦଶମୀ"),
            (
                "2018-10-24",
                "ମହର୍ଷି ବାଲ୍ମୀକିଙ୍କ ଜୟନ୍ତୀ; ମହାରାଜ ଅଜମୋଧ ଦେବଙ୍କ ଜୟନ୍ତୀ; ସନ୍ଥ ଗୁରୁ ଟେକଚାନ୍ଦ ମହାରାଜ ସମାଧି ଉତ୍ସବ",
            ),
            ("2018-10-26", "ବିଲୟ ଦିବସ"),
            ("2018-10-27", "କରକ ଚତୁର୍ଥୀ (କରବା ଚୌଥ); କରବା ଚୌଥ"),
            ("2018-10-30", "ଚେହଲୁମ (ଆନୁମାନିକ)"),
            ("2018-10-31", "ଆଚାର୍ଯ୍ୟ ନରେନ୍ଦ୍ର ଦେବଙ୍କ ଜୟନ୍ତୀ; ସର୍ଦ୍ଦାର ବଲ୍ଲଭଭାଇ ପଟେଲଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-11-01", "କର୍ଣ୍ଣାଟକ ରାଜ୍ୟୋତ୍ସବ; କୁଟ; ନୂଆ ପଞ୍ଜାବ ଦିବସ; ପୁଡୁଚେରୀ ମୁକ୍ତି ଦିବସ; ହରିୟାଣା ଦିବସ"),
            ("2018-11-02", "ସର୍ବ ଆତ୍ମା ଦିବସ"),
            ("2018-11-06", "କାଳୀ ପୂଜା; ଦୀପାବଳି (ଦକ୍ଷିଣ ଭାରତ); ନରକ ଚତୁର୍ଦ୍ଦଶୀ"),
            ("2018-11-07", "ଦୀପାବଳି (ଦିୱାଲି)"),
            ("2018-11-08", "ଗୋବର୍ଦ୍ଧନ ପୂଜା; ଦୀପାବଳି (ବଳି ପ୍ରତିପଦା); ବିକ୍ରମ ସମ୍ବତ୍ ନବବର୍ଷ; ବିଶ୍ୱକର୍ମା ଦିବସ"),
            ("2018-11-09", "ଚିତ୍ରଗୁପ୍ତଙ୍କ ଜୟନ୍ତୀ; ଭାଇ ଦୂଜ; ୱାଙ୍ଗାଲା ପର୍ବ"),
            ("2018-11-13", "ଛଠ ପୂଜା; ପ୍ରତିହାର ଷଷ୍ଠୀ ବା ସୂର୍ଯ୍ୟ ଷଷ୍ଠୀ (ଛଠ ପୂଜା)"),
            ("2018-11-15", "ଜନଜାତୀୟ ଗୌରବ ଦିବସ; ବିରସା ମୁଣ୍ଡାଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-11-16", "କର୍ତ୍ତାର ସିଂହ ସରାଭାଙ୍କ ଶହୀଦୀ ଦିବସ; ବୀରାଙ୍ଗନା ଉଦା ଦେବୀଙ୍କ ଶହୀଦୀ ଦିବସ"),
            ("2018-11-21", "ମିଲାଦ୍-ଉନ୍-ନବୀ"),
            ("2018-11-22", "ଦେବ ଦୀପାବଳି"),
            ("2018-11-23", "ଗୁରୁ ନାନକଙ୍କ ଜୟନ୍ତୀ; ପୁଟ୍ଟପର୍ତ୍ତୀର ସତ୍ୟ ସାଇ ବାବାଙ୍କ ଜୟନ୍ତୀ; ସେଙ୍ଗ କୁଟ ସ୍ନେମ"),
            ("2018-11-24", "ଗୁରୁ ତେଗ ବାହାଦୁରଙ୍କ ଶହୀଦୀ ଦିବସ; ଲାଚିତ ଦିବସ"),
            ("2018-12-01", "ଶହୀଦ ବୀର ନାରାୟଣ ସିଂହଙ୍କ ଶହୀଦୀ ଦିବସ; ସ୍ୱଦେଶୀ ଆସ୍ଥା ଦିବସ"),
            ("2018-12-02", "ଅସମ ଦିବସ"),
            ("2018-12-03", "ବିଶ୍ୱ ଦିବ୍ୟାଙ୍ଗ ଦିବସ; ରାଜେନ୍ଦ୍ର ପ୍ରସାଦଙ୍କ ଜୟନ୍ତୀ; ସନ୍ଥ ଫ୍ରାନ୍ସିସ୍ ଜେଭିୟରଙ୍କ ଦିବସ"),
            ("2018-12-08", "ମରିୟମଙ୍କ ନିର୍ମଳ ଗର୍ଭଧାରଣ ପର୍ବ"),
            ("2018-12-10", "ଶହୀଦୀ ଦିବସ"),
            ("2018-12-12", "ନୁପି-ଲାଲ୍; ପା ଟୋଗନ ନେଙ୍ଗମିଞ୍ଜା ସାଙ୍ଗମାଙ୍କ ଦେହାନ୍ତ ବାର୍ଷିକୀ"),
            ("2018-12-18", "ଗୁରୁ ଘାସୀଦାସଙ୍କ ଜୟନ୍ତୀ; ୟୁ ସୋସୋ ଥାମାଙ୍କ ଦେହାନ୍ତ ବାର୍ଷିକୀ"),
            ("2018-12-19", "ଗୋଆ ମୁକ୍ତି ଦିବସ"),
            ("2018-12-22", "ଦତ୍ତାତ୍ରେୟଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-12-23", "ଚୌଧୁରୀ ଚରଣ ସିଂହଙ୍କ ଜୟନ୍ତୀ"),
            ("2018-12-24", "ବଡ଼ଦିନ ଉତ୍ସବ; ବଡ଼ଦିନ ପୂର୍ବସନ୍ଧ୍ୟା"),
            ("2018-12-25", "ବଡ଼ଦିନ"),
            (
                "2018-12-26",
                "ବକ୍ସିଂ ଡେ; ବଡ଼ଦିନ ଉତ୍ସବ; ବଡ଼ଦିନ ପରବର୍ତ୍ତୀ ଦିନ; ଯୋଡ଼ ମେଳା ଫତେହଗଡ଼ ସାହିବ; "
                "ଲିଙ୍ଗ୍ରି ନିକି ସି ଦୋନ୍ୟି ପୋଲୋ ୟୁଲ୍ଲୋ; ଶହୀଦ ଉଧମ ସିଂହଙ୍କ ଜୟନ୍ତୀ",
            ),
            ("2018-12-27", "ବଡ଼ଦିନ ଉତ୍ସବ; ବଡ଼ଦିନ ପରବର୍ତ୍ତୀ ଦିନ (ତୃତୀୟ ଦିନ); ଯୋଡ଼ ମେଳା ଫତେହଗଡ଼ ସାହିବ"),
            ("2018-12-28", "ବଡ଼ଦିନ ପରବର୍ତ୍ତୀ ଦିନ (ଚତୁର୍ଥ ଦିନ); ଯୋଡ଼ ମେଳା ଫତେହଗଡ଼ ସାହିବ"),
            (
                "2018-12-30",
                "ତାମୁ ଲୋଛାର; ନେତାଜୀ ସୁଭାଷ ଚନ୍ଦ୍ର ବୋଷଙ୍କ ଦ୍ୱାରା ସ୍ୱାଧୀନ ଭାରତରେ ପ୍ରଥମ ପତାକା ଉତ୍ତୋଳନ; "
                "ୟୁ କିଆଙ୍ଗ ନଙ୍ଗବାହଙ୍କ ଦେହାନ୍ତ ବାର୍ଷିକୀ",
            ),
            ("2018-12-31", "ନୂତନ ବର୍ଷ ପୂର୍ବସନ୍ଧ୍ୟା"),
        )

    def test_l10n_pa(self):
        self.assertLocalizedHolidays(
            "pa",
            ("2018-01-01", "ਨਵੇਂ ਸਾਲ ਦਾ ਦਿਨ"),
            ("2018-01-02", "ਛੇਰਛੇਰਾ; ਨਵੇਂ ਸਾਲ ਤੋਂ ਬਾਅਦ ਦਾ ਦਿਨ; ਮਾਂ ਸ਼ਾਕੰਭਰੀ ਜਯੰਤੀ; ਮੰਨਮ ਜਯੰਤੀ"),
            ("2018-01-03", "ਸਾਵਿਤਰੀਬਾਈ ਫੂਲੇ ਜਯੰਤੀ"),
            ("2018-01-06", "ਮਹਾਰਿਸ਼ੀ ਗੁਰੂ ਗੋਕੁਲਦਾਸ ਜਯੰਤੀ"),
            ("2018-01-09", "ਮਹਾਰਾਜਾ ਗੰਭੀਰ ਸਿੰਘ ਦੀ ਬਰਸੀ"),
            ("2018-01-11", "ਮਿਸ਼ਨਰੀ ਦਿਵਸ"),
            ("2018-01-12", "ਸਵਾਮੀ ਵਿਵੇਕਾਨੰਦ ਜਯੰਤੀ"),
            ("2018-01-13", "ਭੋਗੀ; ਲੋਹੜੀ"),
            ("2018-01-14", "ਉੱਤਰਾਯਣ; ਪੋਂਗਲ; ਮਕਰ ਸੰਕ੍ਰਾਂਤੀ; ਮਾਘ ਬਿਹੂ"),
            ("2018-01-15", "ਕਨੁਮਾ; ਤਿਰੂਵੱਲੂਵਰ ਦਿਵਸ; ਵਾਸੀ ਉੱਤਰਾਯਣ"),
            ("2018-01-16", "ਉਝਾਵਰ ਥਿਰੂਨਲ; ਸੰਤ ਜੋਸਫ਼ ਵਾਜ਼ ਦਿਵਸ"),
            ("2018-01-17", "ਸ਼ਿਲਪੀ ਦਿਵਸ"),
            ("2018-01-18", "ਸੋਨਮ ਲੋਛਾਰ"),
            ("2018-01-20", "ਗੇਂਦ ਸਿੰਘ ਦਾ ਸ਼ਹੀਦੀ ਦਿਹਾੜਾ"),
            ("2018-01-21", "ਹੇਮੂ ਕਲਾਣੀ ਦਾ ਸ਼ਹੀਦੀ ਦਿਹਾੜਾ"),
            (
                "2018-01-22",
                "ਬਸੰਤ ਪੰਚਮੀ / ਸ੍ਰੀ ਪੰਚਮੀ; ਸਤਿਗੁਰੂ ਰਾਮ ਸਿੰਘ ਜੀ ਦਾ ਜਨਮ ਦਿਹਾੜਾ; ਸਰ ਛੋਟੂ ਰਾਮ ਜੀ ਦਾ ਜਨਮ ਦਿਹਾੜਾ",
            ),
            ("2018-01-23", "ਨੇਤਾਜੀ ਸੁਭਾਸ਼ ਚੰਦਰ ਬੋਸ ਜਯੰਤੀ"),
            ("2018-01-24", "ਕਰਪੂਰੀ ਠਾਕੁਰ ਜਯੰਤੀ"),
            ("2018-01-25", "ਰਾਜ ਸਥਾਪਨਾ ਦਿਵਸ"),
            ("2018-01-26", "ਗਣਤੰਤਰ ਦਿਵਸ"),
            ("2018-01-31", "ਗੁਰੂ ਰਵਿਦਾਸ ਜੀ ਦਾ ਜਨਮ ਦਿਹਾੜਾ; ਮੇ-ਡਾਮ-ਮੇ-ਫੀ"),
            ("2018-02-10", "ਸਵਾਮੀ ਦਯਾਨੰਦ ਸਰਸਵਤੀ ਜਯੰਤੀ"),
            ("2018-02-13", "ਮਹਾ ਸ਼ਿਵਰਾਤਰੀ"),
            ("2018-02-15", "ਲੁਈ ਨਗਾਈ ਨੀ"),
            ("2018-02-19", "ਛਤਰਪਤੀ ਸ਼ਿਵਾਜੀ ਮਹਾਰਾਜ ਜਯੰਤੀ; ਸ਼ਿਵਾਜੀ ਜਯੰਤੀ"),
            ("2018-02-20", "ਜ਼ੋਮੀ ਨਾਮਨੀ; ਰਾਜ ਸਥਾਪਨਾ ਦਿਵਸ"),
            ("2018-02-23", "ਗਾਡਗੇ ਮਹਾਰਾਜ ਜਯੰਤੀ"),
            ("2018-02-25", "ਖਿਡਾਰੀਆਂ ਦਾ ਦਿਵਸ"),
            ("2018-02-26", "ਅਖਿਲ ਸਿੱਕਿਮ ਖਾਸ ਛੇਤਰੀ ਬਾਹੁਨ ਕਲਿਆਣ ਸੰਘ ਦਾ ਸਥਾਪਨਾ ਦਿਵਸ"),
            ("2018-03-01", "ਡੋਲਾ ਪੂਰਨਿਮਾ; ਦੋਲਯਾਤਰਾ; ਹੋਲਿਕਾ ਦਹਨ"),
            ("2018-03-02", "ਚਾਪਚਰ ਕੁਟ; ਹੋਲਾ ਮੁਹੱਲਾ; ਹੋਲੀ"),
            ("2018-03-08", "ਅੰਤਰਰਾਸ਼ਟਰੀ ਮਹਿਲਾ ਦਿਵਸ"),
            ("2018-03-18", "ਉਗਾਦੀ; ਗੁੜੀ ਪਦਵਾ; ਚੇਤੀ ਚੰਦ; ਚੈਤਰਾ ਸ਼ੁਕਲਦੀ; ਪਹਿਲਾ ਨਵਰਾਤਰਾ"),
            ("2018-03-20", "ਭਗਵਾਨ ਮੀਨੇਸ਼ ਜਯੰਤੀ; ਵੀਰਾਂਗਨਾ ਅਵੰਤੀਬਾਈ ਦਾ ਸ਼ਹੀਦੀ ਦਿਹਾੜਾ"),
            ("2018-03-21", "ਨੌਰੋਜ਼"),
            ("2018-03-23", "ਸ਼ਹੀਦ-ਏ-ਆਜ਼ਮ ਭਗਤ ਸਿੰਘ, ਸੁਖਦੇਵ ਅਤੇ ਰਾਜਗੁਰੂ ਦਾ ਸ਼ਹੀਦੀ ਦਿਹਾੜਾ"),
            ("2018-03-25", "ਰਾਮ ਨੌਮੀ"),
            ("2018-03-29", "ਮਹਾਵੀਰ ਜੈਯੰਤੀ; ਮੌਂਡੀ ਵੀਰਵਾਰ"),
            ("2018-03-30", "ਗੁੱਡ ਫਰਾਈਡੇ; ਹਾਟਕੇਸ਼ਵਰ ਜਯੰਤੀ"),
            ("2018-03-31", "ਪਵਿੱਤਰ ਸ਼ਨੀਚਰਵਾਰ; ਹਨੂਮਾਨ ਜਯੰਤੀ"),
            ("2018-04-01", "ਈਸਟਰ ਐਤਵਾਰ; ਉਤਕਲ ਦਿਵਸ; ਹਜ਼ਰਤ ਅਲੀ ਦਾ ਜਨਮਦਿਨ"),
            ("2018-04-02", "ਈਸਟਰ ਸੋਮਵਾਰ"),
            ("2018-04-05", "ਬਾਬੂ ਜਗਜੀਵਨ ਰਾਮ ਜਯੰਤੀ; ਮਹਾਰਿਸ਼ੀ ਕਸ਼ਯਪ ਅਤੇ ਮਹਾਰਾਜ ਨਿਸ਼ਾਦ ਰਾਜ ਦੀ ਗ੍ਰਹਿ ਜਯੰਤੀ"),
            ("2018-04-08", "ਗੁਰੂ ਨਾਭਾ ਦਾਸ ਜੀ ਦਾ ਜਨਮ ਦਿਹਾੜਾ"),
            ("2018-04-11", "ਮਹਾਤਮਾ ਜੋਤੀਬਾ ਫੂਲੇ ਜਯੰਤੀ"),
            ("2018-04-12", "ਸ਼੍ਰੀ ਵੱਲਭਾਚਾਰਯ ਜਯੰਤੀ"),
            (
                "2018-04-14",
                "ਜਨਮ ਦਿਨ ਡਾ: ਬੀ.ਆਰ. ਅੰਬੇਡਕਰ; ਪੁਥੰਡੂ; ਬੋਹਾਗ ਬਿਹੂ; ਮਹਾ ਵਿਸ਼ੁਵ ਸੰਕ੍ਰਾਂਤੀ; ਮੇਸ਼ਾਦੀ"
                " (ਤਾਮਿਲ ਨਵੇਂ ਸਾਲ ਦਾ ਦਿਨ); ਵਿਸ਼ੂ; ਵਿਸਾਖੀ; ਸ਼ਬ-ਏ-ਮਿਰਾਜ਼ (ਅਨੁਮਾਨਿਤ)",
            ),
            ("2018-04-15", "ਪੋਹੇਲਾ ਬੋਸ਼ਾਖ; ਬੋਹਾਗ ਬਿਹੂ; ਵਿਸ਼ੂ (ਦਿਨ 2); ਵੈਸਾਖਦੀ; ਹਿਮਾਚਲ ਦਿਵਸ"),
            ("2018-04-16", "ਬੋਹਾਗ ਬਿਹੂ"),
            ("2018-04-17", "ਚੰਦਰਸ਼ੇਖਰ ਜਯੰਤੀ"),
            (
                "2018-04-18",
                "ਅਕਸ਼ੈ ਤ੍ਰਿਤੀਆ; ਗੁਰੂਦੇਵ ਕਾਲੀਚਰਨ ਬ੍ਰਹਮਾ ਜਯੰਤੀ; ਭਗਵਾਨ ਸ਼੍ਰੀ ਪਰਸ਼ੁਰਾਮ ਜੀ ਦਾ ਜਨਮ ਦਿਹਾੜਾ",
            ),
            ("2018-04-20", "ਆਦਿ ਸ਼ੰਕਰਾਚਾਰਯ ਜਯੰਤੀ"),
            ("2018-04-21", "ਗੜੀਆ ਪੂਜਾ; ਸਤੀ ਸਾਧਨੀ ਦਿਵਸ"),
            ("2018-04-23", "ਖੋਂਗਜੋਮ ਦਿਵਸ"),
            ("2018-04-30", "ਬੁੱਧ ਪੂਰਨਿਮਾ"),
            ("2018-05-01", "ਮਈ ਦਿਵਸ; ਮਜ਼ਦੂਰ ਦਿਵਸ; ਮਹਾਰਾਸ਼ਟਰ ਦਿਵਸ"),
            ("2018-05-03", "ਵੀਰ ਕੇਸਰੀ ਚੰਦ ਦਾ ਸ਼ਹੀਦੀ ਦਿਹਾੜਾ"),
            ("2018-05-09", "ਗੁਰੂ ਰਬਿੰਦਰਨਾਥ ਜਯੰਤੀ; ਰਬਿੰਦਰਨਾਥ ਟੈਗੋਰ ਜਯੰਤੀ"),
            ("2018-05-16", "ਸਿੱਕਮ ਰਾਜ ਦਿਵਸ"),
            ("2018-05-29", "ਸਵਰਗਵਾਸੀ ਤੇਨਜ਼ਿੰਗ ਨੋਰਗੇ ਸ਼ੇਰਪਾ ਜਯੰਤੀ"),
            ("2018-06-08", "ਯਿਸੂ ਦੇ ਪਵਿੱਤਰ ਦਿਲ ਦਾ ਤਿਉਹਾਰ"),
            ("2018-06-15", "ਜਮਾਤ-ਉਲ-ਵਿਦਾ; ਯੰਗ ਮਿਜ਼ੋ ਐਸੋਸੀਏਸ਼ਨ ਦਿਵਸ"),
            ("2018-06-16", "ਈਦ-ਉੱਲ-ਫਿਤਰ; ਮਹਾਰਾਣਾ ਪ੍ਰਤਾਪ ਜਯੰਤੀ"),
            ("2018-06-17", "ਸ਼੍ਰੀ ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ ਦਾ ਸ਼ਹੀਦੀ ਦਿਹਾੜਾ"),
            ("2018-06-20", "ਬਿਸ਼ਨੁ ਪ੍ਰਸਾਦ ਰਾਭਾ ਦੀ ਬਰਸੀ"),
            ("2018-06-21", "ਮਹੇਸ਼ ਨਵਮੀ"),
            ("2018-06-24", "ਨਿਰਜਲਾ ਇਕਾਦਸ਼ੀ; ਵੀਰਾਂਗਨਾ ਦੁਰਗਾਵਤੀ ਦਾ ਸ਼ਹੀਦੀ ਦਿਹਾੜਾ"),
            ("2018-06-27", "ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਜੀ ਦੀ ਬਰਸੀ"),
            ("2018-06-28", "ਸੰਤ ਕਬੀਰ ਜੀ ਦਾ ਜਨਮ ਦਿਹਾੜਾ"),
            ("2018-06-30", "ਰੇਮਨਾ ਨੀ; ਹੁਲ ਦਿਵਸ"),
            ("2018-07-06", "ਦਲਾਈ ਲਾਮਾ ਜਯੰਤੀ; ਮਿਜ਼ੋ ਹਮੇਇਚ੍ਹੇ ਇਨਸੁਇਹਖਾਮ ਪੌਲ ਦਿਵਸ"),
            ("2018-07-13", "ਭਾਨੂ ਜਯੰਤੀ"),
            ("2018-07-14", "ਰੱਥ ਯਾਤਰਾ"),
            ("2018-07-16", "ਹਰੇਲਾ"),
            ("2018-07-17", "ਯੂ ਤਿਰੋਤ ਸਿੰਘ ਦੀ ਬਰਸੀ"),
            ("2018-07-21", "ਖਾਰਚੀ ਪੂਜਾ"),
            ("2018-07-27", "ਗੁਰੂ ਪੂਰਨਿਮਾ; ਚਾਲਕ ਦਿਵਸ"),
            ("2018-07-31", "ਸ਼ਹੀਦ ਊਧਮ ਸਿੰਘ ਜੀ ਦਾ ਸ਼ਹੀਦੀ ਦਿਹਾੜਾ"),
            ("2018-08-04", "ਕੇਰ ਪੂਜਾ"),
            ("2018-08-06", "ਬੋਨਾਲੂ"),
            ("2018-08-09", "ਆਦਿਵਾਸੀ ਲੋਕਾਂ ਦਾ ਅੰਤਰਰਾਸ਼ਟਰੀ ਦਿਵਸ"),
            ("2018-08-11", "ਕਰਕਟਕ ਵਾਵੂ; ਹਰੇਲੀ"),
            ("2018-08-13", "ਦੁਰਗਾਦਾਸ ਰਾਠੌੜ ਜਯੰਤੀ; ਦੇਸ਼ਭਗਤ ਦਿਵਸ"),
            ("2018-08-15", "ਨਾਗ ਪੰਚਮੀ; ਸੁਤੰਤਰਤਾ ਦਿਵਸ"),
            ("2018-08-16", "ਪੁਡੂਚੇਰੀ ਡੀ ਜਿਊਰ ਟ੍ਰਾਂਸਫਰ ਦਿਵਸ"),
            ("2018-08-17", "ਤੁਲਸੀਦਾਸ ਜਯੰਤੀ; ਪਾਰਸੀ ਨਵਾਂ ਸਾਲ; ਪਾਰਸੀ ਨਵਾਂ ਸਾਲ (ਸ਼ਾਹਨਸ਼ਾਹੀ)"),
            ("2018-08-19", "ਮਹਾਰਾਜਾ ਬੀਰ ਬਿਕਰਮ ਕਿਸ਼ੋਰ ਮਾਣਿਕਿਆ ਬਹਾਦੁਰ ਜਯੰਤੀ"),
            ("2018-08-20", "ਨੇਪਾਲੀ ਭਾਸ਼ਾ ਮਾਨਤਾ ਦਿਵਸ"),
            ("2018-08-22", "ਈਦ-ਉਲ-ਜ਼ੁਹਾ (ਬਕਰੀਦ)"),
            ("2018-08-24", "ਓਣਮ (ਪਹਿਲਾ ਦਿਨ); ਵਰਲਕਸ਼ਮੀ ਵਰਤ"),
            ("2018-08-25", "ਓਣਮ (ਦੂਜਾ ਦਿਨ); ਓਨਮ"),
            ("2018-08-26", "ਓਣਮ (ਤੀਜਾ ਦਿਨ); ਰੱਖੜੀ"),
            ("2018-08-27", "ਓਣਮ (ਚੌਥਾ ਦਿਨ); ਸ੍ਰੀ ਨਾਰਾਇਣ ਗੁਰੂ ਜਯੰਤੀ"),
            ("2018-08-28", "ਅਯੰਕਾਲੀ ਜਯੰਤੀ"),
            ("2018-08-30", "ਈਦ-ਏ-ਗਦੀਰ (ਅਨੁਮਾਨਿਤ)"),
            ("2018-09-01", "ਹਰਛੱਠ"),
            ("2018-09-03", "ਜਨਮਾਸ਼ਟਮੀ (ਵੈਸ਼ਨਵ)"),
            ("2018-09-11", "ਖੇਜੜਲੀ ਸ਼ਹੀਦੀ ਦਿਹਾੜਾ"),
            ("2018-09-12", "ਸਾਰਾਗੜ੍ਹੀ ਦਿਵਸ; ਹਰਤਾਲਿਕਾ ਤੀਜ"),
            ("2018-09-13", "ਗਣੇਸ਼ ਚਤੁਰਥੀ; ਗਣੇਸ਼ ਚਤੁਰਥੀ / ਵਿਨਾਇਕ ਚਤੁਰਥੀ"),
            ("2018-09-14", "ਗਣੇਸ਼ ਚਤੁਰਥੀ (ਦੂਜਾ ਦਿਨ); ਸੰਵਤਸਰੀ ਦਿਵਸ"),
            ("2018-09-17", "ਵਿਸ਼ਵਕਰਮਾ ਪੂਜਾ"),
            ("2018-09-20", "ਕਰਮਾ ਪੂਜਾ; ਡੋਲ ਗਿਆਰਸ"),
            ("2018-09-21", "ਮੁਹੱਰਮ; ਸ੍ਰੀ ਨਾਰਾਇਣ ਗੁਰੂ ਦੀ ਬਰਸੀ"),
            ("2018-09-23", "ਮਹਾਰਾਜਾ ਹਰੀ ਸਿੰਘ ਜੀ ਦਾ ਜਨਮ ਦਿਹਾੜਾ; ਹਰਿਆਣਾ ਦੇ ਯੁੱਧ ਵੀਰਾਂ ਦਾ ਸ਼ਹੀਦੀ ਦਿਹਾੜਾ"),
            ("2018-09-24", "ਅਨੰਤ ਚਤੁਰਦਸ਼ੀ"),
            ("2018-09-28", "ਸ਼ਹੀਦ ਭਗਤ ਸਿੰਘ ਜੀ ਦਾ ਜਨਮ ਦਿਹਾੜਾ"),
            ("2018-10-02", "ਜਨਮ ਦਿਵਸ ਮਹਾਤਮਾ ਗਾਂਧੀ ਜੀ"),
            ("2018-10-05", "ਸਵਰਗਵਾਸੀ ਨਰ ਬਹਾਦੁਰ ਭੰਡਾਰੀ ਜਯੰਤੀ"),
            ("2018-10-08", "ਬਥੁਕੰਮਾ; ਮਹਾਲਿਆ; ਸਰਵ ਪਿਤਰ ਮੋਕਸ਼ ਅਮਾਵਸਿਆ"),
            ("2018-10-10", "ਮਹਾਰਾਜਾ ਅਗਰਸੈਨ ਜੀ ਦਾ ਜਨਮ ਦਿਹਾੜਾ; ਮੇਰਾ ਚਾਓਰੇਨ ਹੌਬਾ; ਸ਼ਾਰਦ ਨਵਰਾਤਰੀ"),
            ("2018-10-16", "ਦੁਸਹਿਰਾ (ਸਪਤਮੀ); ਬਾਬਾ ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਜੀ ਦਾ ਜਨਮ ਦਿਹਾੜਾ; ਮਹਾਸਪਤਮੀ"),
            (
                "2018-10-17",
                "ਆਯੁਧ ਪੂਜਾ; ਦੁਰਗਾਸ਼ਟਮੀ; ਦੁਸਹਿਰਾ (ਮਹਾਅਸ਼ਟਮੀ); ਦੁਸਹਿਰਾ (ਮਹਾਨਵਮੀ); ਮਹਾਅਸ਼ਟਮੀ; ਮਹਾਨਵਮੀ",
            ),
            ("2018-10-19", "ਦੁਸਹਿਰਾ; ਵਿਜਯਾਦਸ਼ਮੀ"),
            (
                "2018-10-24",
                "ਮਹਾਰਾਜ ਅਜਮੋਢ ਦੇਵ ਜਯੰਤੀ; ਮਹਾਰਿਸ਼ੀ ਵਾਲਮੀਕੀ ਜਯੰਤੀ; ਸੰਤ ਗੁਰੂ ਟੇਕਚੰਦ ਮਹਾਰਾਜ ਸਮਾਧੀ ਉਤਸਵ",
            ),
            ("2018-10-26", "ਵਿਲਯ ਦਿਵਸ"),
            ("2018-10-27", "ਕਰਕ ਚਤੁਰਥੀ (ਕਰਵਾ ਚੌਥ); ਕਰਵਾ ਚੌਥ"),
            ("2018-10-30", "ਚਹਿਲੁਮ (ਅਨੁਮਾਨਿਤ)"),
            ("2018-10-31", "ਆਚਾਰਯ ਨਰਿੰਦਰ ਦੇਵ ਜਯੰਤੀ; ਸਰਦਾਰ ਵੱਲਭਭਾਈ ਪਟੇਲ ਜਯੰਤੀ"),
            ("2018-11-01", "ਕਰਨਾਟਕ ਰਾਜਯੋਤਸਵ; ਕੁਟ; ਨਵਾਂ ਪੰਜਾਬ ਦਿਵਸ; ਪੁਡੂਚੇਰੀ ਮੁਕਤੀ ਦਿਵਸ; ਹਰਿਆਣਾ ਦਿਵਸ"),
            ("2018-11-02", "ਸਾਰੀਆਂ ਰੂਹਾਂ ਦਾ ਦਿਵਸ"),
            ("2018-11-06", "ਕਾਲੀ ਪੂਜਾ; ਦੀਪਾਵਲੀ (ਦੱਖਣੀ ਭਾਰਤ); ਨਰਕ ਚਤੁਰਦਾਸੀ"),
            ("2018-11-07", "ਦੀਵਾਲੀ (ਦੀਪਵਾਲੀ)"),
            ("2018-11-08", "ਗੁਜਰਾਤੀ ਨਵਾਂ ਸਾਲ; ਗੋਵਰਧਨ ਪੂਜਾ; ਦੀਵਾਲੀ (ਬਲੀ ਪ੍ਰਤਿਪਦਾ); ਵਿਸ਼ਵਕਰਮਾ ਦਿਵਸ"),
            ("2018-11-09", "ਚਿਤਰਗੁਪਤ ਜਯੰਤੀ; ਭਾਈ ਦੂਜ; ਵਾਂਗਲਾ ਤਿਉਹਾਰ"),
            ("2018-11-13", "ਛੱਠ ਪੂਜਾ; ਪ੍ਰਤਿਹਾਰ ਸ਼ਸ਼ਠੀ ਜਾਂ ਸੂਰਜ ਸ਼ਸ਼ਠੀ (ਛੱਠ ਪੂਜਾ)"),
            ("2018-11-15", "ਜਨਜਾਤੀਯ ਗੌਰਵ ਦਿਵਸ; ਬਿਰਸਾ ਮੁੰਡਾ ਜਯੰਤੀ"),
            ("2018-11-16", "ਕਰਤਾਰ ਸਿੰਘ ਸਰਾਭਾ ਜੀ ਦਾ ਸ਼ਹੀਦੀ ਦਿਹਾੜਾ; ਵੀਰਾਂਗਨਾ ਊਦਾ ਦੇਵੀ ਦਾ ਸ਼ਹੀਦੀ ਦਿਹਾੜਾ"),
            ("2018-11-21", "ਮਿਲਾਦ-ਉੱਨ-ਨਬੀ"),
            ("2018-11-22", "ਦੇਵ ਦੀਵਾਲੀ"),
            (
                "2018-11-23",
                "ਗੁਰਪੁਰਬ ਸਾਹਿਬ ਸ੍ਰੀ ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ; ਪੁੱਟਪਾਰਥੀ ਦੇ ਸਤਿਆ ਸਾਈ ਬਾਬਾ ਜਯੰਤੀ; ਸੇਂਗ ਕੁਟ ਸਨੇਮ",
            ),
            ("2018-11-24", "ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ ਦਾ ਸ਼ਹੀਦੀ ਦਿਹਾੜਾ; ਲਾਚਿਤ ਦਿਵਸ"),
            ("2018-12-01", "ਮੂਲ ਨਿਵਾਸੀ ਆਸਥਾ ਦਿਵਸ; ਸ਼ਹੀਦ ਵੀਰ ਨਾਰਾਇਣ ਸਿੰਘ ਦਾ ਸ਼ਹੀਦੀ ਦਿਹਾੜਾ"),
            ("2018-12-02", "ਅਸਾਮ ਦਿਵਸ"),
            ("2018-12-03", "ਰਾਜੇਂਦਰ ਪ੍ਰਸਾਦ ਜਯੰਤੀ; ਵਿਸ਼ਵ ਦਿਵਿਆਂਗ ਦਿਵਸ; ਸੰਤ ਫ੍ਰਾਂਸਿਸ ਜ਼ੇਵੀਅਰ ਦਾ ਤਿਉਹਾਰ"),
            ("2018-12-08", "ਮਰਿਯਮ ਦੇ ਨਿਰਮਲ ਗਰਭਧਾਰਣ ਦਾ ਤਿਉਹਾਰ"),
            ("2018-12-10", "ਸ਼ਹੀਦੀ ਦਿਵਸ"),
            ("2018-12-12", "ਨੂਪੀ-ਲਾਲ; ਪਾ ਟੋਗਨ ਨੇਂਗਮਿੰਜਾ ਸੰਗਮਾ ਦੀ ਬਰਸੀ"),
            ("2018-12-18", "ਗੁਰੂ ਘਾਸੀਦਾਸ ਜਯੰਤੀ; ਯੂ ਸੋਸੋ ਥਾਮਾ ਦੀ ਬਰਸੀ"),
            ("2018-12-19", "ਗੋਆ ਮੁਕਤੀ ਦਿਵਸ"),
            ("2018-12-22", "ਦੱਤਾਤ੍ਰੇਯ ਜਯੰਤੀ"),
            ("2018-12-23", "ਚੌਧਰੀ ਚਰਨ ਸਿੰਘ ਜਯੰਤੀ"),
            ("2018-12-24", "ਕ੍ਰਿਸਮਸ ਤਿਉਹਾਰ; ਕ੍ਰਿਸਮਿਸ ਦੀ ਪੂਰਵ ਸੰਧਿਆ"),
            ("2018-12-25", "ਕ੍ਰਿਸਮਿਸ ਦਿਵਸ"),
            (
                "2018-12-26",
                "ਕ੍ਰਿਸਮਸ ਤਿਉਹਾਰ; ਕ੍ਰਿਸਮਸ ਤੋਂ ਬਾਅਦ ਦਾ ਦਿਨ; ਜੋੜ ਮੇਲਾ ਫਤਿਹਗੜ੍ਹ ਸਾਹਿਬ; ਬਾਕਸਿੰਗ ਡੇ; "
                "ਲਿੰਗਰੀ ਨਿਕੀ ਸੀ ਡੋਨੀ ਪੋਲੋ ਯੁੱਲੋ; ਸ਼ਹੀਦ ਊਧਮ ਸਿੰਘ ਜੀ ਦਾ ਜਨਮ ਦਿਹਾੜਾ",
            ),
            ("2018-12-27", "ਕ੍ਰਿਸਮਸ ਤਿਉਹਾਰ; ਕ੍ਰਿਸਮਸ ਤੋਂ ਬਾਅਦ ਦਾ ਦਿਨ (ਤੀਜਾ ਦਿਨ); ਜੋੜ ਮੇਲਾ ਫਤਿਹਗੜ੍ਹ ਸਾਹਿਬ"),
            ("2018-12-28", "ਕ੍ਰਿਸਮਸ ਤੋਂ ਬਾਅਦ ਦਾ ਦਿਨ (ਚੌਥਾ ਦਿਨ); ਜੋੜ ਮੇਲਾ ਫਤਿਹਗੜ੍ਹ ਸਾਹਿਬ"),
            (
                "2018-12-30",
                "ਤਾਮੂ ਲੋਛਾਰ; ਨੇਤਾਜੀ ਸੁਭਾਸ਼ ਚੰਦਰ ਬੋਸ ਵੱਲੋਂ ਆਜ਼ਾਦ ਭਾਰਤ ਦਾ ਪਹਿਲਾ ਝੰਡਾ ਲਹਿਰਾਉਣਾ; ਯੂ "
                "ਕਿਆਂਗ ਨੋਂਗਬਾਹ ਦੀ ਬਰਸੀ",
            ),
            ("2018-12-31", "ਨਵੇਂ ਸਾਲ ਦੀ ਪੂਰਵ ਸੰਧਿਆ"),
        )

    def test_l10n_ta(self):
        self.assertLocalizedHolidays(
            "ta",
            ("2018-01-01", "புத்தாண்டு தினம்"),
            ("2018-01-02", "அன்னை சாகம்பரி ஜெயந்தி; செர்செரா; புத்தாண்டுக்குப் பிந்தைய நாள்; மன்னம் ஜெயந்தி"),
            ("2018-01-03", "சாவித்ரிபாய் புலே ஜெயந்தி"),
            ("2018-01-06", "மகரிஷி குரு கோகுல்தாஸ் ஜெயந்தி"),
            ("2018-01-09", "மகாராஜா கம்பீர் சிங்கின் நினைவு நாள்"),
            ("2018-01-11", "மிஷனரி தினம்"),
            ("2018-01-12", "சுவாமி விவேகானந்தர் ஜெயந்தி"),
            ("2018-01-13", "போகி; லோஹ்ரி"),
            ("2018-01-14", "உத்தராயண் நாள்; பொங்கல்; மகர சங்கராந்தி; மாக் பிஹூ"),
            ("2018-01-15", "கனுமா; திருவள்ளுவர் நாள்; வாசி உத்தராயணம்"),
            ("2018-01-16", "உழவர் திருநாள்; புனித ஜோசப் வாஸ் நாள்"),
            ("2018-01-17", "சிற்பி தினம்"),
            ("2018-01-18", "சோனம் லோச்சார்"),
            ("2018-01-20", "கேந்த் சிங்கின் ஷஹீதி தினம்"),
            ("2018-01-21", "ஹேமு கலானியின் ஷஹீதி தினம்"),
            ("2018-01-22", "சத்குரு ராம் சிங் ஜெயந்தி; சர் சோட்டு ராம் ஜெயந்தி; வசந்த பஞ்சமி / ஸ்ரீ பஞ்சமி"),
            ("2018-01-23", "நேதாஜி சுபாஷ் சந்திர போஸ் ஜெயந்தி"),
            ("2018-01-24", "கர்பூரி தாக்கூர் ஜெயந்தி"),
            ("2018-01-25", "மாநில உருவாக்க நாள்"),
            ("2018-01-26", "குடியரசு நாள்"),
            ("2018-01-31", "குரு ரவி தாஸின் பிறந்தநாள்; மே-டாம்-மே-ஃபி"),
            ("2018-02-10", "சுவாமி தயானந்த சரஸ்வதி ஜெயந்தி"),
            ("2018-02-13", "மகா சிவராத்திரி"),
            ("2018-02-15", "லுயி நகாய் நி"),
            ("2018-02-19", "சத்ரபதி சிவாஜி மகாராஜ் ஜெயந்தி; சிவாஜி ஜெயந்தி"),
            ("2018-02-20", "சோமி நாம்னி; மாநில உருவாக்க நாள்"),
            ("2018-02-23", "காட்கே மகாராஜ் ஜெயந்தி"),
            ("2018-02-25", "விளையாட்டு வீரர்கள் தினம்"),
            ("2018-02-26", "அகில் சிக்கிம் காஸ் சேத்ரி பஹுன் கல்யாண் சங்கத்தின் நிறுவன நாள்"),
            ("2018-03-01", "டோலா பௌர்ணமி; தோலயாத்திரை; ஹோலிகா தஹான்"),
            ("2018-03-02", "சாப்சர் குட்; ஹோலா மொஹல்லா; ஹோலி"),
            ("2018-03-08", "சர்வதேச மகளிர் தினம்"),
            ("2018-03-18", "உகாதி; குடி பாத்வா; செட்டி சந்த்; சைத்ரா சுக்லாடி; முதல் நவராத்திரி"),
            ("2018-03-20", "பகவான் மீனேஷ் ஜெயந்தி; வீராங்கனை அவந்திபாயின் ஷஹீதி தினம்"),
            ("2018-03-21", "நவ்ரோஸ்"),
            ("2018-03-23", "ஷஹீத்-எ-ஆசம் பகத் சிங், சுக்தேவ் மற்றும் ராஜ்குருவின் ஷஹீதி தினம்"),
            ("2018-03-25", "ராம நவமி"),
            ("2018-03-29", "புனித வியாழன்; மகாவீர் ஜெயந்தி"),
            ("2018-03-30", "புனித வெள்ளி; ஹாட்கேஷ்வர் ஜெயந்தி"),
            ("2018-03-31", "அனுமன் ஜெயந்தி; புனித சனி"),
            ("2018-04-01", "ஈஸ்டர் ஞாயிறு; உத்கல் தினம்; ஹஸ்ரத் அலியின் பிறந்தநாள்"),
            ("2018-04-02", "ஈஸ்டர் திங்கட்கிழமை"),
            ("2018-04-05", "பாபு ஜக்ஜீவன் ராம் ஜெயந்தி; மகரிஷி கஷ்யப் மற்றும் மகாராஜ் நிஷாத் ராஜ் கிரக ஜெயந்தி"),
            ("2018-04-08", "குரு நாபா தாஸ் ஜெயந்தி"),
            ("2018-04-11", "மகாத்மா ஜோதிபா புலே ஜெயந்தி"),
            ("2018-04-12", "ஸ்ரீ வல்லபாச்சாரியார் ஜெயந்தி"),
            (
                "2018-04-14",
                "டாக்டர் பி. ஆர். அம்பேத்கர் ஜெயந்தி; தமிழ்ப் புத்தாண்டு; போஹாக் பிஹூ; மகா விஷுவ "
                "சங்கராந்தி; மேஷாடி (தமிழ் புத்தாண்டு தினம்); விசு; வைசாகி; ஷப்-இ-மிராஜ் "
                "(மதிப்பிடப்பட்டது)",
            ),
            ("2018-04-15", "இமாச்சல் நாள்; பொஹேலா பொய்ஷாக்; போஹாக் பிஹூ; விஷு (நாள் 2); வைசாகதி"),
            ("2018-04-16", "போஹாக் பிஹூ"),
            ("2018-04-17", "சந்திரசேகர் ஜெயந்தி"),
            ("2018-04-18", "அக்ஷய திருதியை; குருதேவ் காலிசரண் பிரம்மா ஜெயந்தி; பகவான் ஸ்ரீ பரசுராமர் ஜெயந்தி"),
            ("2018-04-20", "ஆதி சங்கராச்சாரியார் ஜெயந்தி"),
            ("2018-04-21", "காரியா பூஜை; சதி சதானி தினம்"),
            ("2018-04-23", "கொங்ஜோம் தினம்"),
            ("2018-04-30", "புத்தர் பௌர்ணமி"),
            ("2018-05-01", "தொழிலாளர் தினம்; மகாராஷ்டிரா நாள்; மே தினம்"),
            ("2018-05-03", "வீர கேசரி சந்தின் ஷஹீதி தினம்"),
            ("2018-05-09", "குரு ரவீந்திரநாத் ஜெயந்தி; ரவீந்திரநாத் தாகூர் ஜெயந்தி"),
            ("2018-05-16", "சிக்கிம் மாநில நாள்"),
            ("2018-05-29", "மறைந்த டென்சிங் நோர்கே ஷெர்பா ஜெயந்தி"),
            ("2018-06-08", "இயேசுவின் திருஇருதய திருவிழா"),
            ("2018-06-15", "ஜமாத்-உல்-விடா; யங் மிசோ சங்கத்தின் நாள்"),
            ("2018-06-16", "ஈத் உல்-பித்ர்; மகாராணா பிரதாப் ஜெயந்தி"),
            ("2018-06-17", "குரு அர்ஜன் தேவ் ஷஹீதி தினம்"),
            ("2018-06-20", "விஷ்ணு பிரசாத் ராபாவின் நினைவு நாள்"),
            ("2018-06-21", "மகேஷ் நவமி"),
            ("2018-06-24", "நிர்ஜலா ஏகாதசி; வீராங்கனை துர்காவதியின் ஷஹீதி தினம்"),
            ("2018-06-27", "மகாராஜா ரஞ்சித் சிங்கின் நினைவு நாள்"),
            ("2018-06-28", "சாந்த் கபீர் ஜெயந்தி"),
            ("2018-06-30", "ரெம்னா நி; ஹுள் தினம்"),
            ("2018-07-06", "தலாய் லாமா ஜெயந்தி; மிசோ ஹ்மெய்சே இன்சுயிகாம் பால் நாள்"),
            ("2018-07-13", "பானு ஜெயந்தி"),
            ("2018-07-14", "ரத யாத்திரை"),
            ("2018-07-16", "ஹரேலா"),
            ("2018-07-17", "யு திரோட் சிங்கின் நினைவு நாள்"),
            ("2018-07-21", "கார்ச்சி பூஜை"),
            ("2018-07-27", "ஓட்டுநர் தினம்; குரு பௌர்ணமி"),
            ("2018-07-31", "ஷஹீத் உதம் சிங்கின் ஷஹீதி தினம்"),
            ("2018-08-04", "கேர் பூஜை"),
            ("2018-08-06", "போனாலு"),
            ("2018-08-09", "பழங்குடியின மக்களின் சர்வதேச நாள்"),
            ("2018-08-11", "கர்க்கடக வாவு; ஹரேலி"),
            ("2018-08-13", "துர்காதாஸ் ரத்தோர் ஜெயந்தி; தேசபக்தர் தினம்"),
            ("2018-08-15", "சுதந்திர தினம்; நாக பஞ்சமி"),
            ("2018-08-16", "புதுச்சேரி சட்டபூர்வ பரிமாற்ற நாள்"),
            ("2018-08-17", "துளசிதாஸ் ஜெயந்தி; பார்சி புத்தாண்டு; பார்சி புத்தாண்டு (ஷாஹென்ஷாஹி)"),
            ("2018-08-19", "மகாராஜா பீர் பிக்ரம் கிஷோர் மாணிக்ய பகதூர் ஜெயந்தி"),
            ("2018-08-20", "நேபாளி மொழி அங்கீகார நாள்"),
            ("2018-08-22", "ஈதுல் ஸுஹா (பக்ரீத்)"),
            ("2018-08-24", "ஓணம் (முதல் நாள்); வரலட்சுமி விரதம்"),
            ("2018-08-25", "ஓணம்; ஓணம் (இரண்டாம் நாள்)"),
            ("2018-08-26", "ஓணம் (மூன்றாம் நாள்); ரக்ஷா பந்தன்"),
            ("2018-08-27", "ஓணம் (நான்காம் நாள்); ஸ்ரீ நாராயண குரு ஜெயந்தி"),
            ("2018-08-28", "அய்யன்காளி ஜெயந்தி"),
            ("2018-08-30", "ஈத்-இ-கதீர் (மதிப்பிடப்பட்டது)"),
            ("2018-09-01", "ஹர்சத்"),
            ("2018-09-03", "ஜனமாஷ்டமி (வைஷ்ணவ)"),
            ("2018-09-11", "கேஜர்லி ஷஹீதி தினம்"),
            ("2018-09-12", "சாராகர்ஹி தினம்; ஹர்தாலிகா தீஜ்"),
            ("2018-09-13", "விநாயகர் சதுர்த்தி; விநாயகர் சதுர்த்தி / விநாயக சதுர்த்தி"),
            ("2018-09-14", "சம்வத்சரி தினம்; விநாயகர் சதுர்த்தி (இரண்டாம் நாள்)"),
            ("2018-09-17", "விஸ்வகர்மா பூஜை"),
            ("2018-09-20", "கர்மா பூஜை; டோல் கியாரஸ்"),
            ("2018-09-21", "முஹர்ரம்; ஸ்ரீ நாராயண குருவின் நினைவு நாள்"),
            ("2018-09-23", "மகாராஜா ஹரி சிங் ஜெயந்தி; ஹரியானா போர்வீரர்களின் ஷஹீதி தினம்"),
            ("2018-09-24", "அனந்த சதுர்த்தசி"),
            ("2018-09-28", "பகத் சிங் ஜெயந்தி"),
            ("2018-10-02", "மகாத்மா காந்தி ஜெயந்தி"),
            ("2018-10-05", "மறைந்த நர் பகதூர் பண்டாரி ஜெயந்தி"),
            ("2018-10-08", "சர்வ பித்ரு மோட்ச அமாவாசை; பதுக்கம்மா; மகாளயா"),
            ("2018-10-10", "சாரத நவராத்திரி; மகாராஜா அகர்சேன் ஜெயந்தி; மேரா சாவோரென் ஹௌபா"),
            ("2018-10-16", "தசரா (சப்தமி); பாபா பண்டா சிங் பகதூர் ஜெயந்தி; மஹாசப்தமி"),
            ("2018-10-17", "ஆயுத பூஜை; தசரா (மகாநவமி); தசரா (மகாஷ்டமி); துர்காஷ்டமி; மகா நவமி; மகாஷ்டமி"),
            ("2018-10-19", "விஜயதசமி"),
            (
                "2018-10-24",
                "சந்த் குரு தேக்சந்த் மகாராஜ் சமாதி உற்சவம்; மகரிஷி வால்மீகி ஜெயந்தி; மகாராஜ் அஜ்மோத் தேவ் ஜெயந்தி",
            ),
            ("2018-10-26", "இணைப்பு நாள்"),
            ("2018-10-27", "கர்வா சௌத்; காரக சதுர்த்தி (கர்வா சௌத்)"),
            ("2018-10-30", "செஹ்லும் (மதிப்பிடப்பட்டது)"),
            ("2018-10-31", "ஆச்சார்ய நரேந்திர தேவ் ஜெயந்தி; சர்தார் வல்லபாய் படேல் ஜெயந்தி"),
            ("2018-11-01", "கர்நாடக ராஜ்யோத்சவா; குட்; நியூ பஞ்சாப் நாள்; புதுச்சேரி விடுதலை நாள்; ஹரியானா நாள்"),
            ("2018-11-02", "அனைத்து ஆன்மாக்கள் நாள்"),
            ("2018-11-06", "காளி பூஜை; தீபாவளி (தென்னிந்தியா); நரக சதுர்தாசி"),
            ("2018-11-07", "தீபாவளி"),
            ("2018-11-08", "குஜராத்தி புத்தாண்டு; கோவர்தன் பூஜை; தீபாவளி (பலி பிரதிபதா); விஸ்வகர்மா தினம்"),
            ("2018-11-09", "சித்ரகுப்தர் ஜெயந்தி; பாய் தூஜ்; வாங்கலா திருவிழா"),
            ("2018-11-13", "சத் பூஜை; பிரதிஹார சஷ்டி அல்லது சூரிய சஷ்டி (சட் பூஜை)"),
            ("2018-11-15", "பழங்குடியினர் பெருமை நாள்; பிர்சா முண்டா ஜெயந்தி"),
            ("2018-11-16", "கர்தார் சிங் சராபாவின் ஷஹீதி தினம்; வீராங்கனை ஊதா தேவியின் ஷஹீதி தினம்"),
            ("2018-11-21", "மீலாது உல் நபி"),
            ("2018-11-22", "தேவ தீபாவளி"),
            ("2018-11-23", "குரு நானக் ஜெயந்தி; செங் குட் ஸ்னெம்; புட்டபர்த்தி சத்ய சாய் பாபா ஜெயந்தி"),
            ("2018-11-24", "குரு தேக் பகதூர் தியாகி தினம்; லச்சித் தினம்"),
            ("2018-12-01", "பூர்வீக நம்பிக்கை நாள்; ஷஹீத் வீர் நாராயண் சிங்கின் ஷஹீதி தினம்"),
            ("2018-12-02", "அஸ்ஸாம் நாள்"),
            (
                "2018-12-03",
                "சர்வதேச மாற்றுத்திறனாளிகள் தினம்; புனித பிரான்சிஸ் சவேரியார் திருநாள்; ராஜேந்திர பிரசாத் ஜெயந்தி",
            ),
            ("2018-12-08", "அன்னை மரியாவின் அமல உற்பவ திருவிழா"),
            ("2018-12-10", "தியாகிகள் தினம்"),
            ("2018-12-12", "நுபி-லால்; பா டோகன் நெங்மின்ஜா சங்கமாவின் நினைவு நாள்"),
            ("2018-12-18", "குரு காசிதாஸ் ஜெயந்தி; யு சோசோ தாமாவின் நினைவு நாள்"),
            ("2018-12-19", "கோவா விடுதலை நாள்"),
            ("2018-12-22", "தத்தாத்ரேயர் ஜெயந்தி"),
            ("2018-12-23", "சௌதரி சரண் சிங் ஜெயந்தி"),
            ("2018-12-24", "கிறிஸ்துமஸ் ஈவ்; கிறிஸ்துமஸ் திருவிழா"),
            ("2018-12-25", "கிறிஸ்துமஸ்"),
            (
                "2018-12-26",
                "கிறிஸ்துமஸுக்குப் பிந்தைய நாள்; கிறிஸ்துமஸ் திருவிழா; ஜோர் மேளா ஃபதேகர்க் "
                "சாஹிப்; பாக்சிங் டே; லிங்ரி நிகி சீ டோனி போலோ யுல்லோ; ஷஹீத் உதம் சிங் ஜெயந்தி",
            ),
            (
                "2018-12-27",
                "கிறிஸ்துமஸுக்குப் பிந்தைய நாள் (மூன்றாம் நாள்); கிறிஸ்துமஸ் திருவிழா; ஜோர் மேளா ஃபதேகர்க் சாஹிப்",
            ),
            ("2018-12-28", "கிறிஸ்துமஸுக்குப் பிந்தைய நாள் (நான்காம் நாள்); ஜோர் மேளா ஃபதேகர்க் சாஹிப்"),
            (
                "2018-12-30",
                "தாமு லோச்சார்; நேதாஜி சுபாஷ் சந்திர போஸ் சுதந்திர இந்தியாவின் முதல் கொடியேற்றம்; "
                "யு கியாங் நொங்பாவின் நினைவு நாள்",
            ),
            ("2018-12-31", "புத்தாண்டு முன்தினம்"),
        )

    def test_l10n_te(self):
        self.assertLocalizedHolidays(
            "te",
            ("2018-01-01", "కొత్త సంవత్సరం రోజు"),
            ("2018-01-02", "ఛేర్ఛేరా; నూతన సంవత్సరం అనంతర దినం; మన్నం జయంతి; మా శాకంభరి జయంతి"),
            ("2018-01-03", "సావిత్రిబాయి ఫూలే జయంతి"),
            ("2018-01-06", "మహర్షి గురు గోకుల్దాస్ జయంతి"),
            ("2018-01-09", "మహారాజా గంభీర్ సింగ్ వర్ధంతి"),
            ("2018-01-11", "మిషనరీ దినోత్సవం"),
            ("2018-01-12", "స్వామి వివేకానంద జయంతి"),
            ("2018-01-13", "భోగి; లోహ్రీ"),
            ("2018-01-14", "ఉత్తరాయణం; పొంగల్; భోగాలీ బిహు; మకర సంక్రాంతి"),
            ("2018-01-15", "కనుమ; తిరువళ్ళువర్ దినోత్సవం; వాసి ఉత్తరాయణం"),
            ("2018-01-16", "రైతుల పండుగ; సెయింట్ జోసెఫ్ వాజ్ దినోత్సవం"),
            ("2018-01-17", "శిల్పి దివస్"),
            ("2018-01-18", "సోనం లోఛార్"),
            ("2018-01-20", "గేంద్ సింగ్ షహీది దినం"),
            ("2018-01-21", "హేము కలానీ షహీది దినం"),
            ("2018-01-22", "వసంత పంచమి / శ్రీ పంచమి; సత్గురు రామ్ సింగ్ జయంతి; సర్ చోటూ రామ్ జయంతి"),
            ("2018-01-23", "నేతాజీ సుభాష్ చంద్ర బోస్ జయంతి"),
            ("2018-01-24", "కర్పూరి ఠాకూర్ జయంతి"),
            ("2018-01-25", "రాష్ట్ర అవతరణ దినోత్సవం"),
            ("2018-01-26", "గణతంత్ర దినోత్సవం"),
            ("2018-01-31", "గురు రవిదాస్ పుట్టినరోజు; మే-డామ్-మే-ఫీ"),
            ("2018-02-10", "స్వామి దయానంద్ సరస్వతి జయంతి"),
            ("2018-02-13", "మహాశివరాత్రి"),
            ("2018-02-15", "లుయి నగాయి ని"),
            ("2018-02-19", "ఛత్రపతి శివాజీ మహారాజ్ జయంతి; శివాజీ జయంతి"),
            ("2018-02-20", "జోమీ నామ్ని; రాష్ట్ర అవతరణ దినోత్సవం"),
            ("2018-02-23", "గాడ్గే మహారాజ్ జయంతి"),
            ("2018-02-25", "క్రీడాకారుల దినోత్సవం"),
            ("2018-02-26", "అఖిల్ సిక్కిం ఖాస్ ఛెత్రి బహున్ కళ్యాణ్ సంఘ్ వ్యవస్థాపక దినోత్సవం"),
            ("2018-03-01", "డోలా పౌర్ణమి; దోలయాత్ర; హోలికా దహన్"),
            ("2018-03-02", "చాప్చర్ కుట్; హోలా మొహల్లా; హోలీ"),
            ("2018-03-08", "అంతర్జాతీయ మహిళా దినోత్సవం"),
            ("2018-03-18", "ఉగాది; గుడి పడ్వా; చెట్టి చంద్; చైత్ర శుక్లాది; మొదటి నవరాత్రి"),
            ("2018-03-20", "భగవాన్ మీనేశ్ జయంతి; వీరాంగన అవంతిబాయి షహీది దినం"),
            ("2018-03-21", "నౌరోజ్"),
            ("2018-03-23", "షహీద్-ఎ-ఆజమ్ భగత్ సింగ్, సుఖ్దేవ్ మరియు రాజ్గురు షహీది దినం"),
            ("2018-03-25", "శ్రీరామనవమి"),
            ("2018-03-29", "మహావీర్ జయంతి; మాండీ గురువారం"),
            ("2018-03-30", "గుడ్ ఫ్రైడే; హాటకేశ్వర జయంతి"),
            ("2018-03-31", "పవిత్ర శనివారం; హనుమాన్ జయంతి"),
            ("2018-04-01", "ఈస్టర్ ఆదివారం; ఉత్కల్ దినోత్సవం; హజ్రత్ అలీ జన్మదినం"),
            ("2018-04-02", "ఈస్టర్ సోమవారం"),
            ("2018-04-05", "బాబు జగ్జీవన్ రామ్ జయంతి; మహర్షి కశ్యప్ మరియు మహారాజ్ నిషాద్ రాజ్ గ్రహ జయంతి"),
            ("2018-04-08", "గురు నాభా దాస్ జయంతి"),
            ("2018-04-11", "మహాత్మా జ్యోతిబా ఫూలే జయంతి"),
            ("2018-04-12", "శ్రీ వల్లభాచార్య జయంతి"),
            (
                "2018-04-14",
                "డా. బి.ఆర్. అంబేద్కర్ జయంతి; పుతండు; బోహాగ్ బిహూ; మహా విషువ సంక్రాంతి; మేషాద"
                "ి (తమిళ్ నూతన సంవత్సరం); విషు; వైశాఖి; షబ్-ఎ-మిరాజ్ (అంచనా)",
            ),
            ("2018-04-15", "పొహెలా బొయిషాఖ్; బోహాగ్ బిహూ; విషు (2వ రోజు); వైశాఖాది; హిమాచల్ దినోత్సవం"),
            ("2018-04-16", "బోహాగ్ బిహూ"),
            ("2018-04-17", "చంద్రశేఖర్ జయంతి"),
            ("2018-04-18", "అక్షయ తృతీయ; గురుదేవ్ కాలీచరణ్ బ్రహ్మ జయంతి; భగవాన్ శ్రీ పరశురామ జయంతి"),
            ("2018-04-20", "ఆది శంకరాచార్య జయంతి"),
            ("2018-04-21", "గారియా పూజ; సతీ సాధని దినోత్సవం"),
            ("2018-04-23", "ఖోంగ్జోమ్ దినోత్సవం"),
            ("2018-04-30", "బుద్ధ పూర్ణిమ"),
            ("2018-05-01", "కార్మికుల దినోత్సవం; మహారాష్ట్ర దినోత్సవం; మే దినోత్సవం"),
            ("2018-05-03", "వీర్ కేసరి చంద్ షహీది దినం"),
            ("2018-05-09", "గురు రవీంద్రనాథ్ జయంతి; రవీంద్రనాథ్ ఠాగూర్ జయంతి"),
            ("2018-05-16", "సిక్కిం రాష్ట్ర దినోత్సవం"),
            ("2018-05-29", "దివంగత టెన్జింగ్ నోర్గే షెర్పా జయంతి"),
            ("2018-06-08", "యేసు పవిత్ర హృదయ పండుగ"),
            ("2018-06-15", "జమాత్-ఉల్-విదా; యంగ్ మిజో అసోసియేషన్ దినోత్సవం"),
            ("2018-06-16", "ఈద్-ఉల్-ఫితర్; మహారాణా ప్రతాప్ జయంతి"),
            ("2018-06-17", "గురు అర్జున్ దేవ్ షహీది దినం"),
            ("2018-06-20", "బిష్ణు ప్రసాద్ రాభా వర్ధంతి"),
            ("2018-06-21", "మహేష్ నవమి"),
            ("2018-06-24", "నిర్జల ఏకాదశి; వీరాంగన దుర్గావతి షహీది దినం"),
            ("2018-06-27", "మహారాజా రంజిత్ సింగ్ వర్ధంతి"),
            ("2018-06-28", "సంత్ కబీర్ జయంతి"),
            ("2018-06-30", "రెమ్నా ని; హుల్ దివాస్"),
            ("2018-07-06", "దలైలామా జయంతి; మిజో హ్మేయిచె ఇన్సుయిహ్ఖామ్ పాల్ దినోత్సవం"),
            ("2018-07-13", "భాను జయంతి"),
            ("2018-07-14", "రథ యాత్ర"),
            ("2018-07-16", "హరేలా"),
            ("2018-07-17", "యు తిరోట్ సింగ్ వర్ధంతి"),
            ("2018-07-21", "ఖార్చి పూజ"),
            ("2018-07-27", "గురు పౌర్ణమి; డ్రైవర్ల దినోత్సవం"),
            ("2018-07-31", "షహీద్ ఉదమ్ సింగ్ షహీది దినం"),
            ("2018-08-04", "కేర్ పూజ"),
            ("2018-08-06", "బోనాలు"),
            ("2018-08-09", "ఆదివాసీ ప్రజల అంతర్జాతీయ దినోత్సవం"),
            ("2018-08-11", "కర్కటక వావు; హరేలీ"),
            ("2018-08-13", "దుర్గాదాస్ రాఠోడ్ జయంతి; దేశభక్తుల దినోత్సవం"),
            ("2018-08-15", "నాగ పంచమి; స్వాతంత్ర్య దినోత్సవం"),
            ("2018-08-16", "పుదుచ్చేరి చట్టబద్ధ బదిలీ దినోత్సవం"),
            ("2018-08-17", "తులసీదాస్ జయంతి; పార్సీ నూతన సంవత్సరం; పార్సీ నూతన సంవత్సరం (షహన్షాహీ)"),
            ("2018-08-19", "మహారాజా బీర్ బిక్రమ్ కిషోర్ మాణిక్య బహదూర్ జయంతి"),
            ("2018-08-20", "నేపాలీ భాషా గుర్తింపు దినోత్సవం"),
            ("2018-08-22", "ఈద్-ఉల్-జుహా (బక్రీద్)"),
            ("2018-08-24", "ఓణం (మొదటి రోజు); వరలక్ష్మీ వ్రతం"),
            ("2018-08-25", "ఓణం; ఓణం (రెండవ రోజు)"),
            ("2018-08-26", "ఓణం (మూడవ రోజు); రాఖీ పౌర్ణమి"),
            ("2018-08-27", "ఓణం (నాలుగవ రోజు); శ్రీ నారాయణ గురు జయంతి"),
            ("2018-08-28", "అయ్యంకాళి జయంతి"),
            ("2018-08-30", "ఈద్-ఎ-గదీర్ (అంచనా)"),
            ("2018-09-01", "హర్ఛఠ్"),
            ("2018-09-03", "జన్మాష్టమి (వైష్ణవ)"),
            ("2018-09-11", "ఖేజర్లీ షహీది దినం"),
            ("2018-09-12", "సారాగఢి దినం; హరతాలిక తీజ్"),
            ("2018-09-13", "గణేశ చవితి; గణేశ చవితి / వినాయక చవితి"),
            ("2018-09-14", "వినాయక చవితి (రెండవ రోజు); సంవత్సరి దినం"),
            ("2018-09-17", "విశ్వకర్మ పూజ"),
            ("2018-09-20", "కర్మ పూజ; డోల్ గ్యారస్"),
            ("2018-09-21", "మొహర్రం; శ్రీ నారాయణ గురు వర్ధంతి"),
            ("2018-09-23", "మహారాజా హరి సింగ్ జయంతి; హర్యానా యుద్ధ వీరుల షహీది దినం"),
            ("2018-09-24", "అనంత చతుర్దశి"),
            ("2018-09-28", "భగత్ సింగ్ జయంతి"),
            ("2018-10-02", "మహాత్మా గాంధీ జయంతి"),
            ("2018-10-05", "దివంగత నర్ బహదూర్ భండారీ జయంతి"),
            ("2018-10-08", "బతుకమ్మ; మహాలయ; సర్వ పితృ మోక్ష అమావాస్య"),
            ("2018-10-10", "మహారాజా అగ్రసేన్ జయంతి; మేరా చావోరెన్ హౌబా; శరద్ నవరాత్రి"),
            ("2018-10-16", "దసరా (సప్తమి); బాబా బందా సింగ్ బహదూర్ జయంతి; మహాసప్తమి"),
            ("2018-10-17", "ఆయుధ పూజ; దసరా (మహానవమి); దసరా (మహాష్టమి); దుర్గాష్టమి; మహానవమి; మహాష్టమి"),
            ("2018-10-19", "విజయదశమి"),
            ("2018-10-24", "మహర్షి వాల్మీకి జయంతి; మహారాజ్ అజ్మోఢ్ దేవ్ జయంతి; సంత్ గురు టేక్చంద్ మహారాజ్ సమాధి ఉత్సవం"),
            ("2018-10-26", "విలీన దినం"),
            ("2018-10-27", "కరక చతుర్థి (కర్వా చౌత్); కర్వా చౌత్"),
            ("2018-10-30", "చెహ్లుం (అంచనా)"),
            ("2018-10-31", "ఆచార్య నరేంద్ర దేవ్ జయంతి; సర్దార్ వల్లభ్భాయ్ పటేల్ జయంతి"),
            (
                "2018-11-01",
                "కర్ణాటక రాజ్యోత్సవం; కుట్; కొత్త పంజాబ్ దినోత్సవం; పుదుచ్చేరి విమోచన దినోత్సవం; హర్యానా దినోత్సవం",
            ),
            ("2018-11-02", "సర్వాత్ముల దినోత్సవం"),
            ("2018-11-06", "కాళీ పూజ; దీపావళి (దక్షిణ భారతదేశం); నరక చతుర్దశి"),
            ("2018-11-07", "దీపావళి"),
            ("2018-11-08", "గుజరాతీ నూతన సంవత్సరం; గోవర్ధన పూజ; దీపావళి (బలి పాడ్యమి); విశ్వకర్మ దినం"),
            ("2018-11-09", "చిత్రగుప్త జయంతి; భాయ్ దూజ్; వాంగాలా పండుగ"),
            ("2018-11-13", "ఛఠ్ పూజ; ప్రతిహార షష్ఠి లేదా సూర్య షష్ఠి (ఛఠ్ పూజ)"),
            ("2018-11-15", "ఆదివాసీ గౌరవ దినోత్సవం; బిర్సా ముండా జయంతి"),
            ("2018-11-16", "కర్తార్ సింగ్ సరాభా షహీది దినం; వీరాంగన ఊదా దేవి షహీది దినం"),
            ("2018-11-21", "మిలాద్-ఉన్-నబీ"),
            ("2018-11-22", "దేవ దీపావళి"),
            ("2018-11-23", "గురునానక్ జయంతి; పుట్టపర్తి సత్యసాయి బాబా జయంతి; సెంగ్ కుట్ స్నెమ్"),
            ("2018-11-24", "గురు తేగ్ బహదూర్ అమరవీర దినోత్సవం; లచిత్ దినోత్సవం"),
            ("2018-12-01", "షహీద్ వీర్ నారాయణ్ సింగ్ షహీది దినం; స్వదేశీ విశ్వాస దినోత్సవం"),
            ("2018-12-02", "అస్సాం దినోత్సవం"),
            ("2018-12-03", "రాజేంద్ర ప్రసాద్ జయంతి; విశ్వ దివ్యాంగ్ దివస్; సెయింట్ ఫ్రాన్సిస్ జేవియర్ పండుగ"),
            ("2018-12-08", "మరియమ్మ నిర్మల గర్భధారణ పండుగ"),
            ("2018-12-10", "అమరవీరుల దినోత్సవం"),
            ("2018-12-12", "నుపి-లాల్; పా టోగన్ నెంగ్మింజా సంగ్మా వర్ధంతి"),
            ("2018-12-18", "గురు ఘాసీదాస్ జయంతి; యు సోసో థామా వర్ధంతి"),
            ("2018-12-19", "గోవా విమోచన దినోత్సవం"),
            ("2018-12-22", "దత్తాత్రేయ జయంతి"),
            ("2018-12-23", "చౌధరి చరణ్ సింగ్ జయంతి"),
            ("2018-12-24", "క్రిస్మస్ ఈవ్; క్రిస్మస్ పండుగ"),
            ("2018-12-25", "క్రిస్మస్"),
            (
                "2018-12-26",
                "క్రిస్మస్ అనంతర దినం; క్రిస్మస్ పండుగ; జోర్ మేళా ఫతేహ్గఢ్ సాహిబ్; బాక్సింగ్ డే; "
                "లింగ్రి నికి సీ డోని పోలో యుల్లో; షహీద్ ఉదమ్ సింగ్ జయంతి",
            ),
            ("2018-12-27", "క్రిస్మస్ తర్వాతి రోజు (మూడవ రోజు); క్రిస్మస్ పండుగ; జోర్ మేళా ఫతేహ్గఢ్ సాహిబ్"),
            ("2018-12-28", "క్రిస్మస్ అనంతర దినం (4వ రోజు); జోర్ మేళా ఫతేహ్గఢ్ సాహిబ్"),
            (
                "2018-12-30",
                "తాము లోఛార్; నేతాజీ సుభాష్ చంద్రబోస్ స్వతంత్ర భారతదేశంలో తొలి జెండా ఆవిష్కరణ; యు కియాంగ్ నోంగ్బాహ్ వర్ధంతి",
            ),
            ("2018-12-31", "నూతన సంవత్సర పూర్వసంధ్య"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2018-01-01", "نئے سال کا دن"),
            ("2018-01-02", "ماں شاکمبھری کی جینتی; منم کی جینتی; نئے سال کے بعد کا دن; چھیرچھیرا"),
            ("2018-01-03", "ساوتری بائی پھولے کی جینتی"),
            ("2018-01-06", "مہارشی گرو گوکل داس کی جینتی"),
            ("2018-01-09", "مہاراجہ گمبھیر سنگھ کی برسی"),
            ("2018-01-11", "یوم مشنری"),
            ("2018-01-12", "سوامی وویکانند کی جینتی"),
            ("2018-01-13", "بھوگی; لوہڑی"),
            ("2018-01-14", "اتراین; ماگھ بیہو; مکر سنکرانتی; پونگل"),
            ("2018-01-15", "باسی اتراین; کنوما; یوم تھروولوور"),
            ("2018-01-16", "اوزہاور تھرونال; سینٹ جوزف واز کا دن"),
            ("2018-01-17", "یوم شلپی"),
            ("2018-01-18", "سونم لوچھار"),
            ("2018-01-20", "گیند سنگھ کا یوم شہادت"),
            ("2018-01-21", "ہیمو کالانی کا یوم شہادت"),
            (
                "2018-01-22",
                "بسنت پنچمی / شری پنچمی; ستگرو رام سنگھ کی جینتی; سر چھوٹو رام کی جینتی",
            ),
            ("2018-01-23", "نیتا جی سبھاش چندر بوس کی جینتی"),
            ("2018-01-24", "کرپوری ٹھاکر کی جینتی"),
            ("2018-01-25", "یوم تاسیس ریاست"),
            ("2018-01-26", "یوم جمہوریہ"),
            ("2018-01-31", "می ڈم می پھی; گرو روی داس کی جینتی"),
            ("2018-02-10", "سوامی دیانند سرسوتی کی جینتی"),
            ("2018-02-13", "مہا شیوراتری"),
            ("2018-02-15", "لوئی نگائی نی"),
            ("2018-02-19", "شیواجی کی جینتی; چھترپتی شیواجی مہاراج کی جینتی"),
            ("2018-02-20", "زومی نمنی; یوم تاسیس ریاست"),
            ("2018-02-23", "گاڈگے مہاراج کی جینتی"),
            ("2018-02-25", "کھلاڑیوں کا دن"),
            ("2018-02-26", "اکھل سکم کھس چھیتری بہون کلیان سنگھ کا یوم تاسیس"),
            ("2018-03-01", "دول یاترا; دولا پورنیما; ہولیکا دہن"),
            ("2018-03-02", "چاپچر کٹ; ہولا محلہ; ہولی"),
            ("2018-03-08", "خواتین کا عالمی دن"),
            ("2018-03-18", "اوگادی; پہلا نوراتری; چیترا شکلادی; چیٹی چاند; گڈی پڑوا"),
            ("2018-03-20", "بھگوان مینیش کی جینتی; ویرانگنا اونتی بائی کا یوم شہادت"),
            ("2018-03-21", "نوروز"),
            ("2018-03-23", "شہید اعظم بھگت سنگھ، سکھ دیو اور راج گرو کا یوم شہادت"),
            ("2018-03-25", "رام نومی"),
            ("2018-03-29", "مقدس جمعرات; مہاویر جینتی"),
            ("2018-03-30", "گڈ فرائیڈے; ہاٹکیشور کی جینتی"),
            ("2018-03-31", "مقدس ہفتہ; ہنومان کی جینتی"),
            ("2018-04-01", "ایسٹر اتوار; حضرت علی کا یوم پیدائش; یوم اتکل"),
            ("2018-04-02", "ایسٹر پیر"),
            (
                "2018-04-05",
                "بابو جگجیون رام کی جینتی; مہارشی کشیپ اور مہاراج نشاد راج گُہ کی جینتی",
            ),
            ("2018-04-08", "گرو نابھا داس کی جینتی"),
            ("2018-04-11", "مہاتما جیوتیبا پھولے کی جینتی"),
            ("2018-04-12", "شری ولبھاچاریہ کی جینتی"),
            (
                "2018-04-14",
                "بوہاگ بیہو; بیساکھی; شب معراج (اندازاً); مہا وشوا سنکرانتی; "
                "میشادی (تمل نیا سال); وشو; ویساکھی; پتھنڈو; ڈاکٹر بی آر امبیڈکر کی جینتی",
            ),
            ("2018-04-15", "بوہاگ بیہو; وشو (دوسرا دن); ویساکھادی; پوہیلا بوئیشاکھ; یوم ہماچل"),
            ("2018-04-16", "بوہاگ بیہو"),
            ("2018-04-17", "چندرشیکھر کی جینتی"),
            (
                "2018-04-18",
                "اکشے تریتیہ; بھگوان شری پرشورام کی جینتی; گرودیو کالی چرن برہما کی جینتی",
            ),
            ("2018-04-20", "آدی شنکراچاریہ کی جینتی"),
            ("2018-04-21", "گاریا پوجا; یوم ستی سادھنی"),
            ("2018-04-23", "یوم کھونگجوم"),
            ("2018-04-30", "بدھ پورنیما"),
            ("2018-05-01", "یوم مئی; یوم مزدور; یوم مہاراشٹر"),
            ("2018-05-03", "ویر کیسری چند کا یوم شہادت"),
            ("2018-05-09", "رابندر ناتھ ٹیگور کی جینتی; گرو رابندر ناتھ کی جینتی"),
            ("2018-05-16", "یوم ریاست سکم"),
            ("2018-05-29", "مرحوم تینزنگ نورگے شیرپا کی جینتی"),
            ("2018-06-08", "یسوع کے مقدس دل کی عید"),
            ("2018-06-15", "جمعۃ الوداع; ینگ میزو ایسوسی ایشن کا دن"),
            ("2018-06-16", "عید الفطر; مہارانا پرتاپ کی جینتی"),
            ("2018-06-17", "گرو ارجن دیو کا یوم شہادت"),
            ("2018-06-20", "بشنو پرساد رابھا کی برسی"),
            ("2018-06-21", "مہیش نومی"),
            ("2018-06-24", "نرجلا ایکادشی; ویرانگنا درگاوتی کا یوم شہادت"),
            ("2018-06-27", "مہاراجہ رنجیت سنگھ کی برسی"),
            ("2018-06-28", "سنت کبیر کی جینتی"),
            ("2018-06-30", "ریمنا نی; یوم ہول"),
            ("2018-07-06", "دلائی لامہ کی جینتی; میزو ہمیچھے انسوئی کھام پاول کا دن"),
            ("2018-07-13", "بھانو کی جینتی"),
            ("2018-07-14", "رتھ یاترا"),
            ("2018-07-16", "ہریلا"),
            ("2018-07-17", "یو تیروت سنگ کی برسی"),
            ("2018-07-21", "کھرچی پوجا"),
            ("2018-07-27", "گرو پورنیما; یوم سارتھی"),
            ("2018-07-31", "شہید اودھم سنگھ کا یوم شہادت"),
            ("2018-08-04", "کیر پوجا"),
            ("2018-08-06", "بونالو"),
            ("2018-08-09", "آدیواسی لوگوں کا عالمی دن"),
            ("2018-08-11", "کرکڈک واوو; ہریلی"),
            ("2018-08-13", "درگاداس راٹھور کی جینتی; محب وطن کا دن"),
            ("2018-08-15", "ناگ پنچمی; یوم آزادی"),
            ("2018-08-16", "پڈوچیری کے قانونی انتقال کا دن"),
            ("2018-08-17", "تلسی داس کی جینتی; پارسی نیا سال; پارسی نیا سال (شہنشاہی)"),
            ("2018-08-19", "مہاراجہ بیر بکرم کشور مانکیہ بہادر کی جینتی"),
            ("2018-08-20", "یوم نیپالی بھاشا مانیتا"),
            ("2018-08-22", "عید الاضحیٰ (بقرعید)"),
            ("2018-08-24", "اونم (پہلا دن); ورلکشمی ورتم"),
            ("2018-08-25", "اونم; اونم (دوسرا دن)"),
            ("2018-08-26", "اونم (تیسرا دن); رکشا بندھن"),
            ("2018-08-27", "اونم (چوتھا دن); شری نارائن گرو کی جینتی"),
            ("2018-08-28", "ایانکالی کی جینتی"),
            ("2018-08-30", "عید غدیر (اندازاً)"),
            ("2018-09-01", "ہرچھٹھ"),
            ("2018-09-03", "جنم اشٹمی (ویشنو)"),
            ("2018-09-11", "کھیجڑلی کا یوم شہادت"),
            ("2018-09-12", "ہرتالیکا تیج; یوم سارا گڑھی"),
            ("2018-09-13", "گنیش چتورتھی; گنیش چتورتھی / ونایک چتورتھی"),
            ("2018-09-14", "سمواتسری کا دن; گنیش چتورتھی (دوسرا دن)"),
            ("2018-09-17", "وشوکرما پوجا"),
            ("2018-09-20", "ڈول گیارس; کرما پوجا"),
            ("2018-09-21", "شری نارائن گرو کی برسی; محرم"),
            ("2018-09-23", "مہاراجہ ہری سنگھ کی جینتی; ہریانہ کے جنگی ہیروز کا یوم شہادت"),
            ("2018-09-24", "اننت چتردشی"),
            ("2018-09-28", "بھگت سنگھ کی جینتی"),
            ("2018-10-02", "مہاتما گاندھی کی جینتی"),
            ("2018-10-05", "مرحوم نر بہادر بھنڈاری کی جینتی"),
            ("2018-10-08", "بتھوکما; سرو پتری موکش اماوسیا; مہالیا"),
            ("2018-10-10", "شاردیہ نوراتری; مہاراج اگرسین کی جینتی; میرا چاؤرین ہوبا"),
            ("2018-10-16", "بابا بندہ سنگھ بہادر کی جینتی; دسہرہ (سپتمی); مہا سپتمی"),
            (
                "2018-10-17",
                "آیودھا پوجا; درگاشٹمی; دسہرہ (مہا اشٹمی); دسہرہ (مہا نومی); مہا اشٹمی; مہا نومی",
            ),
            ("2018-10-19", "دسہرہ; وجے دشمی"),
            (
                "2018-10-24",
                "سنت گرو ٹیکچند مہاراج سمادھی اتسو; مہاراج اجموڈھ دیو کی جینتی; "
                "مہارشی والمیکی کی جینتی",
            ),
            ("2018-10-26", "یوم الحاق"),
            ("2018-10-27", "کروا چوتھ; کرک چتورتھی (کروا چوتھ)"),
            ("2018-10-30", "چہلم (اندازاً)"),
            ("2018-10-31", "آچاریہ نریندر دیو کی جینتی; سردار ولبھ بھائی پٹیل کی جینتی"),
            ("2018-11-01", "کرناٹک راجیوتسو; کٹ; یوم آزادی پڈوچیری; یوم نیا پنجاب; یوم ہریانہ"),
            ("2018-11-02", "تمام روحوں کا دن"),
            ("2018-11-06", "دیپاولی (جنوبی ہند); نرک چتردشی; کالی پوجا"),
            ("2018-11-07", "دیوالی (دیپاولی)"),
            ("2018-11-08", "دیوالی (بلی پرتیپدا); وکرم سموت نیا سال; گووردھن پوجا; یوم وشوکرما"),
            ("2018-11-09", "بھائی دوج; وانگالا تہوار; چترگپت کی جینتی"),
            ("2018-11-13", "پرتیہار ششٹھی یا سوریہ ششٹھی (چھٹھ پوجا); چھٹھ پوجا"),
            ("2018-11-15", "برسا منڈا کی جینتی; یوم جن جاتیہ گورو"),
            ("2018-11-16", "ویرانگنا اودا دیوی کا یوم شہادت; کرتار سنگھ سرابھا کا یوم شہادت"),
            ("2018-11-21", "عید میلاد النبی"),
            ("2018-11-22", "دیو دیوالی"),
            (
                "2018-11-23",
                "سینگ کٹ سنیم; پوٹاپرتی کے ستیہ سائیں بابا کی جینتی; گرو نانک کی جینتی",
            ),
            ("2018-11-24", "گرو تیغ بہادر کا یوم شہادت; یوم لاچت"),
            ("2018-12-01", "شہید ویر نارائن سنگھ کا یوم شہادت; مقامی عقیدے کا دن"),
            ("2018-12-02", "یوم آسام"),
            (
                "2018-12-03",
                "راجندر پرساد کی جینتی; سینٹ فرانسس زیویئر کا دن; معذور افراد کا عالمی دن",
            ),
            ("2018-12-08", "مریم کے بے داغ حمل کی عید"),
            ("2018-12-10", "شہداء کا دن"),
            ("2018-12-12", "نوپی لال; پا ٹوگن نینگمنجا سنگما کی برسی"),
            ("2018-12-18", "گرو گھاسی داس کی جینتی; یو سوسو تھاما کی برسی"),
            ("2018-12-19", "گوا یوم آزادی"),
            ("2018-12-22", "دتاتریہ کی جینتی"),
            ("2018-12-23", "چودھری چرن سنگھ کی جینتی"),
            ("2018-12-24", "کرسمس تہوار; کرسمس کی شام"),
            ("2018-12-25", "کرسمس"),
            (
                "2018-12-26",
                "باکسنگ ڈے; جور میلہ فتح گڑھ صاحب; شہید اودھم سنگھ کی جینتی; "
                "لنگری نکی سی دونی پولو یولو; کرسمس تہوار; کرسمس کے بعد کا دن",
            ),
            ("2018-12-27", "جور میلہ فتح گڑھ صاحب; کرسمس تہوار; کرسمس کے بعد کا دن (تیسرا دن)"),
            ("2018-12-28", "جور میلہ فتح گڑھ صاحب; کرسمس کے بعد کا دن (چوتھا دن)"),
            (
                "2018-12-30",
                "تامو لوچھار; نیتا جی سبھاش چندر بوس کے ذریعہ آزاد ہندوستان کی پہلی پرچم کشائی; "
                "یو کیانگ نونگبہ کی برسی",
            ),
            ("2018-12-31", "نئے سال کی شام"),
        )
