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

import warnings
from unittest import TestCase, mock

from holidays.countries.united_states import UnitedStates
from tests.common import TestCase as HolidayTestCase
from tests.common import _LazyHolidays, _SubdivisionHolidays


class TestLazyCalendars(TestCase):
    def test_initialize_once_on_first_access(self):
        factory = mock.Mock(return_value=object())

        class Owner:
            holidays = _LazyHolidays("holidays", factory, {"years": range(2000, 2050)})

        factory.assert_not_called()
        instance = Owner()
        self.assertIs(instance.holidays, Owner.holidays)
        factory.assert_called_once_with(years=range(2000, 2050))

    def test_subdivision_mapping_is_lazy_and_shares_instances(self):
        factory = mock.Mock(side_effect=lambda **kwargs: object())

        class Owner:
            holidays_ca = _LazyHolidays("holidays_ca", factory, {"subdiv": "CA"})
            holidays_ny = _LazyHolidays("holidays_ny", factory, {"subdiv": "NY"})

        calendars = _SubdivisionHolidays(Owner, {"CA": "holidays_ca", "NY": "holidays_ny"})
        self.assertEqual(len(calendars), 2)
        self.assertEqual(list(calendars), ["CA", "NY"])
        self.assertIn("CA", calendars)
        factory.assert_not_called()
        self.assertIs(calendars["CA"], Owner.holidays_ca)
        factory.assert_called_once_with(subdiv="CA")
        self.assertEqual(list(calendars.values()), [Owner.holidays_ca, Owner.holidays_ny])
        self.assertEqual(dict(calendars.items()), dict(calendars))
        with self.assertRaises(KeyError):
            calendars["missing"]

    def test_preserve_setup_warning_filters(self):
        def factory():
            warnings.warn("Calendar warning", UserWarning)
            return object()

        with warnings.catch_warnings():
            warnings.simplefilter("ignore", UserWarning)

            class Owner:
                holidays = _LazyHolidays("holidays", factory, {})

        with warnings.catch_warnings():
            warnings.simplefilter("error", UserWarning)
            self.assertIs(Owner.holidays, Owner.holidays)
            with self.assertRaises(UserWarning):
                factory()

    def test_setup_registers_variants_without_initializing(self):
        class CalendarTests(HolidayTestCase, TestCase):
            pass

        with mock.patch.object(UnitedStates, "__init__", return_value=None) as initialize:
            CalendarTests.setUpClass(
                UnitedStates, years=range(2000, 2050), with_subdiv_categories=True
            )
            initialize.assert_not_called()
            self.assertIn("CA", CalendarTests.subdiv_holidays)
            initialize.assert_not_called()
            self.assertIsInstance(CalendarTests.__dict__["holidays"], _LazyHolidays)
            self.assertTrue(callable(CalendarTests.assertSubdivCaHoliday))
