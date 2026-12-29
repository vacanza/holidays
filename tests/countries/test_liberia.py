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

from unittest import TestCase

from holidays.countries.liberia import LR, LBR, Liberia
from tests.common import CommonCountryTests


class TestLiberia(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Liberia)

    def test_positional_constructor_arguments(self):
        for cls in (Liberia, LR, LBR):
            with self.subTest(cls=cls):
                calendar = cls(2026)
                self.assertEqual(calendar.years, {2026})
                self.assertEqual(len(calendar), 13)
                self.assertEqual(calendar["2026-07-27"], "Independence Day (observed)")
                calendar = cls(2026, False, False)  # noqa: FBT003 - Test positional compatibility.
                self.assertEqual(calendar.years, {2026})
                self.assertFalse(calendar.expand)
                self.assertFalse(calendar.observed)
                self.assertEqual(len(calendar), 11)
                self.assertNotIn("2026-07-27", calendar)
                self.assertNotIn("2026-11-30", calendar)
                calendar = cls(2026, False, True, None, None, None, "ur_PK", "public")  # noqa: FBT003
                self.assertEqual(calendar.language, "ur_PK")
                self.assertEqual(calendar.categories, {"public"})
                self.assertFalse(calendar.expand)
                self.assertEqual(calendar["2026-07-27"], "یوم آزادی (منایا گیا)")

    def test_2026_observed_holidays(self):
        self.assertHolidayName("Independence Day (observed)", "2026-07-27")
        self.assertHolidayName("Tubman Administration Goodwill Day (observed)", "2026-11-30")
        self.assertHolidayName("Independence Day", "2026-07-26")
        self.assertHolidayName("Tubman Administration Goodwill Day", "2026-11-29")
        non_observed = Liberia(years=2026, observed=False)
        self.assertNotIn("2026-07-27", non_observed)
        self.assertNotIn("2026-11-30", non_observed)
        self.assertIn("2026-07-26", non_observed)
        self.assertIn("2026-11-29", non_observed)

    def test_new_years_day(self):
        self.assertHolidayName("New Year's Day", (f"{year}-01-01" for year in self.full_range))

    def test_inauguration_day(self):
        name = "Inauguration Day"
        years_after_election = {1960, 1964, 1968, 1972, 1976, 1986, 1998, 2006, 2012, 2018, 2024}
        self.assertHolidayName(
            name,
            "2006-01-02",
            "2012-01-02",
            "2018-01-01",
            "2024-01-01",
        )
        self.assertHolidayName(name, years_after_election)
        self.assertNoHolidayName(name, set(self.full_range) - years_after_election)

    def test_armed_forces_day(self):
        self.assertHolidayName("Armed Forces Day", (f"{year}-02-11" for year in self.full_range))

    def test_decoration_day(self):
        name = "Decoration Day"
        self.assertHolidayName(
            name,
            "2020-03-11",
            "2021-03-10",
            "2022-03-09",
            "2023-03-08",
            "2024-03-13",
            "2025-03-12",
        )
        self.assertHolidayName(name, self.full_range)

    def test_jj_roberts_memorial_day(self):
        self.assertHolidayName(
            "J. J. Roberts Memorial Birthday", (f"{year}-03-15" for year in self.full_range)
        )

    def test_fasting_and_prayer_day(self):
        name = "Fasting and Prayer Day"
        self.assertHolidayName(
            name,
            "2020-04-10",
            "2021-04-09",
            "2022-04-08",
            "2023-04-14",
            "2024-04-12",
            "2025-04-11",
        )
        self.assertHolidayName(name, self.full_range)

    def test_national_unification_and_integration_day(self):
        name = "National Unification and Integration Day"
        self.assertHolidayName(name, (f"{year}-05-14" for year in range(1960, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1960))

    def test_independence_day(self):
        self.assertHolidayName("Independence Day", (f"{year}-07-26" for year in self.full_range))

    def test_national_flag_day(self):
        self.assertHolidayName("National Flag Day", (f"{year}-08-24" for year in self.full_range))

    def test_thanksgiving_day(self):
        name = "Thanksgiving Day"
        self.assertHolidayName(
            name,
            "2020-11-05",
            "2021-11-04",
            "2022-11-03",
            "2023-11-02",
            "2024-11-07",
            "2025-11-06",
        )
        self.assertHolidayName(name, self.full_range)

    def test_tubman_administration_goodwill_day(self):
        self.assertHolidayName(
            "Tubman Administration Goodwill Day", (f"{year}-11-29" for year in self.full_range)
        )

    def test_christmas_day(self):
        self.assertHolidayName("Christmas Day", (f"{year}-12-25" for year in self.full_range))

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "New Year's Day"),
            ("2025-02-11", "Armed Forces Day"),
            ("2025-03-12", "Decoration Day"),
            ("2025-03-15", "J. J. Roberts Memorial Birthday"),
            ("2025-04-11", "Fasting and Prayer Day"),
            ("2025-05-14", "National Unification and Integration Day"),
            ("2025-07-26", "Independence Day"),
            ("2025-08-24", "National Flag Day"),
            ("2025-11-06", "Thanksgiving Day"),
            ("2025-11-29", "Tubman Administration Goodwill Day"),
            ("2025-12-25", "Christmas Day"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2026-01-01", "New Year's Day"),
            ("2026-02-11", "Armed Forces Day"),
            ("2026-03-11", "Decoration Day"),
            ("2026-03-15", "J. J. Roberts Memorial Birthday"),
            ("2026-04-10", "Fasting and Prayer Day"),
            ("2026-05-14", "National Unification and Integration Day"),
            ("2026-07-26", "Independence Day"),
            ("2026-07-27", "Independence Day (observed)"),
            ("2026-08-24", "National Flag Day"),
            ("2026-11-05", "Thanksgiving Day"),
            ("2026-11-29", "Tubman Administration Goodwill Day"),
            ("2026-11-30", "Tubman Administration Goodwill Day (observed)"),
            ("2026-12-25", "Christmas Day"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2026-01-01", "New Year's Day"),
            ("2026-02-11", "Armed Forces Day"),
            ("2026-03-11", "Decoration Day"),
            ("2026-03-15", "J. J. Roberts Memorial Birthday"),
            ("2026-04-10", "Fasting and Prayer Day"),
            ("2026-05-14", "National Unification and Integration Day"),
            ("2026-07-26", "Independence Day"),
            ("2026-07-27", "Independence Day (observed)"),
            ("2026-08-24", "National Flag Day"),
            ("2026-11-05", "Thanksgiving Day"),
            ("2026-11-29", "Tubman Administration Goodwill Day"),
            ("2026-11-30", "Tubman Administration Goodwill Day (observed)"),
            ("2026-12-25", "Christmas Day"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2026-01-01", "نئے سال کا دن"),
            ("2026-02-11", "مسلح افواج کا دن"),
            ("2026-03-11", "یوم آرائش"),
            ("2026-03-15", "جے جے رابرٹس کی یادگاری سالگرہ"),
            ("2026-04-10", "روزے اور دعا کا دن"),
            ("2026-05-14", "قومی اتحاد اور یکجہتی کا دن"),
            ("2026-07-26", "یوم آزادی"),
            ("2026-07-27", "یوم آزادی (منایا گیا)"),
            ("2026-08-24", "قومی پرچم کا دن"),
            ("2026-11-05", "یوم تشکر"),
            ("2026-11-29", "ٹب مین انتظامیہ کا یوم خیر سگالی"),
            ("2026-11-30", "ٹب مین انتظامیہ کا یوم خیر سگالی (منایا گیا)"),
            ("2026-12-25", "کرسمس کا دن"),
        )
