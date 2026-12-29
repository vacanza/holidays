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

import copy
import pickle
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta
from threading import Event, RLock
from unittest import TestCase
from unittest.mock import patch

from holidays.calendars.gregorian import (
    JAN,
    FEB,
    MAR,
    APR,
    MAY,
    OCT,
    DEC,
    MON,
    TUE,
    SAT,
    SUN,
    WINTER_SOLSTICE,
)
from holidays.constants import HOLIDAY_NAME_DELIMITER, OPTIONAL, PUBLIC, SCHOOL
from holidays.countries import HK, IM, JP, LV, NO, SA, SJ, UA, US
from holidays.financial import XSAU, XWAR
from holidays.groups.christian import ChristianHolidays
from holidays.groups.custom import StaticHolidays
from holidays.holiday_base import HolidayBase, HolidaySum


class EntityStubStaticHolidays:
    special_public_holidays = {
        1111: (JAN, 1, "Test holiday"),
        2222: (FEB, 2, "Test holiday"),
        3333: ((FEB, 2, "Test holiday")),
        4444: (),
        1991: (
            (JAN, 7, JAN, 12),
            (JAN, 8, JAN, 13, 1991),
        ),
        2024: (
            (FEB, 19, FEB, 24),
            (OCT, 7, OCT, 12),
        ),
    }
    substituted_date_format = "%d/%m/%Y"
    substituted_label = "From %s"


class EntityInheritedStaticHolidays:
    special_public_holidays = {
        2023: (FEB, 1, "Winter Special Holiday"),
        2024: (
            (FEB, 12, FEB, 17),
            (OCT, 1, "Autumn Special Holiday"),
        ),
    }


class EntityFilteredStaticHolidays:
    special_public_holidays = {
        1991: (JAN, 8, None),
        2024: (FEB, 19, None),
        2222: (
            (FEB, 2, None),
            (FEB, 2, "Replaced Holiday"),
        ),
        3333: (FEB, 2, None),
    }


class EntityStub(HolidayBase):
    def _add_observed(self, dt: date, *, before: bool = True, after: bool = True) -> None:
        if not self.observed:
            return None

        if self._is_saturday(dt) and before:
            self._add_holiday(f"{self[dt]} (observed)", dt + timedelta(days=-1))
        elif self._is_sunday(dt) and after:
            self._add_holiday(f"{self[dt]} (observed)", dt + timedelta(days=+1))

    def _populate(self, year: int) -> None:
        super()._populate(year)

        name = "New Year's Day"
        self._add_observed(self._add_holiday_jan_1(name), before=False)
        if self.observed and self._is_friday(DEC, 31):
            self._add_holiday_dec_31(f"{name} (observed)")

        self._add_observed(self._add_holiday_jun_19("Juneteenth National Independence Day"))
        self._add_observed(self._add_holiday_jul_4("Independence Day"))
        self._add_holiday_4th_thu_of_nov("Thanksgiving")
        self._add_observed(self._add_holiday_dec_25("Christmas Day"))


class CountryStub1(EntityStub, StaticHolidays):
    country = "CS1"
    subdivisions = ("Subdiv 1", "Subdiv 2", "3")
    subdivisions_aliases = {
        "S1": "Subdiv 1",
        "S2": "Subdiv 2",
        "S3": "3",
        "S_1": "Subdiv 1",
        "S_2": "Subdiv 2",
        "S_3": "3",
    }
    supported_categories = (PUBLIC, SCHOOL)
    start_year = 1000
    end_year = 3400

    def __init__(self, *args, **kwargs) -> None:
        StaticHolidays.__init__(self, cls=EntityStubStaticHolidays)
        super().__init__(*args, **kwargs)

    def _populate_subdiv_subdiv_1_public_holidays(self):
        self._add_holiday_aug_10("Subdiv 1 Custom Holiday")

    def _populate_subdiv_subdiv_2_public_holidays(self):
        self._add_holiday_aug_10("Subdiv 2 Custom Holiday")


class CountryStub2(EntityStub):
    country = "CS2"
    subdivisions = ("Subdiv-3", "Subdiv-4")

    def _populate(self, year: int) -> None:
        super()._populate(year)
        self._add_holiday_mar_1("Custom March 1st Holiday")


class CountryStub3(HolidayBase):
    country = "CS3"

    def _populate(self, year: int) -> None:
        super()._populate(year)
        self._add_holiday_may_1("Custom May 1st Holiday")
        self._add_holiday_may_2("Custom May 2nd Holiday")


class CountryStub4(HolidayBase):
    country = "CS4"
    supported_categories = ("CUSTOM_1", "CUSTOM_2")


class CountryStub5(HolidayBase, ChristianHolidays):
    country = "CS5"

    def __init__(self, *args, **kwargs) -> None:
        ChristianHolidays.__init__(self)
        super().__init__(*args, **kwargs)


class CountryStub6(EntityStub, StaticHolidays):
    country = "CS6"
    end_year = 3400

    def __init__(self, *args, **kwargs):
        StaticHolidays.__init__(
            self, (EntityStubStaticHolidays, *kwargs.pop("static_holidays_classes", ()))
        )
        super().__init__(*args, **kwargs)

    def _populate_public_holidays(self) -> None:
        self._add_holiday_may_1("Labor Day")
        self._add_holiday_may_2("Labor Day Two")
        self._add_holiday_oct_12("Columbus Day")


class CountryStub7(CountryStub6):
    country = "CS7"

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, static_holidays_classes=(EntityInheritedStaticHolidays,), **kwargs)


class CountryStub8(HolidayBase, StaticHolidays):
    country = "CS8"

    def __init__(self, static_holidays_classes=(), *args, **kwargs):
        StaticHolidays.__init__(self, static_holidays_classes)
        super().__init__(*args, **kwargs)


class MarketStub1(EntityStub):
    market = "MS1"


class MarketStub2(EntityStub):
    market = "MS2"


class TestArgs(TestCase):
    def test_categories(self):
        self.assertEqual(CountryStub1(categories=PUBLIC).categories, {PUBLIC})
        self.assertEqual(CountryStub1(categories=(PUBLIC, SCHOOL)).categories, {PUBLIC, SCHOOL})

        self.assertRaises(ValueError, lambda: CountryStub1(categories=OPTIONAL))
        self.assertRaises(ValueError, lambda: CountryStub1(categories="UNSUPPORTED"))
        self.assertRaises(ValueError, lambda: CountryStub1(categories=("HOME", "UNSUPPORTED")))
        self.assertRaises(ValueError, lambda: CountryStub4())

    def test_country(self):
        self.assertEqual(CountryStub1().country, "CS1")

    def test_expand(self):
        hb = CountryStub1(years=(2013, 2015), expand=False)
        self.assertFalse(hb.expand)
        self.assertSetEqual(hb.years, {2013, 2015})

        self.assertNotIn("2014-01-01", hb)
        self.assertSetEqual(hb.years, {2013, 2015})

    def test_observed(self):
        hb = CountryStub1(observed=False)
        self.assertFalse(hb.observed)
        self.assertIn("2000-01-01", hb)
        self.assertNotIn("1999-12-31", hb)
        self.assertIn("2012-01-01", hb)
        self.assertNotIn("2012-01-02", hb)

        hb.observed = True
        self.assertIn("2000-01-01", hb)
        self.assertIn("1999-12-31", hb)
        self.assertIn("2012-01-01", hb)
        self.assertIn("2012-01-02", hb)

        hb.observed = False
        self.assertIn("2000-01-01", hb)
        self.assertNotIn("1999-12-31", hb)
        self.assertIn("2012-01-01", hb)
        self.assertNotIn("2012-01-02", hb)

    def test_subdivision(self):
        self.assertEqual(CountryStub1(subdiv="Subdiv 1").subdiv, "Subdiv 1")
        self.assertEqual(CountryStub1(subdiv=3).subdiv, "3")
        # Preserve ChildEntity subdivision mapping.
        self.assertEqual(SJ().subdiv, "21")
        # Translation fallback must not enable parent subdivisions.
        self.assertRaises(NotImplementedError, lambda: IM(subdiv="ENG"))
        self.assertRaises(NotImplementedError, lambda: IM(subdiv="UK"))
        self.assertRaises(NotImplementedError, lambda: XWAR(subdiv="MZ"))

    def test_subdivisions_aliases(self):
        subdivisions_aliases = {
            "Subdiv_1": ("S1", "S_1"),
            "Subdiv_2": ("S2", "S_2"),
            "3": ("S3", "S_3"),
        }
        for subdiv, aliases in subdivisions_aliases.items():
            for alias in aliases:
                self.assertEqual(subdiv, CountryStub1(subdiv=alias)._normalized_subdiv)

        self.assertEqual(
            CountryStub1.get_subdivision_aliases(),
            {
                "Subdiv 1": ["S1", "S_1"],
                "Subdiv 2": ["S2", "S_2"],
                "3": ["S3", "S_3"],
            },
        )

    def test_supported_options(self):
        self.assertEqual(HolidayBase.get_supported_options(), {})
        self.assertEqual(CountryStub1.get_supported_options(), {})
        self.assertEqual(NO.get_supported_options(), {"include_sundays": False})
        # Inherited from the parent entity.
        self.assertEqual(SJ.get_supported_options(), {"include_sundays": False})
        # Internal `IslamicHolidays` arguments are not included.
        self.assertEqual(SA.get_supported_options(), {"islamic_show_estimated": False})
        self.assertEqual(XSAU.get_supported_options(), {"islamic_show_estimated": False})
        self.assertEqual(HK.get_supported_options(), {"preferred_discretionary_holidays": None})

    def test_years(self):
        hb = HolidayBase()
        self.assertSetEqual(hb.years, set())

        self.assertNotIn("2014-01-02", hb)
        self.assertSetEqual(hb.years, {2014})

        self.assertNotIn("2013-01-02", hb)
        self.assertNotIn("2014-01-02", hb)
        self.assertNotIn("2015-01-02", hb)
        self.assertSetEqual(hb.years, {2013, 2014, 2015})

        self.assertSetEqual(
            HolidayBase(years=range(2010, 2016)).years, {2010, 2011, 2012, 2013, 2014, 2015}
        )
        self.assertSetEqual(HolidayBase(years=(2013, 2015, 2015)).years, {2013, 2015})
        self.assertSetEqual(HolidayBase(years=(2013.0, 2015.0, 2015.0)).years, {2013, 2015})
        self.assertSetEqual(HolidayBase(years=2015).years, {2015})
        self.assertSetEqual(HolidayBase(years=2015.0).years, {2015})
        self.assertSetEqual(HolidayBase(years="2015").years, {2015})
        self.assertSetEqual(HolidayBase(years=iter((2013, 2015, 2015))).years, {2013, 2015})


class TestCategories(TestCase):
    class CustomCategoryClass(HolidayBase):
        country = "CCC"
        default_category = "CC"
        subdivisions = ("SD_1", "SD_2")
        supported_categories = ("CC", "CC_1", "CC_2")

        def _populate_cc_holidays(self):
            self._add_holiday_may_15("CC Holiday")

        def _populate_cc_1_holidays(self):
            self._add_holiday_may_16("CC1 Holiday")

        def _populate_cc_2_holidays(self):
            self._add_holiday_jun_15("CC2 Holiday")

        def _populate_subdiv_sd_1_cc_holidays(self):
            self._add_holiday_jul_1("SD_1 CC Holiday")

        def _populate_subdiv_sd_1_cc_1_holidays(self):
            self._add_holiday_jul_1("SD_1 CC_1 Holiday")

        def _populate_subdiv_sd_2_cc_holidays(self):
            self._add_holiday_aug_1("SD_2 CC Holiday")

    def test_default_category(self):
        ccc = TestCategories.CustomCategoryClass(years=2024)
        self.assertEqual(ccc.categories, {TestCategories.CustomCategoryClass.default_category})
        for name in ("CC Holiday",):
            self.assertTrue(ccc.get_named(name, lookup="exact"))
        for name in ("CC1 Holiday", "CC2 Holiday", "SD_1 CC_1 Holiday", "SD_2 CC Holiday"):
            self.assertFalse(ccc.get_named(name, lookup="exact"))

        # Default category with subdiv.
        ccc_sd2 = TestCategories.CustomCategoryClass(years=2024, subdiv="SD_2")
        self.assertEqual(ccc_sd2.categories, {TestCategories.CustomCategoryClass.default_category})
        for name in ("CC Holiday", "SD_2 CC Holiday"):
            self.assertTrue(ccc_sd2.get_named(name, lookup="exact"), name)
        for name in ("CC1 Holiday", "CC2 Holiday", "SD_1 CC_1 Holiday"):
            self.assertFalse(ccc_sd2.get_named(name, lookup="exact"), name)

    @patch.object(CustomCategoryClass, "default_category", None)
    def test_no_default_category(self):
        self.assertRaises(ValueError, lambda: TestCategories.CustomCategoryClass(years=2024))
        self.assertRaises(
            ValueError, lambda: TestCategories.CustomCategoryClass(years=2024, subdiv="SD_1")
        )

        # Explicitly set category.
        ccc = TestCategories.CustomCategoryClass(years=2024, categories="CC")
        self.assertEqual(ccc.categories, {"CC"})
        self.assertIn("2024-05-15", ccc)

    def test_non_default_categories(self):
        for categories in (
            {"CC_1": ("2024-05-16",)},
            {"CC_2": ("2024-06-15",)},
        ):
            for category in categories:
                ccc = TestCategories.CustomCategoryClass(years=2024, categories=category)
                self.assertEqual(ccc.categories, set(categories), category)
                for dt in categories[category]:
                    self.assertIn(dt, ccc)


class TestCopy(TestCase):
    def test_copy_type_and_content(self):
        hb = CountryStub1(years=2020)
        hb_copy = hb.copy()

        self.assertIs(type(hb_copy), CountryStub1)
        self.assertIsNot(hb_copy, hb)
        self.assertEqual(hb, hb_copy)

        self.assertEqual(hb, copy.copy(hb))
        self.assertIsNot(hb.years, copy.copy(hb).years)

    def test_copy_mutable_attributes(self):
        hb = CountryStub1(years=2020, categories=(PUBLIC, SCHOOL))
        hb_copy = hb.copy()

        for name in ("categories", "weekend", "weekend_workdays", "years"):
            with self.subTest(name=name):
                self.assertIsNot(getattr(hb, name), getattr(hb_copy, name))
                self.assertSetEqual(getattr(hb, name), getattr(hb_copy, name))

    def test_copy_no_shared_sets(self):
        for hb in (
            CountryStub1(years=2020),
            CountryStub1(years=2020) + CountryStub2(years=2020),
            HK(years=2020),
        ):
            hb_copy = hb.copy()
            for name, value in hb.__dict__.items():
                if isinstance(value, set):
                    with self.subTest(name=name):
                        self.assertIsNot(value, getattr(hb_copy, name))
            self.assertIsNot(hb.weekend, hb_copy.weekend)

    def test_copy_holidays_are_independent(self):
        hb = CountryStub1(years=2020)
        hb_copy = hb.copy()

        hb_copy["2020-03-03"] = "Custom Holiday"
        self.assertIn("2020-03-03", hb_copy)
        self.assertNotIn("2020-03-03", hb)

        hb["2020-03-04"] = "Another Custom Holiday"
        self.assertIn("2020-03-04", hb)
        self.assertNotIn("2020-03-04", hb_copy)

    def test_copy_years(self):
        hb = CountryStub1(years=2020)
        hb_copy = hb.copy()

        self.assertIn("2030-01-01", hb)
        self.assertSetEqual(hb.years, {2020, 2030})
        self.assertSetEqual(hb_copy.years, {2020})
        self.assertIn("2030-01-01", hb_copy)
        self.assertSetEqual(hb_copy.years, {2020, 2030})

        hb_copy = hb.copy()
        self.assertIn("2040-01-01", hb_copy)
        self.assertSetEqual(hb_copy.years, {2020, 2030, 2040})
        self.assertSetEqual(hb.years, {2020, 2030})
        self.assertIn("2040-01-01", hb)

    def test_copy_categories(self):
        hb = CountryStub1(years=2020, categories=(PUBLIC, SCHOOL))
        hb_copy = hb.copy()

        hb_copy.categories.discard(SCHOOL)
        self.assertSetEqual(hb_copy.categories, {PUBLIC})
        self.assertSetEqual(hb.categories, {PUBLIC, SCHOOL})

    def test_copy_weekend(self):
        hb = CountryStub1(years=2020)
        hb_copy = hb.copy()

        hb_copy.weekend.discard(SAT)
        self.assertSetEqual(hb_copy.weekend, {SUN})
        self.assertSetEqual(hb.weekend, {SAT, SUN})
        self.assertSetEqual(HolidayBase.weekend, {SAT, SUN})

    def test_copy_weekend_workdays(self):
        hb = CountryStub1(years=2020)
        hb_copy = hb.copy()

        hb_copy.weekend_workdays.add(date(2020, 1, 4))
        self.assertNotIn(date(2020, 1, 4), hb.weekend_workdays)

        hb_copy = hb.copy()
        self.assertTrue(hb.is_working_day("2024-02-24"))
        self.assertNotIn(2024, hb_copy.years)
        self.assertNotIn(date(2024, 2, 24), hb_copy.weekend_workdays)
        self.assertTrue(hb_copy.is_working_day("2024-02-24"))

    def test_copy_observed_reassignment(self):
        hb = CountryStub1(years=2012)
        hb_copy = hb.copy()

        hb_copy.observed = False
        self.assertIn("2012-01-02", hb)
        self.assertNotIn("2012-01-02", hb_copy)

    def test_copy_sum(self):
        hs = CountryStub1(years=2014) + CountryStub2(years=2015)
        hs_copy = hs.copy()

        self.assertEqual(hs, hs_copy)
        self.assertIsNot(hs_copy.holidays, hs.holidays)
        self.assertEqual(len(hs_copy.holidays), len(hs.holidays))
        for operand, operand_copy in zip(hs.holidays, hs_copy.holidays):
            self.assertIsNot(operand, operand_copy)
            self.assertIsNot(operand.years, operand_copy.years)
            self.assertEqual(operand, operand_copy)

        for name in ("categories", "weekend", "weekend_workdays", "years"):
            with self.subTest(name=name):
                self.assertIsNot(getattr(hs, name), getattr(hs_copy, name))

    def test_copy_sum_years(self):
        hs = CountryStub1(years=2014) + CountryStub2(years=2015)
        hs_copy = hs.copy()

        self.assertIn("2030-03-01", hs)
        self.assertSetEqual(hs.years, {2014, 2015, 2030})
        self.assertSetEqual(hs_copy.years, {2014, 2015})
        for operand in hs_copy.holidays:
            self.assertNotIn(2030, operand.years)

        self.assertIn("2030-03-01", hs_copy)
        self.assertSetEqual(hs_copy.years, {2014, 2015, 2030})

    def test_copy_sum_entity_attributes(self):
        hs = CountryStub1(years=2014, subdiv="Subdiv 1") + CountryStub2(
            years=2015, subdiv="Subdiv-3"
        )
        hs_copy = hs.copy()
        for name in ("country", "subdiv"):
            with self.subTest(name=name):
                self.assertIsNot(getattr(hs, name), getattr(hs_copy, name))
                self.assertListEqual(getattr(hs, name), getattr(hs_copy, name))

        self.assertIs(hs_copy._entity_code, hs_copy.country)

        hs = MarketStub1(years=2013) + MarketStub2(years=2014)
        hs_copy = hs.copy()
        self.assertIsNot(hs.market, hs_copy.market)
        self.assertListEqual(hs.market, hs_copy.market)
        self.assertIs(hs_copy._entity_code, hs_copy.market)

        hs = CountryStub1(years=2014, subdiv="Subdiv 1") + CountryStub1(
            years=2014, subdiv="Subdiv 2"
        )
        hs_copy = hs.copy()
        self.assertEqual(hs_copy.country, "CS1")
        self.assertIsNot(hs.subdiv, hs_copy.subdiv)
        self.assertListEqual(hs.subdiv, hs_copy.subdiv)


class TestDeepCopy(TestCase):
    def test_deepcopy_type_and_content(self):
        hb = CountryStub1(years=2020)
        hb_copy = copy.deepcopy(hb)

        self.assertIs(type(hb_copy), CountryStub1)
        self.assertIsNot(hb_copy, hb)
        self.assertEqual(hb, hb_copy)
        self.assertDictEqual(dict(hb), dict(hb_copy))

    def test_deepcopy_mutable_attributes(self):
        hb = CountryStub1(years=2020, categories=(PUBLIC, SCHOOL))
        hb_copy = copy.deepcopy(hb)

        for name in ("categories", "weekend", "weekend_workdays", "years"):
            with self.subTest(name=name):
                self.assertIsNot(getattr(hb, name), getattr(hb_copy, name))
                self.assertSetEqual(getattr(hb, name), getattr(hb_copy, name))

    def test_deepcopy_holidays_are_independent(self):
        hb = CountryStub1(years=2020)
        hb_copy = copy.deepcopy(hb)

        hb_copy["2020-03-03"] = "Custom Holiday"
        self.assertIn("2020-03-03", hb_copy)
        self.assertNotIn("2020-03-03", hb)

        hb["2020-03-04"] = "Another Custom Holiday"
        self.assertIn("2020-03-04", hb)
        self.assertNotIn("2020-03-04", hb_copy)

    def test_deepcopy_years(self):
        hb = CountryStub1(years=2020)
        hb_copy = copy.deepcopy(hb)

        self.assertIn("2030-01-01", hb)
        self.assertSetEqual(hb.years, {2020, 2030})
        self.assertSetEqual(hb_copy.years, {2020})
        self.assertIn("2030-01-01", hb_copy)
        self.assertSetEqual(hb_copy.years, {2020, 2030})

    def test_deepcopy_weekend(self):
        hb = CountryStub1(years=2020)
        hb_copy = copy.deepcopy(hb)

        hb_copy.weekend.discard(SAT)
        self.assertSetEqual(hb_copy.weekend, {SUN})
        self.assertSetEqual(hb.weekend, {SAT, SUN})
        self.assertSetEqual(HolidayBase.weekend, {SAT, SUN})

        hk = HK(years=2020)
        hk_copy = copy.deepcopy(hk)
        self.assertSetEqual(hk_copy.weekend, {SUN})
        self.assertIsNot(hk_copy.weekend, hk.weekend)

    def test_deepcopy_weekend_workdays(self):
        hb = CountryStub1(years=2020)
        hb_copy = copy.deepcopy(hb)

        hb_copy.weekend_workdays.add(date(2020, 1, 4))
        self.assertNotIn(date(2020, 1, 4), hb.weekend_workdays)

        self.assertTrue(hb.is_working_day("2024-02-24"))
        self.assertNotIn(2024, hb_copy.years)
        self.assertTrue(hb_copy.is_working_day("2024-02-24"))

    def test_deepcopy_static_holidays(self):
        hb = CountryStub1(years=2020)
        hb_copy = copy.deepcopy(hb)

        self.assertIsNot(hb.special_public_holidays, hb_copy.special_public_holidays)
        self.assertDictEqual(hb.special_public_holidays, hb_copy.special_public_holidays)
        # A new instance is not affected by the copy.
        self.assertDictEqual(CountryStub1().special_public_holidays, hb.special_public_holidays)

    def test_deepcopy_mixin_attributes(self):
        hk = HK(years=2024, preferred_discretionary_holidays=(WINTER_SOLSTICE,))
        hk_copy = copy.deepcopy(hk)

        self.assertIsNot(
            hk.preferred_discretionary_holidays, hk_copy.preferred_discretionary_holidays
        )
        self.assertSetEqual(
            hk_copy.preferred_discretionary_holidays, hk.preferred_discretionary_holidays
        )
        self.assertEqual(hk, hk_copy)

    def test_deepcopy_observed_reassignment(self):
        hb = CountryStub1(years=2012)
        hb_copy = copy.deepcopy(hb)

        hb_copy.observed = False
        self.assertIn("2012-01-02", hb)
        self.assertNotIn("2012-01-02", hb_copy)

    def test_deepcopy_localized_entity(self):
        ua = UA(years=2024, language="uk")
        ua_copy = copy.deepcopy(ua)

        self.assertEqual(ua, ua_copy)
        self.assertEqual(ua_copy.language, "uk")
        self.assertEqual(ua_copy["2020-01-01"], ua["2020-01-01"])
        # The translation function is only read, so it is shared.
        self.assertIs(ua_copy.tr, ua.tr)

    def test_deepcopy_sum(self):
        hs = CountryStub1(years=2014) + CountryStub2(years=2015)
        hs_copy = copy.deepcopy(hs)

        self.assertIs(type(hs_copy), HolidaySum)
        self.assertEqual(hs, hs_copy)
        self.assertIsNot(hs_copy.holidays, hs.holidays)
        for operand, operand_copy in zip(hs.holidays, hs_copy.holidays):
            self.assertIsNot(operand, operand_copy)
            self.assertIsNot(operand.years, operand_copy.years)
            self.assertEqual(operand, operand_copy)

        self.assertIn("2030-03-01", hs)
        self.assertSetEqual(hs_copy.years, {2014, 2015})
        for operand in hs_copy.holidays:
            self.assertNotIn(2030, operand.years)

        self.assertIn("2030-03-01", hs_copy)
        self.assertSetEqual(hs_copy.years, {2014, 2015, 2030})

    def test_deepcopy_sum_entity_attributes(self):
        hs = CountryStub1(years=2014, subdiv="Subdiv 1") + CountryStub2(
            years=2015, subdiv="Subdiv-3"
        )
        hs_copy = copy.deepcopy(hs)
        for name in ("country", "subdiv"):
            with self.subTest(name=name):
                self.assertIsNot(getattr(hs, name), getattr(hs_copy, name))
                self.assertListEqual(getattr(hs, name), getattr(hs_copy, name))
        self.assertIs(hs_copy._entity_code, hs_copy.country)

        hs = MarketStub1(years=2013) + MarketStub2(years=2014)
        hs_copy = copy.deepcopy(hs)
        self.assertIsNot(hs.market, hs_copy.market)
        self.assertListEqual(hs.market, hs_copy.market)
        self.assertIs(hs_copy._entity_code, hs_copy.market)

    def test_deepcopy_memo(self):
        operand = CountryStub1(years=2020)
        hs_1 = operand + CountryStub2(years=2020)
        hs_2 = operand + CountryStub3(years=2020)

        # An operand shared by two sums is copied once.
        hs_1_copy, hs_2_copy = copy.deepcopy([hs_1, hs_2])
        self.assertIs(hs_1_copy.holidays[0], hs_2_copy.holidays[0])
        self.assertIsNot(hs_1_copy.holidays[0], operand)

        # Copying the same object twice within one call gives a single copy.
        hb = CountryStub1(years=2020)
        first, second = copy.deepcopy((hb, hb))
        self.assertIs(first, second)
        self.assertIsNot(first, hb)

    def test_deepcopy_pickle_unaffected(self):
        hb = CountryStub1(years=2020)
        hb_copy = copy.deepcopy(hb)
        loaded = pickle.loads(pickle.dumps(hb_copy))

        self.assertEqual(loaded, hb)
        # Copying leaves the original's state untouched: `weekend` stays a class attribute.
        self.assertNotIn("weekend", hb.__getstate__())
        # The copy owns its `weekend` set, which survives a pickle round trip.
        self.assertIn("weekend", hb_copy.__getstate__())
        self.assertSetEqual(loaded.weekend, hb_copy.weekend)
        self.assertIsNot(loaded.weekend, HolidayBase.weekend)


class TestReassignment(TestCase):
    class CustomClass(HolidayBase):
        country = "RC"
        supported_categories = (PUBLIC, SCHOOL)

        def _populate_public_holidays(self):
            self._add_holiday_jan_1("Public Holiday")

        def _populate_school_holidays(self):
            self._add_holiday_may_1("School Holiday")

    def test_categories(self):
        hb = TestReassignment.CustomClass(years=2024)
        self.assertSetEqual(hb.categories, {PUBLIC})

        # A string is normalized to a set, as in the constructor.
        hb.categories = SCHOOL
        self.assertSetEqual(hb.categories, {SCHOOL})
        self.assertIn("2024-05-01", hb)
        self.assertNotIn("2024-01-01", hb)

        # An iterable is accepted, as in the constructor.
        hb.categories = (PUBLIC, SCHOOL)
        self.assertSetEqual(hb.categories, {PUBLIC, SCHOOL})
        self.assertIn("2024-01-01", hb)
        self.assertIn("2024-05-01", hb)

        # Unsupported categories are rejected and the object is left untouched.
        self.assertRaises(ValueError, lambda: setattr(hb, "categories", "UNSUPPORTED"))
        self.assertSetEqual(hb.categories, {PUBLIC, SCHOOL})
        self.assertIn("2024-01-01", hb)

    def test_years(self):
        hb = TestReassignment.CustomClass(years=2024)
        self.assertIn("2024-01-01", hb)

        # A single year is accepted, as in the constructor, and the holidays are
        # re-populated for that year only.
        hb.years = 2025
        self.assertSetEqual(hb.years, {2025})
        self.assertEqual(len(hb), 1)
        self.assertIn("2025-01-01", hb)

        # An iterable is normalized to a set.
        hb.years = (2024, 2026)
        self.assertSetEqual(hb.years, {2024, 2026})
        self.assertIn("2024-01-01", hb)
        self.assertIn("2026-01-01", hb)

        # An int assignment does not break a later re-population.
        hb.categories = SCHOOL
        self.assertSetEqual(hb.years, {2024, 2026})
        self.assertIn("2024-05-01", hb)
        self.assertIn("2026-05-01", hb)

    def test_years_rejects_booleans(self):
        hb = TestReassignment.CustomClass(years=2024)
        holidays = dict(hb)

        for years in (False, True, [False], (2026, True)):
            with self.subTest(years=years):
                with self.assertRaisesRegex(TypeError, r"Cannot use bool as a year\."):
                    TestReassignment.CustomClass(years=years)
                with self.assertRaisesRegex(TypeError, r"Cannot use bool as a year\."):
                    hb.years = years
                self.assertSetEqual(hb.years, {2024})
                self.assertDictEqual(dict(hb), holidays)

    def test_years_on_empty_object(self):
        # An object without holidays yet is populated when years are assigned,
        # as the constructor would.
        hb = TestReassignment.CustomClass()
        self.assertEqual(len(hb), 0)

        hb.years = 2024
        self.assertSetEqual(hb.years, {2024})
        self.assertIn("2024-01-01", hb)

    def test_sum(self):
        hs = TestReassignment.CustomClass(years=2024) + TestReassignment.CustomClass(years=2024)

        # `HolidaySum._populate` re-populates from its operands, so the assigned
        # years are added to the ones they already cover.
        hs.years = 2025
        self.assertIn("2024-01-01", hs)
        self.assertIn("2025-01-01", hs)


class TestDeprecationWarnings(TestCase):
    def test_prov_deprecation(self):
        with self.assertWarns(Warning):
            CountryStub1(prov="Subdiv 1")

    def test_state_deprecation(self):
        with self.assertWarns(Warning):
            CountryStub1(state="Subdiv 1")


class TestEqualityInequality(TestCase):
    def test_eq(self):
        hb_1 = CountryStub1()
        hb_2 = CountryStub2()
        hb_3 = CountryStub1(subdiv="Subdiv 1")

        self.assertEqual(hb_1, hb_1)
        self.assertEqual(hb_2, hb_2)
        self.assertEqual(hb_3, hb_3)

        hb_4 = CountryStub1(years=2014)
        hb_5 = CountryStub1(years=2014)
        self.assertEqual(hb_4, hb_5)
        self.assertEqual(hb_5, hb_4)

        hb_6 = CountryStub2(years=(2014, 2015))
        hb_7 = CountryStub2(years=(2014, 2015))
        self.assertEqual(hb_6, hb_7)
        self.assertEqual(hb_7, hb_6)

        hb_8 = CountryStub3(language="fr")
        hb_9 = CountryStub3(language="fr")
        self.assertEqual(hb_8, hb_9)
        self.assertEqual(hb_9, hb_8)

        # Use assertFalse instead of assertNotEqual as we want to check "==" explicitly.
        self.assertFalse(hb_1 == {})
        self.assertFalse(hb_2 == {})
        self.assertFalse(hb_3 == {})
        self.assertFalse(hb_1 == hb_2)
        self.assertFalse(hb_2 == hb_1)
        self.assertFalse(hb_1 == hb_3)
        self.assertFalse(hb_3 == hb_1)
        self.assertFalse(hb_2 == hb_3)
        self.assertFalse(hb_3 == hb_2)

    def test_ne(self):
        hb_1 = CountryStub1()
        hb_2 = CountryStub2()
        hb_3 = CountryStub1(subdiv="Subdiv 1")

        self.assertNotEqual(hb_1, {})
        self.assertNotEqual(hb_2, {})
        self.assertNotEqual(hb_3, {})
        self.assertNotEqual(hb_1, hb_2)
        self.assertNotEqual(hb_2, hb_1)
        self.assertNotEqual(hb_1, hb_3)
        self.assertNotEqual(hb_3, hb_1)
        self.assertNotEqual(hb_2, hb_3)
        self.assertNotEqual(hb_3, hb_2)

        hb_4 = CountryStub1(years=2014)
        hb_5 = CountryStub2(years=2015)
        self.assertNotEqual(hb_1, hb_4)
        self.assertNotEqual(hb_4, hb_1)
        self.assertNotEqual(hb_2, hb_5)
        self.assertNotEqual(hb_5, hb_2)
        self.assertNotEqual(hb_4, hb_5)
        self.assertNotEqual(hb_5, hb_4)

        hb_6 = CountryStub1(years=2014, subdiv="Subdiv 1")
        hb_7 = CountryStub1(years=2014, subdiv="Subdiv 2")
        self.assertNotEqual(hb_6, hb_7)
        self.assertNotEqual(hb_7, hb_6)

        hb_8 = CountryStub1(years=2014)
        hb_9 = CountryStub1(years=2014, language="fr")
        self.assertNotEqual(hb_8, hb_9)
        self.assertNotEqual(hb_9, hb_8)

        # Use assertFalse instead of assertEqual in order to check "!=" explicitly.
        self.assertFalse(hb_1 != hb_1)
        self.assertFalse(hb_2 != hb_2)
        self.assertFalse(hb_3 != hb_3)


class TestGetList(TestCase):
    def test_get_list_multiple_countries(self):
        hb_country_1 = CountryStub1(years=2021)
        hb_country_2 = CountryStub1(years=2021)
        hb_country_1._add_holiday_dec_20("Custom Holiday 1")
        hb_country_2._add_holiday_dec_20("Custom Holiday 2")

        self.assertEqual(hb_country_1["2021-12-20"], "Custom Holiday 1")
        self.assertEqual(hb_country_2["2021-12-20"], "Custom Holiday 2")
        self.assertListEqual(hb_country_1.get_list("2021-12-20"), ["Custom Holiday 1"])
        self.assertListEqual(hb_country_2.get_list("2021-12-20"), ["Custom Holiday 2"])

        hb_combined = hb_country_1 + hb_country_2
        self.assertEqual(hb_combined["2021-12-20"], "Custom Holiday 1; Custom Holiday 2")
        self.assertListEqual(
            hb_combined.get_list("2021-12-20"), ["Custom Holiday 1", "Custom Holiday 2"]
        )

    def test_get_list_multiple_subdivisions(self):
        hb_subdiv_1 = CountryStub1(subdiv="Subdiv 1", years=2021)
        hb_subdiv_2 = CountryStub1(subdiv="Subdiv 2", years=2021)
        self.assertEqual(hb_subdiv_1["2021-08-10"], "Subdiv 1 Custom Holiday")
        self.assertEqual(hb_subdiv_2["2021-08-10"], "Subdiv 2 Custom Holiday")
        self.assertListEqual(hb_subdiv_1.get_list("2021-08-10"), ["Subdiv 1 Custom Holiday"])
        self.assertListEqual(hb_subdiv_2.get_list("2021-08-10"), ["Subdiv 2 Custom Holiday"])

        hb_combined = hb_subdiv_1 + hb_subdiv_2
        self.assertEqual(
            hb_combined["2021-08-10"], "Subdiv 1 Custom Holiday; Subdiv 2 Custom Holiday"
        )
        self.assertListEqual(
            hb_combined.get_list("2021-08-10"),
            ["Subdiv 1 Custom Holiday", "Subdiv 2 Custom Holiday"],
        )


class TestGetNamed(TestCase):
    def test_contains(self):
        hb = CountryStub1(years=2022)
        for name in ("New", "Year"):
            self.assertListEqual(hb.get_named(name, lookup="contains"), [date(2022, 1, 1)])
        self.assertListEqual(
            hb.get_named("Independence Day", lookup="contains"),
            [date(2022, 6, 19), date(2022, 6, 20), date(2022, 7, 4)],
        )
        self.assertListEqual(hb.get_named("independence day", lookup="contains"), [])
        self.assertListEqual(hb.get_named("Thanksgiving", lookup="contains"), [date(2022, 11, 24)])
        self.assertListEqual(hb.get_named("Thanksgivi", lookup="contains"), [date(2022, 11, 24)])
        self.assertListEqual(hb.get_named("thanks", lookup="contains"), [])
        self.assertSetEqual(hb.years, {2022})

        hb = CountryStub1(observed=False, years=2022)
        self.assertListEqual(
            hb.get_named("Independence Day", lookup="contains"),
            [date(2022, 6, 19), date(2022, 7, 4)],
        )
        self.assertListEqual(hb.get_named("independence day", lookup="contains"), [])
        self.assertSetEqual(hb.years, {2022})

    def test_exact(self):
        hb = CountryStub1(years=2022)
        for name in ("New", "Day"):
            self.assertListEqual(hb.get_named(name, lookup="exact"), [])
        self.assertListEqual(hb.get_named("Independence Day", lookup="exact"), [date(2022, 7, 4)])
        self.assertListEqual(hb.get_named("Thanksgiving", lookup="exact"), [date(2022, 11, 24)])
        self.assertListEqual(hb.get_named("thanksgiving", lookup="exact"), [])
        self.assertSetEqual(hb.years, {2022})

        hb = CountryStub1(observed=False, years=2022)
        self.assertListEqual(hb.get_named("Independence Day", lookup="exact"), [date(2022, 7, 4)])
        self.assertSetEqual(hb.years, {2022})

    def test_icontains(self):
        hb = CountryStub1(years=2022)
        for name in ("Thanksgiving", "thanksgiving", "Thanksgivi"):
            self.assertListEqual(hb.get_named(name, lookup="icontains"), [date(2022, 11, 24)])
        self.assertListEqual(
            hb.get_named("Independence Day", lookup="icontains"),
            [date(2022, 6, 19), date(2022, 6, 20), date(2022, 7, 4)],
        )
        self.assertSetEqual(hb.years, {2022})

        hb = CountryStub1(observed=False, years=2022)
        self.assertListEqual(
            hb.get_named("Independence Day", lookup="icontains"),
            [date(2022, 6, 19), date(2022, 7, 4)],
        )
        self.assertSetEqual(hb.years, {2022})

    def test_iexact(self):
        hb = CountryStub1(years=2022)
        for name in ("new year's day", "New Year's Day"):
            self.assertListEqual(hb.get_named(name, lookup="iexact"), [date(2022, 1, 1)])
        for name in ("New Year Day", "New Year", "year", "NEW Year"):
            self.assertListEqual(hb.get_named(name, lookup="iexact"), [])
        self.assertListEqual(hb.get_named("independence day", lookup="iexact"), [date(2022, 7, 4)])
        self.assertListEqual(hb.get_named("thanksgiving", lookup="iexact"), [date(2022, 11, 24)])
        self.assertListEqual(hb.get_named("Thanksgivin", lookup="iexact"), [])
        self.assertSetEqual(hb.years, {2022})

        hb = CountryStub1(observed=False, years=2022)
        self.assertListEqual(hb.get_named("independence day", lookup="iexact"), [date(2022, 7, 4)])
        self.assertSetEqual(hb.years, {2022})

    def test_invalid(self):
        hb = CountryStub1(years=2022)
        self.assertRaises(
            AttributeError, lambda: hb.get_named("Independence Day", lookup="invalid")
        )

    def test_istartswith(self):
        hb = CountryStub1(years=2022)
        for name in ("new year's", "New Year's", "New Year's day"):
            self.assertListEqual(hb.get_named(name, lookup="istartswith"), [date(2022, 1, 1)])
        for name in ("New Year Day", "New Year holiday", "New Year's Day Holiday", "year"):
            self.assertListEqual(hb.get_named(name, lookup="istartswith"), [])
        self.assertListEqual(
            hb.get_named("independence day", lookup="istartswith"), [date(2022, 7, 4)]
        )
        self.assertSetEqual(hb.years, {2022})

        hb = CountryStub1(observed=False, years=2022)
        self.assertListEqual(
            hb.get_named("independence day", lookup="istartswith"), [date(2022, 7, 4)]
        )
        self.assertSetEqual(hb.years, {2022})

    def test_istartswith_unicode_lowercase_expansion(self):
        hb = HolidayBase()
        hb[date(2026, 5, 1)] = "İşçi ve Emekçiler Bayramı"
        for name in ("i", "i\u0307", "i\u0307ş", "İş"):
            with self.subTest(name=name):
                self.assertListEqual(hb.get_named(name, lookup="istartswith"), [date(2026, 5, 1)])
        self.assertListEqual(hb.get_named("ix", lookup="istartswith"), [])

    def test_istartswith_contextual_lowercase(self):
        hb = HolidayBase()
        dt = date(2026, 1, 1)
        for name, prefix in (("ΟΣΑ", "ΟΣ"), ("İΣΑ", "İΣ")):
            with self.subTest(name=name):
                hb[dt] = name
                self.assertListEqual(hb.get_named(prefix, lookup="istartswith"), [dt])
                del hb[dt]

    def test_startswith(self):
        hb = CountryStub1(years=2022)
        for name in ("New Year's", "New Year"):
            self.assertListEqual(hb.get_named(name, lookup="startswith"), [date(2022, 1, 1)])
        for name in ("New Year Day", "New Year Holiday", "New Year's Day Holiday", "year"):
            self.assertListEqual(hb.get_named(name, lookup="startswith"), [])
        self.assertListEqual(
            hb.get_named("Independence Day", lookup="startswith"), [date(2022, 7, 4)]
        )
        self.assertListEqual(
            hb.get_named("Christmas", lookup="startswith"),
            [date(2022, 12, 25), date(2022, 12, 26)],
        )
        self.assertSetEqual(hb.years, {2022})

        hb = CountryStub1(observed=False, years=2022)
        self.assertListEqual(
            hb.get_named("Independence Day", lookup="startswith"), [date(2022, 7, 4)]
        )
        self.assertListEqual(hb.get_named("Christmas", lookup="startswith"), [date(2022, 12, 25)])
        self.assertSetEqual(hb.years, {2022})


class TestHelperMethods(TestCase):
    def setUp(self):
        self.hb = CountryStub1()

    def test_add_holiday(self):
        self.hb._populate(2023)
        self.hb._add_holiday("Test 1", date(2023, JAN, 5))
        self.hb._add_holiday("Test 2", (JAN, 6))
        self.hb._add_holiday_jan_7("Test 3")

        self.assertIn("2023-01-05", self.hb)
        self.assertIn("2023-01-06", self.hb)
        self.assertIn("2023-01-07", self.hb)

        for args in (
            (date(2020, JAN, 5),),
            (JAN, 5, "Test 1", True),
            ("Test", "Test"),
        ):
            self.assertRaises(TypeError, lambda: self.hb._add_holiday(*args))

    def test_add_multiday_holiday(self):
        self.hb._populate(2024)

        name = "Multi-day Holiday"
        self.hb._add_multiday_holiday(self.hb._add_holiday(name, (JAN, 1)), 5)
        self.assertIn("2024-01-01", self.hb)
        self.assertIn("2024-01-02", self.hb)
        self.assertIn("2024-01-03", self.hb)
        self.assertIn("2024-01-04", self.hb)
        self.assertIn("2024-01-05", self.hb)
        self.assertIn("2024-01-06", self.hb)
        self.assertEqual(len(self.hb.get_named(name)), 6)

        name_2 = "Multi-day Holiday 2"
        self.hb._add_multiday_holiday(self.hb._add_holiday(name, (DEC, 25)), 6, name=name_2)
        self.assertIn("2024-12-25", self.hb)
        self.assertIn("2024-12-26", self.hb)
        self.assertIn("2024-12-27", self.hb)
        self.assertIn("2024-12-28", self.hb)
        self.assertIn("2024-12-29", self.hb)
        self.assertIn("2024-12-30", self.hb)
        self.assertIn("2024-12-31", self.hb)
        # DEC, 25 itself is name instead of name_2.
        self.assertEqual(len(self.hb.get_named(name_2)), 6)

    def test_add_multiday_holiday_invalid_args(self):
        self.hb._populate(2024)
        with self.assertRaises(ValueError):
            self.hb._add_multiday_holiday(date(2024, DEC, 1), 3)

    def test_is_leap_year(self):
        self.hb._populate(1999)
        self.assertFalse(self.hb._is_leap_year())

        self.hb._populate(2000)
        self.assertTrue(self.hb._is_leap_year())

        self.hb._populate(2004)
        self.assertTrue(self.hb._is_leap_year())

        self.hb._populate(2200)
        self.assertFalse(self.hb._is_leap_year())

    def test_is_weekend(self):
        self.hb._populate(2022)
        dts = (date(2022, 10, 3), date(2022, 10, 4), (OCT, 3), (OCT, 4))

        self.hb.weekend = {MON, TUE}
        for dt in dts:
            self.assertTrue(self.hb._is_weekend(dt))
            self.assertFalse(self.hb._is_weekday(dt))

        self.hb.weekend = {}
        for dt in dts:
            self.assertFalse(self.hb._is_weekend(dt))
            self.assertTrue(self.hb._is_weekday(dt))

        self.hb.weekend = {SAT, SUN}
        for dt in (date(2022, 10, 1), date(2022, 10, 2)):
            self.assertTrue(self.hb._is_weekend(dt))
            self.assertFalse(self.hb._is_weekday(dt))
        for dt in ((OCT, 1), (OCT, 2)):
            self.assertTrue(self.hb._is_weekend(dt))
            self.assertTrue(self.hb._is_weekend(*dt))
            self.assertFalse(self.hb._is_weekday(dt))
            self.assertFalse(self.hb._is_weekday(*dt))

        for dt in (date(2022, 10, 3), date(2022, 10, 4)):
            self.assertFalse(self.hb._is_weekend(dt))
            self.assertTrue(self.hb._is_weekday(dt))
        for dt in ((OCT, 3), (OCT, 4)):
            self.assertFalse(self.hb._is_weekend(dt))
            self.assertFalse(self.hb._is_weekend(*dt))
            self.assertTrue(self.hb._is_weekday(dt))
            self.assertTrue(self.hb._is_weekday(*dt))


class TestHolidaySum(TestCase):
    def setUp(self) -> None:
        self.hb_1 = CountryStub1(years=2014)
        self.hb_2 = CountryStub2(years=2015)
        self.hb_3 = CountryStub3()
        self.hb_combined = self.hb_1 + self.hb_2 + self.hb_3

    def assertAdded(self):  # noqa: N802
        self.assertNotIn("2014-03-01", self.hb_1)
        self.assertNotIn("2014-05-01", self.hb_1)
        self.assertNotIn("2014-05-02", self.hb_1)
        self.assertIn("2014-03-01", self.hb_2)
        self.assertIn("2014-05-01", self.hb_3)
        self.assertIn("2014-05-02", self.hb_3)

        self.assertIn("2014-07-04", self.hb_1)
        self.assertIn("2014-07-04", self.hb_1 + self.hb_2)
        self.assertIn("2014-07-04", self.hb_2 + self.hb_1)
        self.assertIn("2015-07-04", self.hb_1 + self.hb_2)
        self.assertIn("2015-07-04", self.hb_2 + self.hb_1)

        self.assertIn("2000-03-01", self.hb_combined)
        self.assertIn("2000-05-01", self.hb_combined)
        self.assertIn("2000-05-02", self.hb_combined)
        self.assertIn("2000-07-04", self.hb_combined)
        self.assertIn("2000-07-04", self.hb_combined)

    def test_add_country(self):
        self.assertAdded()

        self.hb_combined = CountryStub1(years=2014)
        self.hb_combined += CountryStub2(years=2015)
        self.hb_combined += CountryStub3()
        self.assertAdded()

        self.hb_combined = (
            self.hb_1
            + (self.hb_2 + self.hb_3)
            + self.hb_1
            + (self.hb_3 + self.hb_2 + CountryStub2(subdiv="Subdiv-4"))
        )
        self.assertAdded()

        self.hb_combined = CountryStub1(years=2014, subdiv="Subdiv 1")
        self.hb_combined += CountryStub1(years=2014, subdiv="Subdiv 2")
        self.assertEqual(
            self.hb_combined["2014-08-10"], "Subdiv 1 Custom Holiday; Subdiv 2 Custom Holiday"
        )

        self.assertRaises(TypeError, lambda: self.hb_1 + {})

    def test_add_financial(self):
        hb_1 = MarketStub1(years=2013)
        hb_2 = MarketStub2(years=(2014, 2015))
        hb_combined = hb_1 + hb_2

        self.assertIn("2013-01-01", hb_1)
        self.assertIn("2014-01-01", hb_2)
        self.assertIn("2015-01-01", hb_2)
        self.assertIn("2013-01-01", hb_combined)
        self.assertIn("2014-01-01", hb_combined)
        self.assertIn("2015-01-01", hb_combined)
        self.assertListEqual(hb_combined.market, ["MS1", "MS2"])

    def test_add_observed(self):
        jp = JP(years=2021)
        hb_combined = jp + US(years=2021)
        self.assertIn("2021-08-09", hb_combined)
        self.assertNotIn("2021-08-10", hb_combined)
        self.assertNotIn("2021-08-10", jp)
        self.assertSetEqual(jp.years, {2021})
        self.assertNotIn("2024-05-07", hb_combined)
        self.assertNotIn("2024-05-07", jp)

    def test_add_operands_expanded_later(self):
        jp = JP()
        us = US()
        hb_combined = jp + us
        jp.get("2010-01-01")
        us.get("2020-01-01")
        self.assertIn("2000-01-01", hb_combined)

    def test_args(self):
        self.hb_1 = CountryStub1(years=2014, subdiv="Subdiv 1")
        self.hb_2 = CountryStub2(years=2015, subdiv="Subdiv-3")
        self.assertListEqual(self.hb_combined.country, ["CS1", "CS2", "CS3"])
        self.assertListEqual((self.hb_1 + self.hb_2).subdiv, ["Subdiv 1", "Subdiv-3"])
        self.assertListEqual((self.hb_2 + self.hb_1).subdiv, ["Subdiv-3", "Subdiv 1"])
        self.assertEqual((self.hb_1 + self.hb_3).subdiv, "Subdiv 1")

        self.assertTrue((self.hb_2 + self.hb_3).expand)
        self.assertSetEqual((self.hb_2 + self.hb_3).years, {2014, 2015})
        self.assertSetEqual((self.hb_3 + self.hb_2).years, {2014, 2015})

        self.hb_combined = sum(CountryStub1(subdiv=subdiv) for subdiv in CountryStub1.subdivisions)
        self.assertEqual(self.hb_combined.country, CountryStub1.country)
        self.assertEqual(self.hb_combined.subdiv, list(CountryStub1.subdivisions))


class TestInheritance(TestCase):
    def setUp(self):
        self.hb = CountryStub1()

    def test_custom_holidays(self):
        class CustomHolidays(CountryStub1):
            def _populate(self, year):
                super()._populate(year)
                self._add_holiday_jul_13("Ninja Turtle's Day")
                self._add_holiday_dec_31("New Year's Eve")
                del self[date(year, JAN, 1)]

        hb = CustomHolidays(years=(2014, 2020))
        self.assertIn("2014-01-01", self.hb)
        self.assertNotIn("2014-01-01", hb)
        self.assertIn("2014-12-31", hb)
        self.assertNotIn("2014-12-31", self.hb)

        self.assertIn("2020-01-01", self.hb)
        self.assertNotIn("2020-01-01", hb)
        self.assertIn("2020-12-31", hb)
        self.assertNotIn("2020-12-31", self.hb)

        self.assertNotIn("2014-07-13", self.hb)
        self.assertIn("2014-07-13", hb)
        self.assertNotIn("2020-07-13", self.hb)
        self.assertIn("2020-07-13", hb)


class TestIsWeekend(TestCase):
    def setUp(self):
        self.hb = CountryStub1()

    def test_is_weekend(self):
        self.hb._populate(2022)

        self.hb.weekend = {MON, TUE}
        for dt in (date(2022, 10, 3), date(2022, 10, 4), "2022-10-03", "2022-10-04"):
            self.assertTrue(self.hb.is_weekend(dt))

        self.hb.weekend = set()
        for dt in (date(2022, 10, 3), date(2022, 10, 4), "2022-10-03", "2022-10-04"):
            self.assertFalse(self.hb.is_weekend(dt))

        self.hb.weekend = {SAT, SUN}
        for dt in (date(2022, 10, 1), date(2022, 10, 2), "2022-10-01", "2022-10-02"):
            self.assertTrue(self.hb.is_weekend(dt))

        for dt in (date(2022, 10, 3), date(2022, 10, 4), "2022-10-03", "2022-10-04"):
            self.assertFalse(self.hb.is_weekend(dt))


class TestKeyTransforms(TestCase):
    def setUp(self):
        self.hb = CountryStub1()

    def test_date(self):
        dt = date(2014, 1, 1)
        self.assertIn(dt, self.hb)
        self.assertEqual(self.hb[dt], "New Year's Day")

        dt = date(2014, 1, 3)
        self.hb[dt] = "Fake Holiday"
        self.assertIn(dt, self.hb)
        self.assertEqual(self.hb.pop(dt), "Fake Holiday")
        self.assertNotIn(dt, self.hb)

    def test_date_subclass(self):
        class CustomDateType(date):
            pass

        self.assertTrue(issubclass(CustomDateType, date))
        self.assertIn(CustomDateType(2014, 1, 1), self.hb)
        self.assertNotIn(CustomDateType(2014, 1, 3), self.hb)

    def test_datetime(self):
        self.assertIn(datetime(2014, 1, 1, 13, 45), self.hb)
        self.assertEqual(self.hb[datetime(2014, 1, 1, 13, 45)], "New Year's Day")

        self.hb[datetime(2014, 1, 3, 1, 1)] = "Fake Holiday"
        self.assertIn(datetime(2014, 1, 3, 2, 2), self.hb)
        self.assertEqual(self.hb.pop(datetime(2014, 1, 3, 4, 4)), "Fake Holiday")
        self.assertNotIn(datetime(2014, 1, 3, 2, 2), self.hb)

    def test_exception(self):
        self.assertRaises((TypeError, ValueError), lambda: "abc" in self.hb)
        self.assertRaises((TypeError, ValueError), lambda: self.hb.get("abc123"))
        self.assertRaises(TypeError, lambda: self.hb.get({"123"}))
        self.assertRaises((TypeError, ValueError), self.hb.__setitem__, "abc", "Test")
        self.assertRaises((TypeError, ValueError), lambda: {} in self.hb)

    def test_string(self):
        self.assertIn("2014-01-01", self.hb)
        self.assertEqual(self.hb["2014-01-01"], "New Year's Day")
        self.assertIn("01/01/2014", self.hb)
        self.assertEqual(self.hb["01/01/2014"], "New Year's Day")

        self.hb["01/03/2014"] = "Fake Holiday"
        self.assertIn("01/03/2014", self.hb)
        self.assertNotIn("03/01/2014", self.hb)
        self.assertIn("2014-01-03", self.hb)
        self.assertNotIn("2014-03-01", self.hb)
        self.assertEqual(self.hb.pop("01/03/2014"), "Fake Holiday")

    def test_timestamp(self):
        self.assertIn(1388552400, self.hb)
        self.assertEqual(self.hb[1388552400], "New Year's Day")
        self.assertIn(1388552400.01, self.hb)
        self.assertEqual(self.hb[1388552400.01], "New Year's Day")

        self.hb[1388725200] = "Fake Holiday"
        self.assertIn(1388725201, self.hb)
        self.assertEqual(self.hb.pop(1388725202), "Fake Holiday")
        self.assertNotIn(1388725201, self.hb)

        self.assertEqual(self.hb[0], "New Year's Day")
        self.assertEqual(self.hb[-31536000], "New Year's Day")
        self.hb[-0.5] = "New Year's Eve"
        self.assertEqual(self.hb[date(1969, 12, 31)], "New Year's Eve")


class TestPop(TestCase):
    def setUp(self):
        self.hb = CountryStub1()

    def test_default(self):
        for default in (None, False, True, 0, "", object()):
            with self.subTest(default=default):
                self.assertIs(self.hb.pop("2014-01-02", default), default)
                self.assertIs(self.hb.pop("2014-01-02", default=default), default)

    def test_exception(self):
        self.assertRaises(KeyError, lambda: self.hb.pop("2014-01-02"))

        self.hb.pop("2014-01-01")
        self.assertRaises(KeyError, lambda: self.hb.pop("2014-01-01"))

    def test_success(self):
        self.assertIn("2014-01-01", self.hb)
        self.assertEqual(self.hb.pop("2014-01-01", None), "New Year's Day")
        self.assertNotIn("2014-01-01", self.hb)


class TestPopNamed(TestCase):
    def setUp(self):
        self.hb = CountryStub1()

    def test_exception(self):
        self.assertRaises(KeyError, lambda: self.hb.pop_named("New Year's Dayz"))

        self.assertIn("2014-01-01", self.hb)
        self.hb.pop_named("New Year's Day")
        self.assertRaises(KeyError, lambda: self.hb.pop_named("New Year's Day"))

    def test_single(self):
        self.assertIn("2014-01-01", self.hb)
        for dt in self.hb.pop_named("New Year's Day"):
            self.assertNotIn(dt, self.hb)

    def test_multiple(self):
        dt = date(2022, 2, 22)
        holiday_name_1 = "Holiday Name 1"
        holiday_name_2 = "Holiday Name 2"
        holiday_name_3 = "Holiday Name 3"
        combined_name = HOLIDAY_NAME_DELIMITER.join(
            (holiday_name_1, holiday_name_2, holiday_name_3)
        )
        self.hb[dt] = holiday_name_1
        self.hb[dt] = holiday_name_2
        self.hb[dt] = holiday_name_3
        self.assertEqual(self.hb[dt], combined_name)

        # Pop the entire date by multiple holidays exact name.
        self.hb.pop_named(combined_name)
        self.assertNotIn(dt, self.hb)

        # Pop only one holiday by a single name.
        self.hb[dt] = holiday_name_1
        self.hb[dt] = holiday_name_2
        self.hb[dt] = holiday_name_3

        # 3 holidays names.
        self.assertEqual(self.hb[dt], combined_name)

        self.hb.pop_named(holiday_name_1)
        # 2 holiday names.
        self.assertEqual(
            self.hb[dt], HOLIDAY_NAME_DELIMITER.join((holiday_name_2, holiday_name_3))
        )

        self.hb.pop_named(holiday_name_3)
        # 1 holiday name.
        self.assertEqual(self.hb[dt], holiday_name_2)

        self.hb.pop_named(holiday_name_2)
        # 0 holiday names.
        self.assertNotIn(dt, self.hb)

    def test_partial(self):
        self.assertIn("2014-01-01", self.hb)
        for dt in self.hb.pop_named("N"):
            self.assertNotIn(dt, self.hb)
        self.assertRaises(KeyError, lambda: self.hb.pop_named("New Year"))

    def test_contains(self):
        self.assertIn("2022-01-01", self.hb)
        removed_dates = self.hb.pop_named("Day", lookup="contains")
        self.assertEqual(len(removed_dates), 6)
        self.assertNotIn("2022-01-01", self.hb)
        self.assertNotIn("2022-06-19", self.hb)
        self.assertNotIn("2022-06-20", self.hb)
        self.assertNotIn("2022-07-04", self.hb)
        self.assertNotIn("2022-12-25", self.hb)
        self.assertNotIn("2022-12-26", self.hb)

    def test_icontains(self):
        self.assertIn("2022-01-01", self.hb)
        removed_dates = self.hb.pop_named("day", lookup="icontains")
        self.assertEqual(len(removed_dates), 6)
        self.assertNotIn("2022-01-01", self.hb)
        self.assertNotIn("2022-06-19", self.hb)
        self.assertNotIn("2022-06-20", self.hb)
        self.assertNotIn("2022-07-04", self.hb)
        self.assertNotIn("2022-12-25", self.hb)
        self.assertNotIn("2022-12-26", self.hb)

    def test_exact(self):
        self.assertIn("2022-01-01", self.hb)
        removed_dates = self.hb.pop_named("Independence Day", lookup="exact")
        self.assertEqual(len(removed_dates), 1)
        self.assertNotIn("2022-07-04", self.hb)
        self.assertIn("2022-06-19", self.hb)
        self.assertIn("2022-06-20", self.hb)

        hb = CountryStub1(years=2025)
        hb["2024-02-02"] = "Big Groundhog Day; Groundhog Day"
        removed_dates = hb.pop_named("Groundhog Day", lookup="exact")
        self.assertEqual(len(removed_dates), 1)
        self.assertEqual(hb["2024-02-02"], "Big Groundhog Day")

    def test_iexact(self):
        self.assertIn("2022-01-01", self.hb)
        removed_dates = self.hb.pop_named("independence day", lookup="iexact")
        self.assertEqual(len(removed_dates), 1)
        self.assertNotIn("2022-07-04", self.hb)
        self.assertIn("2022-06-19", self.hb)
        self.assertIn("2022-06-20", self.hb)

        hb = CountryStub1(years=2025)
        hb["2024-02-02"] = "Big Groundhog Day; Groundhog Day"
        removed_dates = hb.pop_named("Groundhog day", lookup="iexact")
        self.assertEqual(len(removed_dates), 1)
        self.assertEqual(hb["2024-02-02"], "Big Groundhog Day")

    def test_startswith(self):
        self.assertIn("2022-01-01", self.hb)
        removed_dates = self.hb.pop_named("Independence", lookup="startswith")
        self.assertEqual(len(removed_dates), 1)
        self.assertNotIn("2022-07-04", self.hb)
        self.assertIn("2022-06-19", self.hb)
        self.assertIn("2022-06-20", self.hb)

        removed_dates = self.hb.pop_named("Christmas", lookup="startswith")
        self.assertEqual(len(removed_dates), 2)
        self.assertNotIn("2022-12-25", self.hb)
        self.assertNotIn("2022-12-26", self.hb)

    def test_istartswith(self):
        self.assertIn("2022-01-01", self.hb)
        removed_dates = self.hb.pop_named("independence", lookup="istartswith")
        self.assertEqual(len(removed_dates), 1)
        self.assertNotIn("2022-07-04", self.hb)
        self.assertIn("2022-06-19", self.hb)
        self.assertIn("2022-06-20", self.hb)

        removed_dates = self.hb.pop_named("christmas", lookup="istartswith")
        self.assertEqual(len(removed_dates), 2)
        self.assertNotIn("2022-12-25", self.hb)
        self.assertNotIn("2022-12-26", self.hb)

    def test_istartswith_unicode_lowercase_expansion(self):
        dt = date(2026, 5, 1)
        for query in ("i", "i\u0307", "i\u0307ş", "İş"):
            for remaining in (None, "Other holiday"):
                with self.subTest(query=query, remaining=remaining):
                    hb = HolidayBase()
                    hb[dt] = "İşçi"
                    if remaining:
                        hb[dt] = remaining
                    self.assertEqual(hb.pop_named(query, lookup="istartswith"), [dt])
                    if remaining:
                        self.assertEqual(hb[dt], remaining)
                    else:
                        self.assertNotIn(dt, hb)

    def test_istartswith_contextual_lowercase(self):
        dt = date(2026, 5, 1)
        for name, query in (("ΟΣΑ", "ΟΣ"), ("İΣΑ", "İΣ")):
            with self.subTest(name=name, query=query):
                hb = HolidayBase()
                hb[dt] = name
                self.assertEqual(hb.pop_named(query, lookup="istartswith"), [dt])
                self.assertNotIn(dt, hb)

    def test_multiple_matching_names(self):
        dt = date(2026, 5, 1)
        for names, query in ((("İşçi", "İzin"), "i"), (("Holiday A", "Holiday B"), "h")):
            for remaining in (None, "Other holiday"):
                with self.subTest(names=names, remaining=remaining):
                    hb = HolidayBase()
                    for name in names:
                        hb[dt] = name
                    if remaining:
                        hb[dt] = remaining
                    self.assertEqual(hb.pop_named(query, lookup="istartswith"), [dt])
                    if remaining:
                        self.assertEqual(hb[dt], remaining)
                    else:
                        self.assertNotIn(dt, hb)


class TestRepr(TestCase):
    def test_base(self):
        self.assertEqual(repr(HolidayBase()), "holidays.HolidayBase()")

    def test_country(self):
        self.assertEqual(repr(CountryStub1()), "holidays.country_holidays('CS1')")
        self.assertEqual(
            repr(CountryStub1(subdiv="Subdiv 1")),
            "holidays.country_holidays('CS1', subdiv='Subdiv 1')",
        )
        self.assertEqual(
            repr(CountryStub1(language="de")), "holidays.country_holidays('CS1', language='de')"
        )
        self.assertEqual(
            repr(CountryStub1(categories=SCHOOL)),
            "holidays.country_holidays('CS1', categories=['school'])",
        )
        self.assertEqual(
            repr(CountryStub1(categories=(PUBLIC, SCHOOL))),
            "holidays.country_holidays('CS1', categories=['public', 'school'])",
        )
        self.assertEqual(
            repr(CountryStub1(language="de", subdiv="Subdiv 1")),
            "holidays.country_holidays('CS1', language='de', subdiv='Subdiv 1')",
        )
        self.assertEqual(
            repr(CountryStub1(categories=(PUBLIC, SCHOOL), language="de", subdiv="Subdiv 1")),
            "holidays.country_holidays('CS1', categories=['public', 'school'], "
            "language='de', subdiv='Subdiv 1')",
        )

    def test_market(self):
        self.assertEqual(repr(MarketStub1()), "holidays.financial_holidays('MS1')")
        self.assertEqual(
            repr(MarketStub1(language="de")), "holidays.financial_holidays('MS1', language='de')"
        )


class TestSerialization(TestCase):
    def setUp(self):
        self.hb = CountryStub1()

    def test_pickle(self):
        dt = "2020-01-01"
        self.assertIn(dt, self.hb)

        loaded_holidays = pickle.loads(pickle.dumps(self.hb))
        self.assertEqual(loaded_holidays, self.hb)
        self.assertIn(dt, self.hb)

    def test_pickle_localized_entity(self):
        for lang in ("uk", "en_US", None):
            ua = UA(language=lang)
            dt = "2021-01-01"
            self.assertIn(dt, self.hb)

            loaded_ua = pickle.loads(pickle.dumps(ua))
            self.assertEqual(loaded_ua, ua)
            self.assertIn(dt, loaded_ua)


class TestSpecialHolidays(TestCase):
    def setUp(self):
        self.hb = CountryStub1()

    def test_populate_special_holidays(self):
        self.assertSetEqual(self.hb.years, set())

        self.hb._populate(1111)
        self.assertSetEqual(self.hb.years, {1111})
        self.assertIn("1111-01-01", self.hb)
        self.assertIn("2222-02-02", self.hb)
        self.assertIn("3333-02-02", self.hb)
        self.assertSetEqual(self.hb.years, {1111, 2222, 3333})

    def test_composite_label(self):
        class CompositeLabelHolidays:
            special_public_holidays = {
                2024: (JAN, 2, ("%s (special)", "New Year's Day")),
            }

        class CountryStub(HolidayBase, StaticHolidays):
            country = "HB"

            def __init__(self, cls, *args, **kwargs):
                StaticHolidays.__init__(self, cls)
                super().__init__(*args, **kwargs)

        self.assertEqual(
            CountryStub(CompositeLabelHolidays, years=2024).get("2024-01-02"),
            "New Year's Day (special)",
        )

        # A composite label must be a `(fmt, inner)` pair.
        for label in (("%s (special)",), ("%s (special)", "New Year's Day", "Extra")):
            with self.subTest(label=label):
                CompositeLabelHolidays.special_public_holidays = {2024: (JAN, 2, label)}
                self.assertRaises(
                    ValueError, lambda: CountryStub(CompositeLabelHolidays, years=2024)
                )


class TestSpecialHolidaysMultiple(TestCase):
    def test_special_holidays(self):
        hb_parent = CountryStub6()
        hb_inherited = CountryStub7()
        self.assertNotIn("2023-02-01", hb_parent)
        self.assertNotIn("2024-10-01", hb_parent)
        self.assertIn("2023-02-01", hb_inherited)
        self.assertIn("2024-10-01", hb_inherited)

    def test_special_holidays_no_mutation(self):
        original = dict(EntityStubStaticHolidays.special_public_holidays)
        CountryStub7()
        self.assertEqual(EntityStubStaticHolidays.special_public_holidays, original)

    def test_special_holidays_merge(self):
        hb = CountryStub7()
        # Parent 2024 has 2 substituted entries; child adds one more and adds
        # Autumn Special Holiday.
        self.assertEqual(
            hb.special_public_holidays[2024],
            (
                (FEB, 19, FEB, 24),
                (OCT, 7, OCT, 12),
                (FEB, 12, FEB, 17),
                (OCT, 1, "Autumn Special Holiday"),
            ),
        )

    def test_working_days(self):
        hb_parent = CountryStub6()
        hb_inherited = CountryStub7()
        self.assertFalse(hb_parent.is_working_day("2024-02-17"))
        self.assertTrue(hb_parent.is_working_day("2024-02-24"))
        self.assertTrue(hb_inherited.is_working_day("2024-02-17"))
        self.assertTrue(hb_inherited.is_working_day("2024-02-24"))

    def test_special_holidays_removal(self):
        original_parent = dict(EntityStubStaticHolidays.special_public_holidays)
        original_child = dict(EntityFilteredStaticHolidays.special_public_holidays)
        hb_parent = CountryStub6()
        hb_filtered = CountryStub6(static_holidays_classes=(EntityFilteredStaticHolidays,))

        self.assertEqual(EntityStubStaticHolidays.special_public_holidays, original_parent)
        self.assertEqual(EntityFilteredStaticHolidays.special_public_holidays, original_child)

        self.assertIn(date(1991, JAN, 13), hb_parent.weekend_workdays)
        self.assertNotIn(date(1991, JAN, 13), hb_filtered.weekend_workdays)
        self.assertIn("1991-01-07", hb_filtered)
        self.assertNotIn("1991-01-08", hb_filtered)

        self.assertEqual(hb_parent["2222-02-02"], "Test holiday")
        self.assertEqual(hb_filtered["2222-02-02"], "Replaced Holiday")

        self.assertIn("3333-02-02", hb_parent)
        self.assertNotIn("3333-02-02", hb_filtered)
        self.assertNotIn(3333, hb_filtered.special_public_holidays)

        self.assertIn("2024-02-19", hb_parent)
        self.assertNotIn("2024-02-19", hb_filtered)
        self.assertEqual(hb_filtered["2024-10-07"], "From 12/10/2024")
        self.assertTrue(hb_parent.is_working_day("2024-02-24"))
        self.assertFalse(hb_filtered.is_working_day("2024-02-24"))

    def test_special_holidays_removal_in_first_source(self):
        class FirstSourceRemoval:
            special_school_holidays = {2023: (FEB, 1, "School Holiday")}
            special_public_holidays = {
                2023: ((FEB, 1, "Holiday"), (FEB, 1, None)),
            }

        sh = CountryStub8(FirstSourceRemoval)
        self.assertEqual(sh.special_public_holidays, {})
        self.assertEqual(sh.special_school_holidays, {2023: ((FEB, 1, "School Holiday"),)})

    def test_special_holidays_removal_cross_year_and_readd(self):
        class StubEntity(HolidayBase, StaticHolidays):
            country = "STE"

            def __init__(self, static_classes, *args, **kwargs) -> None:
                StaticHolidays.__init__(self, static_classes)
                super().__init__(*args, **kwargs)

        class ParentCrossYear:
            special_public_holidays = {2025: (JAN, 2, DEC, 28, 2024)}
            substituted_date_format = "%d/%m/%Y"
            substituted_label = "From %s"

        class RemoveAll:
            special_public_holidays = {2025: (JAN, 2, None)}

        class AddLater:
            special_public_holidays = {2025: (JAN, 2, "Re-added Holiday")}

        hb_parent = StubEntity(ParentCrossYear)
        self.assertIn(date(2024, DEC, 28), hb_parent.weekend_workdays)

        hb_empty = StubEntity((ParentCrossYear, RemoveAll))
        self.assertEqual(hb_empty.special_public_holidays, {})
        self.assertNotIn(date(2024, DEC, 28), hb_empty.weekend_workdays)
        self.assertNotIn("2025-01-02", hb_empty)

        hb_readded = StubEntity((ParentCrossYear, RemoveAll, AddLater))
        self.assertEqual(hb_readded["2025-01-02"], "Re-added Holiday")
        self.assertNotIn(date(2024, DEC, 28), hb_readded.weekend_workdays)

    def test_special_holidays_removal_resets_substituted(self):
        class Substituted:
            special_public_holidays = {2024: (FEB, 19, FEB, 24)}

        class RemoveSubstituted:
            special_public_holidays = {2024: (FEB, 19, None)}

        class StubEntity(HolidayBase, StaticHolidays):
            country = "STE"

            def __init__(self, *args, **kwargs) -> None:
                StaticHolidays.__init__(self, Substituted)
                self.substituted_before = self.has_substituted_holidays
                StaticHolidays.__init__(self, RemoveSubstituted)
                super().__init__(*args, **kwargs)

        # No `substituted_label` is required once the last substituted holiday is removed.
        hb = StubEntity(years=2024)
        self.assertTrue(hb.substituted_before)
        self.assertFalse(hb.has_substituted_holidays)
        self.assertNotIn("2024-02-19", hb)

    def test_special_holidays_class_level(self):
        class ClassLevelStatic(CountryStub8):
            special_public_holidays = {
                2023: (FEB, 1, "Class Holiday"),
                2024: (MAR, 1, "Another Class Holiday"),
            }

        class ExtraHolidays:
            special_public_holidays = {
                2023: (FEB, 2, "Extra Holiday"),
                2025: (APR, 1, "New Year Key Holiday"),
            }

        original = dict(ClassLevelStatic.special_public_holidays)

        # The provided classes are merged into a copy of the class-level dictionary.
        hb = ClassLevelStatic(ExtraHolidays, years=range(2023, 2026))
        self.assertEqual(
            hb.special_public_holidays,
            {
                2023: ((FEB, 1, "Class Holiday"), (FEB, 2, "Extra Holiday")),
                2024: (MAR, 1, "Another Class Holiday"),
                2025: ((APR, 1, "New Year Key Holiday"),),
            },
        )
        for dt in ("2023-02-01", "2023-02-02", "2024-03-01", "2025-04-01"):
            self.assertIn(dt, hb)

        self.assertEqual(ClassLevelStatic.special_public_holidays, original)

    def test_special_holidays_multiple_init(self):
        class ParentStaticHolidays:
            special_public_holidays = {
                2024: (MAR, 4, "Holiday 1"),
                2025: (JAN, 2, DEC, 28, 2024),
            }
            substituted_date_format = "%d/%m/%Y"
            substituted_label = "From %s"

        class ChildStaticHolidays:
            special_public_holidays = {2024: (MAR, 6, "Holiday 2")}

        class ChildRemovalStaticHolidays:
            special_public_holidays = {2024: (MAR, 4, None)}

        class Parent(HolidayBase, StaticHolidays):
            country = "STP"

            def __init__(self, *args, **kwargs) -> None:
                StaticHolidays.__init__(self, ParentStaticHolidays)
                super().__init__(*args, **kwargs)

        class Child(Parent):
            static_holidays_class = ChildStaticHolidays

            def __init__(self, *args, **kwargs) -> None:
                StaticHolidays.__init__(self, self.static_holidays_class)
                super().__init__(*args, **kwargs)

        class ChildRemoval(Child):
            static_holidays_class = ChildRemovalStaticHolidays

        # The classes are merged in the calls order.
        hb = Child(years=2024)
        self.assertEqual(
            hb.special_public_holidays,
            {
                2024: ((MAR, 6, "Holiday 2"), (MAR, 4, "Holiday 1")),
                2025: ((JAN, 2, DEC, 28, 2024),),
            },
        )
        self.assertEqual(hb.weekend_workdays, {date(2024, DEC, 28)})

        # So a removal entry doesn't affect the classes provided by the later calls.
        with self.assertWarnsRegex(
            UserWarning, r"ChildRemovalStaticHolidays\.special_public_holidays\[2024\]"
        ):
            hb = ChildRemoval(years=2024)
        self.assertIn("2024-03-04", hb)

    def test_special_holidays_removal_child_entity(self):
        # A child entity excludes a special holiday of its parent.
        class ChildStaticHolidays:
            special_public_holidays = {2023: (MAY, 29, None)}

        class Child(LV):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, static_holidays_classes=(ChildStaticHolidays,), **kwargs)

        parent = LV(years=2023)
        child = Child(years=2023)

        self.assertIn("2023-05-29", parent)
        self.assertNotIn("2023-05-29", child)
        # Other holidays are left in place, including special ones.
        self.assertEqual(
            {dt: name for dt, name in parent.items() if dt != date(2023, MAY, 29)}, dict(child)
        )
        self.assertIn("2023-07-10", child)

    def test_special_holidays_removal_by_name(self):
        class StubEntity(HolidayBase, StaticHolidays):
            country = "STE"

            def __init__(self, static_classes, *args, **kwargs) -> None:
                StaticHolidays.__init__(self, static_classes)
                super().__init__(*args, **kwargs)

        class Parent:
            special_public_holidays = {
                2024: (
                    (MAR, 4, "Holiday 1"),
                    (MAR, 4, "Holiday 2"),
                    (MAR, 5, "Holiday 3"),
                    (MAR, 6, MAR, 9),
                    (MAR, 6, "Holiday 4"),
                ),
            }
            substituted_date_format = "%d/%m/%Y"
            substituted_label = "From %s"

        class RemoveOne:
            special_public_holidays = {2024: (MAR, 4, None, "Holiday 1")}

        class RemoveSeveral:
            special_public_holidays = {
                2024: (
                    (MAR, 4, None, "Holiday 2"),
                    (MAR, 5, None, "Holiday 3"),
                    (MAR, 6, None, "Holiday 4"),
                ),
            }

        original = dict(Parent.special_public_holidays)

        # Only the named entry is removed.
        hb = StubEntity((Parent, RemoveOne), years=2024)
        self.assertEqual(
            hb.special_public_holidays,
            {
                2024: (
                    (MAR, 4, "Holiday 2"),
                    (MAR, 5, "Holiday 3"),
                    (MAR, 6, MAR, 9),
                    (MAR, 6, "Holiday 4"),
                ),
            },
        )
        self.assertEqual(hb["2024-03-04"], "Holiday 2")
        self.assertEqual(Parent.special_public_holidays, original)

        # Substituted holidays on the same date are left in place.
        hb = StubEntity((Parent, RemoveOne, RemoveSeveral), years=2024)
        self.assertEqual(hb.special_public_holidays, {2024: ((MAR, 6, MAR, 9),)})
        self.assertNotIn("2024-03-04", hb)
        self.assertNotIn("2024-03-05", hb)
        self.assertEqual(hb["2024-03-06"], "From 09/03/2024")
        self.assertTrue(hb.is_working_day("2024-03-09"))

    def test_special_holidays_removal_unmatched(self):
        class Parent:
            special_public_holidays = {2024: (FEB, 19, "Holiday")}
            special_public_holidays_observed = {2024: (FEB, 20, "Holiday")}

        class WrongDate:
            special_public_holidays = {2024: (FEB, 18, None)}

        class WrongYear:
            special_public_holidays = {2023: (FEB, 19, None)}

        class WrongDictionary:
            special_public_holidays = {2024: (FEB, 20, None)}

        class RemovedTwice:
            special_public_holidays = {2024: ((FEB, 19, None), (FEB, 19, None))}

        class WrongName:
            special_public_holidays = {2024: (FEB, 19, None, "Another Holiday")}

        for removal_cls, entry in (
            (WrongDate, r"\[2024\]: removal entry \(2, 18, None\)"),
            (WrongYear, r"\[2023\]: removal entry \(2, 19, None\)"),
            (WrongDictionary, r"\[2024\]: removal entry \(2, 20, None\)"),
            (RemovedTwice, r"\[2024\]: removal entry \(2, 19, None\)"),
            (WrongName, r"\[2024\]: removal entry \(2, 19, None, 'Another Holiday'\)"),
        ):
            with (
                self.subTest(removal_cls=removal_cls.__name__),
                self.assertWarnsRegex(
                    UserWarning,
                    rf"{removal_cls.__name__}\.special_public_holidays{entry} does not match",
                ),
            ):
                hb = CountryStub8((Parent, removal_cls))
            # The other dictionary is left intact.
            self.assertEqual(hb.special_public_holidays_observed, {2024: ((FEB, 20, "Holiday"),)})

        # A removal affects only entries merged before it.
        with self.assertWarnsRegex(UserWarning, r"WrongDate\.special_public_holidays\[2024\]"):
            CountryStub8((WrongDate, Parent))


class TestStandardMethods(TestCase):
    def setUp(self):
        self.hb = CountryStub1()

    def test_append(self):
        self.hb.append([date(2015, 4, 1), "2015-04-03"])
        self.hb.append(date(2015, 4, 6))
        self.hb.append("2015-04-07")

        for dt in (
            "2015-01-01",
            "2015-04-01",
            "2015-04-03",
            "2015-04-06",
            "2015-04-07",
            "2015-12-25",
        ):
            self.assertIn(dt, self.hb)

        for dt in (
            "2015-04-04",
            "2015-04-05",
            "2015-04-02",
        ):
            self.assertNotIn(dt, self.hb)

    def test_bool(self):
        self.assertFalse(self.hb)
        self.assertEqual(bool(self.hb), False)
        self.assertEqual(len(self.hb), 0)

        self.assertIn("2014-01-01", self.hb)
        self.assertTrue(self.hb)
        self.assertEqual(bool(self.hb), True)
        self.assertNotEqual(len(self.hb), 0)

    def test_contains(self):
        self.assertIn("2014-01-01", self.hb)
        self.assertNotIn("2014-01-03", self.hb)

    def test_copy(self):
        hb = CountryStub1()
        self.assertEqual(hb, hb.copy())

        hb_fr = CountryStub1(language="fr")
        hb_xx = CountryStub1(language="xx")
        self.assertNotEqual(hb, hb_fr)
        self.assertNotEqual(hb.copy(), hb_fr.copy())

        self.assertNotEqual(hb, hb_xx)
        self.assertNotEqual(hb.copy(), hb_xx.copy())

    def test_get(self):
        self.assertEqual(self.hb.get("2014-01-01"), "New Year's Day")
        self.assertIsNone(self.hb.get("2014-01-03"))
        self.assertFalse(self.hb.get("2014-01-03", False))
        self.assertTrue(self.hb.get("2014-01-03", True))

    def test_getattr(self):
        self.hb._populate(2023)

        name = "Test"
        self.assertEqual(self.hb._add_holiday_3rd_mon_of_jun(name), date(2023, 6, 19))
        self.assertEqual(self.hb._add_holiday_4th_fri_of_aug(name), date(2023, 8, 25))
        self.assertEqual(self.hb._add_holiday_1st_wed_of_aug(name), date(2023, 8, 2))
        self.assertEqual(self.hb._add_holiday_1st_mon_before_may_24(name), date(2023, 5, 22))
        self.assertEqual(self.hb._add_holiday_1st_sun_from_aug_31(name), date(2023, 9, 3))

        h_chr = CountryStub5()
        h_chr._populate(2023)
        self.assertEqual(h_chr._add_holiday_8_days_past_easter(name), date(2023, 4, 17))
        self.assertEqual(h_chr._add_holiday_5_days_prior_easter(name), date(2023, 4, 4))

        self.assertRaises(ValueError, lambda: self.hb._add_holiday_5th_fri_of_aug(name))
        self.assertRaises(AttributeError, lambda: self.hb._add_holiday_4th_nam_of_aug(name))
        self.assertRaises(AttributeError, lambda: self.hb._add_holiday_nam_12(name))
        self.assertRaises(AttributeError, lambda: self.hb._add_holiday_1st_fri_before_nam_29(name))
        self.assertRaises(AttributeError, lambda: self.hb._add_holiday_1st_fri_random_jan_29(name))
        self.assertRaises(AttributeError, lambda: h_chr._add_holiday_18_days_past_eastr(name))

        self.assertRaises(AttributeError, lambda: self.hb._add_holiday_fe_15(name))
        self.assertRaises(AttributeError, lambda: self.hb._add_holiday_2_may_15(name))
        self.assertRaises(AttributeError, lambda: self.hb._add_holiday_3th_su_of_aug(name))
        self.assertRaises(
            AttributeError, lambda: self.hb._add_holiday_2_days_past_1st_sat_of_ap(name)
        )
        self.assertRaises(AttributeError, lambda: self.hb._add_holiday_1st_sat_from_fe_10(name))

    def test_getitem(self):
        self.assertEqual(self.hb["2014-01-01"], "New Year's Day")
        self.assertEqual(self.hb.get("2014-01-01"), "New Year's Day")
        self.assertIsNone(self.hb.get("2014-01-03"))
        self.assertRaises(KeyError, lambda: self.hb["2014-01-03"])

        self.assertListEqual(self.hb["2013-12-31":"2014-01-02"], [date(2014, 1, 1)])
        self.assertListEqual(
            self.hb["2013-12-24":"2014-01-02"], [date(2013, 12, 25), date(2014, 1, 1)]
        )
        self.assertListEqual(self.hb["2013-12-25":"2014-01-02":3], [date(2013, 12, 25)])
        self.assertListEqual(
            self.hb["2013-12-25":"2014-01-02":7], [date(2013, 12, 25), date(2014, 1, 1)]
        )
        self.assertListEqual(self.hb["2014-01-02":"2013-12-30"], [date(2014, 1, 1)])
        self.assertListEqual(self.hb["2014-01-02":"2013-12-25"], [date(2014, 1, 1)])
        self.assertListEqual(
            self.hb["2014-01-02":"2013-12-24"], [date(2014, 1, 1), date(2013, 12, 25)]
        )
        self.assertListEqual(self.hb["2014-01-01":"2013-12-24":3], [date(2014, 1, 1)])
        self.assertListEqual(
            self.hb["2014-01-01":"2013-12-24":7], [date(2014, 1, 1), date(2013, 12, 25)]
        )
        self.assertListEqual(self.hb["2013-12-31":"2014-01-02":-3], [])
        self.assertListEqual(
            self.hb["2014-01-01" : "2013-12-24" : timedelta(days=3)],
            [date(2014, 1, 1)],
        )
        self.assertListEqual(
            self.hb["2014-01-01" : "2013-12-24" : timedelta(days=7)],
            [date(2014, 1, 1), date(2013, 12, 25)],
        )
        self.assertListEqual(self.hb["2013-12-31" : "2014-01-02" : timedelta(days=3)], [])

        self.assertRaises(ValueError, lambda: self.hb["2014-01-01":])
        self.assertRaises(ValueError, lambda: self.hb[:"2014-01-01"])
        self.assertRaises(TypeError, lambda: self.hb["2014-01-01":"2014-01-02":""])
        self.assertRaises(ValueError, lambda: self.hb["2014-01-01":"2014-01-02":0])
        self.assertRaises(
            ValueError, lambda: self.hb["2014-01-01" : "2014-01-02" : timedelta(hours=12)]
        )

        hb_1 = CountryStub1(years=(2013, 2015), expand=False)
        self.assertListEqual(
            hb_1["2013-12-24":"2015-01-02"],
            [
                date(2013, 12, 25),
                date(2015, 1, 1),
            ],
        )
        hb_2 = CountryStub1(years=(2013, 2015))
        self.assertListEqual(
            hb_2["2013-12-24":"2015-01-02"],
            [
                date(2013, 12, 25),
                date(2014, 1, 1),
                date(2014, 6, 19),
                date(2014, 7, 4),
                date(2014, 11, 27),
                date(2014, 12, 25),
                date(2015, 1, 1),
            ],
        )

    def test_getitem_timestamp_zero(self):
        hb = CountryStub3()
        hb["1970-01-01"] = "First Day"
        hb["1970-01-02"] = "Second Day"
        for zero in (0, 0.0):
            with self.subTest(timestamp=repr(zero)):
                self.assertListEqual(hb[zero:86400], [date(1970, 1, 1)])
                self.assertListEqual(hb[zero:172800], [date(1970, 1, 1), date(1970, 1, 2)])
                self.assertListEqual(hb[86400:zero], [date(1970, 1, 2)])
                self.assertListEqual(hb[zero:zero], [])

    def test_ior(self):
        class KeysOnlyMapping:
            def keys(self):
                return ("2026-03-02",)

            def __getitem__(self, key):
                return "Custom Holiday"

        new_year = date(2026, 1, 1)
        custom_day = date(2026, 3, 2)

        for key in (custom_day, datetime(2026, 3, 2, 12), "2026-03-02", 1772409600):
            for other in ({key: "Custom Holiday"}, [(key, "Custom Holiday")]):
                with self.subTest(other=other):
                    hb = original = CountryStub1(years=2026)
                    hb |= other
                    self.assertIs(hb, original)
                    self.assertEqual(hb[custom_day], "Custom Holiday")

        for hb in (CountryStub1(), CountryStub1(years=2026)):
            hb |= {new_year: "Custom Holiday"}
            self.assertEqual(hb[new_year], "Custom Holiday; New Year's Day")

        hb = CountryStub1(years=2026)
        hb |= [(custom_day, "Custom Holiday"), ("2026-03-02", "Another Custom Holiday")]
        hb |= [(custom_day, "Custom Holiday 2"), (custom_day, "Custom Holiday 3")]
        self.assertEqual(
            hb.get_list(custom_day),
            ["Another Custom Holiday", "Custom Holiday", "Custom Holiday 2", "Custom Holiday 3"],
        )

        hb = CountryStub1(years=2026)
        hb |= KeysOnlyMapping()
        self.assertEqual(hb[custom_day], "Custom Holiday")

        hb = CountryStub1(years=2026)
        hb |= CountryStub1(years=2027)
        self.assertIn(new_year, hb)
        self.assertIn(date(2027, 1, 1), hb)
        self.assertEqual(hb.years, {2026, 2027})

        with self.assertRaises(TypeError):
            hb |= 1

    def test_radd(self):
        self.assertRaises(TypeError, lambda: 1 + CountryStub1())

    def test_setdefault(self):
        day = date(2026, 1, 1)

        hb = CountryStub1()
        self.assertEqual(hb.setdefault(day, "Fallback"), "New Year's Day")
        self.assertEqual(hb[day], "New Year's Day")
        self.assertEqual(hb.setdefault("2026-01-01", "Fallback"), "New Year's Day")

        hb = CountryStub1(years=2026)
        self.assertEqual(hb.setdefault(day, "Fallback"), "New Year's Day")
        self.assertEqual(hb[day], "New Year's Day")

        self.assertEqual(hb.setdefault("2026-01-02", "Custom"), "Custom")
        self.assertEqual(hb[date(2026, 1, 2)], "Custom")

        self.assertIsNone(hb.setdefault("2026-01-03"))
        self.assertIsNone(hb.setdefault("2026-01-03", None))
        self.assertNotIn(date(2026, 1, 3), hb)
        self.assertEqual(hb.setdefault(day), "New Year's Day")

        hb = CountryStub1(expand=False)
        self.assertEqual(hb.setdefault(day, "Fallback"), "Fallback")
        self.assertEqual(hb.years, set())

    def test_setitem(self):
        self.assertEqual(len(self.hb), 0)
        self.hb["2014-01-03"] = "Custom Holiday"
        self.assertGreater(len(self.hb), 0)
        self.assertIn("2014-01-03", self.hb)
        self.assertEqual(self.hb["2014-01-03"], "Custom Holiday")

        self.hb["2014-01-04"] = "Custom Holiday"
        self.hb["2014-01-04"] = "Custom Holiday; Another Custom Holiday"
        self.assertEqual(self.hb["2014-01-04"], "Another Custom Holiday; Custom Holiday")

    def test_update(self):
        self.hb.update(
            {
                "2015-01-10": "Custom Holiday",
                "2015-01-11": "Custom Holiday",
            }
        )
        self.assertIn("2015-01-10", self.hb)
        self.assertIn("2015-01-11", self.hb)
        self.assertEqual(self.hb["2015-01-10"], "Custom Holiday")
        self.assertEqual(self.hb["2015-01-11"], "Custom Holiday")

        self.hb.update(
            {
                date(2015, 1, 10): "New Holiday",
                date(2015, 1, 11): "New Holiday",
            }
        )
        self.assertIn(date(2015, 1, 10), self.hb)
        self.assertIn(date(2015, 1, 11), self.hb)
        self.assertEqual(self.hb["2015-01-10"], "Custom Holiday; New Holiday")
        self.assertEqual(self.hb["2015-01-11"], "Custom Holiday; New Holiday")


class TestStr(TestCase):
    def test_country(self):
        hb = CountryStub1()

        self.assertEqual(
            str(hb),
            "{'country': CS1, 'expand': True, 'language': None, "
            "'market': None, 'observed': True, 'subdiv': None, "
            "'years': set()}",
        )

        hb._populate(2013)
        self.assertEqual(
            str(hb),
            '{datetime.date(2013, 1, 1): "New Year\'s Day", '
            "datetime.date(2013, 6, 19): 'Juneteenth National Independence Day', "
            "datetime.date(2013, 7, 4): 'Independence Day', "
            "datetime.date(2013, 11, 28): 'Thanksgiving', "
            "datetime.date(2013, 12, 25): 'Christmas Day'}",
        )

    def test_market(self):
        self.assertEqual(
            str(MarketStub1()),
            "{'country': None, 'expand': True, 'language': None, "
            "'market': MS1, 'observed': True, 'subdiv': None, "
            "'years': set()}",
        )


class TestSubstitutedHolidays(TestCase):
    class CountryStub(CountryStub2, StaticHolidays):
        country = "HB"

        def __init__(self, cls, *args, **kwargs) -> None:
            StaticHolidays.__init__(self, cls)
            super().__init__(*args, **kwargs)

    def test_populate_substituted_holidays(self):
        hb = CountryStub1()
        self.assertTrue(hb.has_special_holidays)
        self.assertTrue(hb.has_substituted_holidays)

        hb._populate(1991)
        self.assertIn("1991-01-07", hb)
        self.assertIn("1991-01-08", hb)
        self.assertIn("12/01/1991", hb["1991-01-07"])
        self.assertIn("13/01/1991", hb["1991-01-08"])

    def test_no_substituted_date_format(self):
        class SubstitutedHolidays:
            special_public_holidays = {
                1991: (
                    (JAN, 12, JAN, 7),
                    (1991, JAN, 13, JAN, 8),
                ),
            }
            substituted_label = "From %s"

        self.assertRaises(ValueError, lambda: self.CountryStub(SubstitutedHolidays))

    def test_no_substituted_holidays(self):
        class EmptySubstitutedHolidays:
            special_public_holidays = {}
            substituted_date_format = "%d/%m/%Y"
            substituted_label = "From %s"

        class NoSubstitutedHolidays:
            substituted_date_format = "%d/%m/%Y"
            substituted_label = "From %s"

        for cls in (EmptySubstitutedHolidays, NoSubstitutedHolidays):
            hb = self.CountryStub(cls=cls)
            self.assertFalse(hb.has_special_holidays)
            self.assertFalse(hb.has_substituted_holidays)

            hb._populate(1991)
            self.assertNotIn("1991-01-07", hb)
            self.assertNotIn("1991-01-08", hb)

    def test_no_substituted_label(self):
        class SubstitutedHolidays:
            special_public_holidays = {
                1991: (
                    (JAN, 7, JAN, 12),
                    (JAN, 8, JAN, 13, 1991),
                ),
            }
            substituted_date_format = "%d/%m/%Y"

        self.assertRaises(ValueError, lambda: self.CountryStub(SubstitutedHolidays))


class TestThreadSafety(TestCase):
    class BlockingEntityStub(HolidayBase):
        def __init__(self):
            self.blocking_year = None
            self.paused = Event()
            self.resume = Event()
            super().__init__()

        def _populate_public_holidays(self):
            self._add_holiday_jan_1("New Year's Day")
            if self._year == self.blocking_year:
                self.paused.set()
                self.resume.wait()
            self._add_holiday_dec_25("Christmas Day")

    class LockStub:
        """Reentrant lock that reports when a thread has to wait for it."""

        def __init__(self):
            self.contended = Event()
            self.lock = RLock()

        def __enter__(self):
            if not self.lock.acquire(blocking=False):
                self.contended.set()
                self.lock.acquire()

        def __exit__(self, *args):
            self.lock.release()

    def setUp(self):
        self.hb = self.BlockingEntityStub()
        self.lock = self.hb._populate_lock = self.LockStub()

    def run_concurrently(self, populate, target):
        self.hb.blocking_year = 2000
        with ThreadPoolExecutor(max_workers=2) as executor:
            populating = executor.submit(populate)
            try:
                self.assertTrue(self.hb.paused.wait(timeout=10))
                years = set(self.hb.years)
                waiting = executor.submit(target)
                self.assertTrue(self.lock.contended.wait(timeout=10))
                self.assertFalse(waiting.done())
                self.assertEqual(self.hb.years, years)
            finally:
                self.hb.resume.set()
            populating.result()
            return waiting.result()

    def assertYearsPopulated(self, *years):  # noqa: N802
        self.assertEqual(
            sorted(self.hb),
            [dt for year in years for dt in (date(year, 1, 1), date(year, 12, 25))],
        )

    def test_get_closest_holiday_during_population(self):
        self.run_concurrently(
            lambda: self.hb.get_closest_holiday("1999-12-31"), lambda: self.hb.get("2001-01-01")
        )

        self.assertYearsPopulated(1999, 2000, 2001)

    def test_holiday_sum_during_population(self):
        holiday_sum = self.hb + HolidayBase()
        self.run_concurrently(
            lambda: holiday_sum.get("2000-01-01"), lambda: self.hb.get("2001-01-01")
        )

        self.assertYearsPopulated(2000, 2001)

    def test_lookup_during_population(self):
        is_holiday = self.run_concurrently(
            lambda: self.hb.get("2000-01-01"), lambda: "2000-12-25" in self.hb
        )

        self.assertTrue(is_holiday)

    def test_pop_during_population(self):
        name = self.run_concurrently(
            lambda: self.hb.get("2000-01-01"), lambda: self.hb.pop("2000-12-25", None)
        )

        self.assertEqual(name, "Christmas Day")
        self.assertNotIn("2000-12-25", self.hb)

    def test_populate_during_population(self):
        self.run_concurrently(lambda: self.hb.get("2000-01-01"), lambda: self.hb.get("2001-01-01"))

        self.assertYearsPopulated(2000, 2001)

    def test_set_observed_during_population(self):
        self.hb.get("2000-01-01")
        self.run_concurrently(
            lambda: setattr(self.hb, "observed", False), lambda: self.hb.get("2001-01-01")
        )

        self.assertYearsPopulated(2000, 2001)

    def test_set_years_during_population(self):
        self.run_concurrently(
            lambda: self.hb.get("2000-01-01"), lambda: setattr(self.hb, "years", 2001)
        )

        self.assertYearsPopulated(2001)

    def test_setdefault_during_population(self):
        name = self.run_concurrently(
            lambda: self.hb.get("2000-01-01"),
            lambda: self.hb.setdefault("2000-12-25", "Custom Holiday"),
        )

        self.assertEqual(name, "Christmas Day")

    def test_slice_during_population(self):
        self.run_concurrently(
            lambda: self.hb["1999-12-31":"2001-01-01"], lambda: self.hb.get("2002-01-01")
        )

        self.assertYearsPopulated(1999, 2000, 2001, 2002)

    def test_update_operator_during_population(self):
        def update():
            self.hb |= {"2000-12-25": "Custom Holiday"}

        self.run_concurrently(lambda: self.hb.get("2000-01-01"), update)

        self.assertEqual(self.hb["2000-12-25"], "Christmas Day; Custom Holiday")


class TestWorkdays(TestCase):
    def setUp(self):
        self.hb = CountryStub6(years=2024)

    def test_is_working_day(self):
        self.assertTrue(self.hb.is_working_day("2024-02-12"))
        self.assertFalse(self.hb.is_working_day("2024-02-17"))
        self.assertFalse(self.hb.is_working_day("2024-02-19"))
        self.assertTrue(self.hb.is_working_day("2024-02-24"))

        self.assertTrue(self.hb.is_working_day("2024-04-30"))
        self.assertFalse(self.hb.is_working_day("2024-05-01"))
        self.assertFalse(self.hb.is_working_day("2024-05-02"))
        self.assertTrue(self.hb.is_working_day("2024-05-03"))

        self.assertFalse(self.hb.is_working_day("2024-10-07"))  # substituted from Oct 12 (SAT).
        self.assertFalse(self.hb.is_working_day("2024-10-12"))  # Columbus Day holiday.

    def test_get_nth_working_day(self):
        self.assertEqual(self.hb.get_nth_working_day("2024-01-04", 0), date(2024, 1, 4))
        self.assertEqual(self.hb.get_nth_working_day("2024-01-04", +1), date(2024, 1, 5))
        self.assertEqual(self.hb.get_nth_working_day("2024-01-04", +3), date(2024, 1, 9))
        self.assertEqual(self.hb.get_nth_working_day("2024-01-06", +1), date(2024, 1, 8))
        self.assertEqual(self.hb.get_nth_working_day("2024-01-26", -10), date(2024, 1, 12))
        self.assertEqual(self.hb.get_nth_working_day("2024-01-21", -1), date(2024, 1, 19))

        self.assertEqual(self.hb.get_nth_working_day("2024-02-15", +4), date(2024, 2, 22))
        self.assertEqual(self.hb.get_nth_working_day("2024-02-15", +5), date(2024, 2, 23))
        self.assertEqual(self.hb.get_nth_working_day("2024-02-15", +6), date(2024, 2, 24))
        self.assertEqual(self.hb.get_nth_working_day("2024-02-15", +7), date(2024, 2, 26))
        self.assertEqual(self.hb.get_nth_working_day("2024-02-26", -7), date(2024, 2, 15))
        self.assertEqual(self.hb.get_nth_working_day("2024-02-25", -7), date(2024, 2, 15))

        self.assertEqual(self.hb.get_nth_working_day("2024-04-29", +1), date(2024, 4, 30))
        self.assertEqual(self.hb.get_nth_working_day("2024-04-29", +2), date(2024, 5, 3))
        self.assertEqual(self.hb.get_nth_working_day("2024-04-29", +3), date(2024, 5, 6))
        self.assertEqual(self.hb.get_nth_working_day("2024-04-29", +4), date(2024, 5, 7))
        self.assertEqual(self.hb.get_nth_working_day("2024-05-10", -10), date(2024, 4, 24))
        self.assertEqual(self.hb.get_nth_working_day("2024-05-10", -7), date(2024, 4, 29))
        self.assertEqual(self.hb.get_nth_working_day("2024-05-10", -5), date(2024, 5, 3))

        self.assertEqual(self.hb.get_nth_working_day("2024-07-27", 0), date(2024, 7, 29))
        self.assertEqual(self.hb.get_nth_working_day("2024-07-27", 1), date(2024, 7, 29))
        self.assertEqual(self.hb.get_nth_working_day("2024-07-29", 0), date(2024, 7, 29))

    def test_get_working_days_count(self):
        self.assertEqual(self.hb.get_working_days_count("2024-01-03", "2024-01-23"), 15)
        self.assertEqual(self.hb.get_working_days_count("2024-01-23", "2024-01-03"), 15)
        self.assertEqual(self.hb.get_working_days_count("2024-01-06", "2024-01-07"), 0)
        self.assertEqual(self.hb.get_working_days_count("2024-01-16", "2024-01-16"), 1)

        self.assertEqual(self.hb.get_working_days_count("2024-02-08", "2024-02-15"), 6)
        self.assertEqual(self.hb.get_working_days_count("2024-02-15", "2024-02-22"), 5)
        self.assertEqual(self.hb.get_working_days_count("2024-02-22", "2024-02-29"), 7)

        self.assertEqual(self.hb.get_working_days_count("2024-04-29", "2024-05-03"), 3)
        self.assertEqual(self.hb.get_working_days_count("2024-04-29", "2024-05-04"), 3)
        self.assertEqual(self.hb.get_working_days_count("2024-04-29", "2024-05-05"), 3)
        self.assertEqual(self.hb.get_working_days_count("2024-04-29", "2024-05-06"), 4)


class TestClosestHoliday(TestCase):
    def setUp(self):
        self.current_year = datetime.now().year
        self.next_year = self.current_year + 1
        self.previous_year = self.current_year - 1
        self.hb = CountryStub3(years=self.current_year)
        self.next_labor_day_year = (
            self.current_year
            if datetime.now().date() <= self.hb.get_named("Custom May 1st Holiday")[0]
            else self.next_year
        )
        self.previous_labor_day_year = (
            self.current_year
            if datetime.now().date() >= self.hb.get_named("Custom May 2nd Holiday")[0]
            else self.previous_year
        )

    def test_get_closest_holiday_forward(self):
        self.assertEqual(
            self.hb.get_closest_holiday(f"{self.current_year}-01-01"),
            (date(self.current_year, 5, 1), "Custom May 1st Holiday"),
        )
        self.assertEqual(
            self.hb.get_closest_holiday(f"{self.current_year}-04-30"),
            (date(self.current_year, 5, 1), "Custom May 1st Holiday"),
        )
        self.assertEqual(
            self.hb.get_closest_holiday(f"{self.current_year}-05-01"),
            (date(self.current_year, 5, 2), "Custom May 2nd Holiday"),
        )
        self.assertEqual(
            self.hb.get_closest_holiday(f"{self.current_year}-05-02"),
            (date(self.next_year, 5, 1), "Custom May 1st Holiday"),
        )
        self.assertEqual(
            self.hb.get_closest_holiday(f"{self.next_year}-01-01"),
            (date(self.next_year, 5, 1), "Custom May 1st Holiday"),
        )

        self.assertIn(
            self.hb.get_closest_holiday(),
            [
                (date(self.next_labor_day_year, 5, 1), "Custom May 1st Holiday"),
                (date(self.next_labor_day_year, 5, 2), "Custom May 2nd Holiday"),
            ],
        )

    def test_get_closest_holiday_backward(self):
        self.assertEqual(
            self.hb.get_closest_holiday(f"{self.current_year}-12-31", direction="backward"),
            (date(self.current_year, 5, 2), "Custom May 2nd Holiday"),
        )
        self.assertEqual(
            self.hb.get_closest_holiday(f"{self.current_year}-05-02", direction="backward"),
            (date(self.current_year, 5, 1), "Custom May 1st Holiday"),
        )
        self.assertEqual(
            self.hb.get_closest_holiday(f"{self.current_year}-04-30", direction="backward"),
            (date(self.previous_year, 5, 2), "Custom May 2nd Holiday"),
        )
        self.assertEqual(
            self.hb.get_closest_holiday(f"{self.previous_year}-12-31", direction="backward"),
            (date(self.previous_year, 5, 2), "Custom May 2nd Holiday"),
        )

        self.assertIn(
            self.hb.get_closest_holiday(direction="backward"),
            [
                (date(self.previous_labor_day_year, 5, 2), "Custom May 2nd Holiday"),
                (date(self.current_year, 5, 1), "Custom May 1st Holiday"),
            ],
        )

    def test_get_closest_holiday_timestamp_zero(self):
        us = US(years=1970)
        next_holiday = (date(1970, 2, 22), "Washington's Birthday")
        prev_holiday = (date(1969, 12, 25), "Christmas Day")
        self.assertEqual(us.get_closest_holiday(0), next_holiday)
        self.assertEqual(us.get_closest_holiday(0.0), next_holiday)
        self.assertEqual(us.get_closest_holiday(0, direction="backward"), prev_holiday)
        self.assertEqual(us.get_closest_holiday(0.0, direction="backward"), prev_holiday)

    def test_get_closest_holiday_corner_cases(self):
        us = US()
        # check for date before start of calendar
        self.assertIsNone(us.get_closest_holiday("1777-01-01", direction="backward"))

        # check for date after end of calendar
        self.assertIsNone(us.get_closest_holiday("2100-12-31"))

    def test_get_closest_holiday_after_empty_year(self):
        ua = UA(years=2025)
        # check for date if a year has no holidays
        ua._add_holiday_jan_1("Custom holiday")
        self.assertEqual(
            ua.get_closest_holiday("2022-03-08"), (date(2025, 1, 1), "Custom holiday")
        )

    def test_get_closest_holiday_unsorted_calendars(self):
        us_calendar = US(years=2024)

        self.assertEqual(
            us_calendar.get_closest_holiday(date(2024, 2, 1)),
            (date(2024, 2, 19), "Washington's Birthday"),
        )

        # check for date before start of calendar
        self.assertEqual(
            us_calendar.get_closest_holiday(date(2024, 2, 1), direction="backward"),
            (date(2024, 1, 15), "Martin Luther King Jr. Day"),
        )

    def test_get_closest_holiday_updates_years(self):
        us = US(years=2024)
        self.assertEqual(us.years, {2024})

        us.get_closest_holiday(date(2024, 12, 31), "forward")
        self.assertIn(2025, us.years)

        us_2 = US(years=2024)
        self.assertEqual(us_2.years, {2024})

        us_2.get_closest_holiday(date(2024, 1, 1), "backward")
        self.assertIn(2023, us_2.years)

    def test_get_closest_holiday_expand_false_keeps_state(self):
        us = US(years=2024, expand=False)
        keys_before = set(us.keys())

        self.assertIsNone(us.get_closest_holiday(date(2024, 12, 31), "forward"))
        self.assertEqual(us.years, {2024})
        self.assertEqual(set(us.keys()), keys_before)

        self.assertEqual(
            us.get_closest_holiday(date(2024, 12, 31), "backward"),
            (date(2024, 12, 25), "Christmas Day"),
        )
        self.assertEqual(us.years, {2024})
        self.assertEqual(set(us.keys()), keys_before)

    def test_get_closest_holiday_invalid_direction(self):
        self.assertRaises(
            AttributeError, lambda: HolidayBase().get_closest_holiday(direction="invalid")
        )
