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
from unittest import TestCase

from holidays.financial.reserve_bank_of_australia import ReserveBankOfAustralia
from tests.common import CommonFinancialTests


class TestReserveBankOfAustralia(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(ReserveBankOfAustralia)

    def test_special_holidays(self):
        self.assertHolidayName("Easter Monday", "2011-04-26")
        self.assertNoHolidayName("Easter Monday", "2011-04-25")
        self.assertNonObservedHolidayName("Easter Monday", "2011-04-25")
        self.assertNoNonObservedHoliday("2011-04-26")
        self.assertHolidayName("National Day of Mourning for Queen Elizabeth II", "2022-09-22")

    def test_no_state_only_holidays(self):
        self.assertNoHoliday(
            "2026-03-09",  # VIC Labour Day.
            "2026-04-04",  # Easter Saturday.
            "2026-04-05",  # Easter Sunday.
            "2026-04-27",  # NSW/ACT/WA ANZAC Day Additional Day.
            "2026-08-03",  # NSW/ACT Bank Holiday.
            "2026-10-05",  # NSW/ACT/SA Labour Day.
            "2026-11-03",  # VIC Melbourne Cup Day.
            "2027-03-08",  # VIC Labour Day.
            "2027-03-27",  # Easter Saturday.
            "2027-03-28",  # Easter Sunday.
            "2027-04-26",  # NSW/ACT/NT/QLD/WA ANZAC Day Additional Day.
            "2027-08-02",  # NSW/ACT Bank Holiday.
            "2027-10-04",  # NSW/ACT/SA Labour Day.
            "2027-11-02",  # VIC Melbourne Cup Day.
        )

    def test_new_years_day(self):
        name = "New Year's Day"
        self.assertNonObservedHolidayName(name, (f"{year}-01-01" for year in self.full_range))
        self.assertHolidayName(name, self.full_range)
        self.assertHolidayName(
            name,
            "2020-01-01",
            "2021-01-01",
            "2022-01-03",
            "2023-01-02",
            "2024-01-01",
            "2025-01-01",
            "2026-01-01",
            "2027-01-01",
        )
        self.assertNoHoliday(
            "2022-01-01",
            "2023-01-01",
        )

    def test_australia_day(self):
        name = "Australia Day"
        self.assertNonObservedHolidayName(name, (f"{year}-01-26" for year in self.full_range))
        self.assertHolidayName(name, self.full_range)
        self.assertHolidayName(
            name,
            "2020-01-27",
            "2021-01-26",
            "2022-01-26",
            "2023-01-26",
            "2024-01-26",
            "2025-01-27",
            "2026-01-26",
            "2027-01-26",
        )
        self.assertNoHoliday(
            "2020-01-26",
            "2025-01-26",
        )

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
            "2026-04-03",
            "2027-03-26",
        )
        self.assertHolidayName(name, self.full_range)

    def test_easter_monday(self):
        name = "Easter Monday"
        self.assertHolidayName(
            name,
            "2020-04-13",
            "2021-04-05",
            "2022-04-18",
            "2023-04-10",
            "2024-04-01",
            "2025-04-21",
            "2026-04-06",
            "2027-03-29",
        )
        self.assertHolidayName(name, self.full_range)

    def test_anzac_day(self):
        name = "ANZAC Day"
        self.assertNonObservedHolidayName(name, (f"{year}-04-25" for year in self.full_range))
        years_absent = {year for year in self.full_range if date(year, 4, 25).weekday() >= 5}
        self.assertHolidayName(name, set(self.full_range) - years_absent)
        self.assertNoHolidayName(name, years_absent)
        self.assertHolidayName(
            name,
            "2022-04-25",
            "2023-04-25",
            "2024-04-25",
            "2025-04-25",
        )
        self.assertNoHoliday(
            "2020-04-25",
            "2021-04-25",
            "2026-04-25",
            "2027-04-25",
        )

    def test_sovereigns_birthday(self):
        self.assertHolidayName("Queen's Birthday", range(self.start_year, 2023))
        self.assertNoHolidayName("Queen's Birthday", range(2023, self.end_year))
        self.assertHolidayName("King's Birthday", range(2023, self.end_year))
        self.assertNoHolidayName("King's Birthday", range(self.start_year, 2023))
        self.assertHolidayName(
            "Queen's Birthday",
            "2020-06-08",
            "2021-06-14",
            "2022-06-13",
        )
        self.assertHolidayName(
            "King's Birthday",
            "2023-06-12",
            "2024-06-10",
            "2025-06-09",
            "2026-06-08",
            "2027-06-14",
        )

    def test_christmas_day(self):
        name = "Christmas Day"
        self.assertNonObservedHolidayName(name, (f"{year}-12-25" for year in self.full_range))
        self.assertHolidayName(name, self.full_range)
        self.assertHolidayName(
            name,
            "2020-12-25",
            "2021-12-27",
            "2022-12-27",
            "2023-12-25",
            "2024-12-25",
            "2025-12-25",
            "2026-12-25",
            "2027-12-27",
        )
        self.assertNoHoliday(
            "2021-12-25",
            "2022-12-25",
            "2027-12-25",
        )

    def test_boxing_day(self):
        name = "Boxing Day"
        self.assertNonObservedHolidayName(name, (f"{year}-12-26" for year in self.full_range))
        self.assertHolidayName(name, self.full_range)
        self.assertHolidayName(
            name,
            "2020-12-28",
            "2021-12-28",
            "2022-12-26",
            "2023-12-26",
            "2024-12-26",
            "2025-12-26",
            "2026-12-28",
            "2027-12-28",
        )
        self.assertNoHoliday(
            "2020-12-26",
            "2021-12-26",
            "2026-12-26",
            "2027-12-26",
        )

    def test_2027(self):
        self.assertHolidaysInYear(
            2027,
            ("2027-01-01", "New Year's Day"),
            ("2027-01-26", "Australia Day"),
            ("2027-03-26", "Good Friday"),
            ("2027-03-29", "Easter Monday"),
            ("2027-06-14", "King's Birthday"),
            ("2027-12-27", "Christmas Day"),
            ("2027-12-28", "Boxing Day"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2026-01-01", "New Year's Day"),
            ("2026-01-26", "Australia Day"),
            ("2026-04-03", "Good Friday"),
            ("2026-04-06", "Easter Monday"),
            ("2026-06-08", "King's Birthday"),
            ("2026-12-25", "Christmas Day"),
            ("2026-12-28", "Boxing Day"),
        )
