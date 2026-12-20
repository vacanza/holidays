#  holidays
#  --------
#  A fast, efficient Python library for generating country, project and specific
#  government holidays on the fly.
#
#  Authors: Vacanza Team and contributors (see AUTHORS file)
#  Copyright 2026 Vacanza Team and contributors
#  Distributed under the MIT software license, see accompanying file
#  LICENSE or https://opensource.org/license/mit.

from datetime import date
from unittest import TestCase

from holidays.calendars.bengali import _BengaliBanglaAcademy


class TestBengaliBanglaAcademy(TestCase):
    def test_1426_anchor_dates(self) -> None:
        cal = _BengaliBanglaAcademy
        # Pohela Boishakh (1 Boishakh) -> April 14, 2019
        self.assertEqual(cal.from_gregorian(date(2019, 4, 14)), (1426, 1, 1))
        # Victory Day (1 Poush) -> December 16, 2019
        self.assertEqual(cal.from_gregorian(date(2019, 12, 16)), (1426, 9, 1))
        # Language Martyrs' Day (8 Falgun) -> February 21, 2020
        self.assertEqual(cal.from_gregorian(date(2020, 2, 21)), (1426, 11, 8))
        # Independence Day (12 Chaitra) -> March 26, 2020
        self.assertEqual(cal.from_gregorian(date(2020, 3, 26)), (1426, 12, 12))
        # Last day of 1426 -> April 13, 2020
        self.assertEqual(cal.from_gregorian(date(2020, 4, 13)), (1426, 12, 30))

    def test_leap_year_falgun_and_year_lengths(self) -> None:
        cal = _BengaliBanglaAcademy
        # 1426 spans Feb 29, 2020 -> 366 days, Falgun has 30 days.
        self.assertEqual(sum(cal.month_lengths(1426)), 366)
        self.assertEqual(cal.month_lengths(1426)[10], 30)
        self.assertEqual(cal.from_gregorian(date(2020, 2, 29)), (1426, 11, 16))
        # Non-leap year example
        self.assertEqual(sum(cal.month_lengths(1427)), 365)
        self.assertEqual(cal.month_lengths(1427)[10], 29)

    def test_weekdays_and_bengali_digits(self) -> None:
        cal = _BengaliBanglaAcademy
        self.assertEqual(cal.weekday_name(date(2019, 4, 14)), "রবিবার")
        self.assertEqual(cal.to_digits("2026-1433"), " ২০২৬-১৪৩৩".strip())
        self.assertEqual(cal.to_digits(1426), "১৪২৬")

    def test_round_trip_1426_to_1433(self) -> None:
        cal = _BengaliBanglaAcademy
        start = date(2019, 4, 14)
        end = date(2026, 4, 13)
        for ordinal in range(start.toordinal(), end.toordinal() + 1):
            dt = date.fromordinal(ordinal)
            b_year, b_month, b_day = cal.from_gregorian(dt)
            self.assertEqual(cal.to_gregorian(b_year, b_month, b_day), dt)

    def test_invalid_inputs(self) -> None:
        cal = _BengaliBanglaAcademy
        with self.assertRaises(ValueError):
            cal.to_gregorian(1426, 0, 1)
        with self.assertRaises(ValueError):
            cal.to_gregorian(1426, 13, 1)
        with self.assertRaises(ValueError):
            cal.to_gregorian(1427, 11, 30)
