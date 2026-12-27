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

from holidays import HolidayBase, financial_holidays


class TestHolidaySumExpansion(TestCase):
    def test_expansion_preserves_removal(self):
        mcx = financial_holidays("XIMC", years=2026, language="en_IN")
        nse = financial_holidays("XNSE", years=2026, language="en_IN")
        combined = mcx + nse
        self.assertEqual(combined.pop("2026-01-26"), "Republic Day")
        self.assertNotIn("2026-01-26", combined)

        combined.get("2027-02-03")

        self.assertIn("2027-01-26", combined)
        self.assertNotIn("2026-01-26", combined)
        self.assertIn("2026-01-26", mcx)
        self.assertIn("2026-01-26", nse)

    def test_custom_date_outside_populated_years(self):
        first = HolidayBase(years=2026, expand=False)
        second = HolidayBase(years=2026, expand=False)
        first["2027-05-04"] = "Office closed"

        combined = first + second

        self.assertEqual(combined.get("2027-05-04"), "Office closed")
        self.assertEqual(combined.years, {2026})

    def test_expansion_includes_late_operand_additions(self):
        first = HolidayBase(years=2026)
        first["2026-01-26"] = "Republic Day"
        combined = first + HolidayBase(years=2026)
        combined.pop("2026-01-26")
        first["2026-02-03"] = "Office closed"

        combined.get("2027-01-01")

        self.assertNotIn("2026-01-26", combined)
        self.assertEqual(combined.get("2026-02-03"), "Office closed")

    def test_missing_pop_does_not_suppress_new_holiday(self):
        first = HolidayBase(years=2026)
        combined = first + HolidayBase(years=2026)
        self.assertIsNone(combined.pop("2026-02-03", None))
        first["2026-02-03"] = "Office closed"

        combined.get("2027-01-01")

        self.assertEqual(combined.get("2026-02-03"), "Office closed")

    def test_other_removals_and_explicit_reinsertion(self):
        first = HolidayBase(years=2026)
        first["2026-01-01"] = "New Year"
        first["2026-01-02"] = "Company holiday"
        combined = first + HolidayBase(years=2026)
        del combined[date(2026, 1, 1)]
        self.assertEqual(combined.popitem(), (date(2026, 1, 2), "Company holiday"))
        combined["2026-01-01"] = "Replacement"

        combined.get("2027-01-01")

        self.assertEqual(combined.get("2026-01-01"), "Replacement")
        self.assertNotIn("2026-01-02", combined)

    def test_clear_and_rebuild(self):
        first = HolidayBase(years=2026)
        first["2026-01-01"] = "New Year"
        combined = first + HolidayBase(years=2026)
        combined.years = {2026, 2027}
        self.assertIn("2026-01-01", combined)

        combined.clear()
        first["2026-02-03"] = "Office closed"
        combined.get("2028-01-01")

        self.assertNotIn("2026-01-01", combined)
        self.assertEqual(combined.get("2026-02-03"), "Office closed")

    def test_partial_removal_survives_rebuild(self):
        first = HolidayBase(years=2026)
        second = HolidayBase(years=2026)
        first["2026-01-01"] = "A"
        second["2026-01-01"] = "B"
        combined = first + second
        combined.pop_named("A", lookup="exact")

        combined.years = {2026, 2027}

        self.assertEqual(combined.get("2026-01-01"), "B")

    def test_new_name_on_partially_removed_date(self):
        first = HolidayBase(years=2026)
        first["2026-01-01"] = "A; B"
        combined = first + HolidayBase(years=2026)
        combined.pop_named("A", lookup="exact")
        first["2026-01-01"] = "Gamma"

        combined.get("2027-01-01")

        self.assertEqual(combined.get("2026-01-01"), "B; Gamma")

    def test_reinsertion_survives_rebuild(self):
        first = HolidayBase(years=2026)
        first["2026-01-01"] = "A"
        combined = first + HolidayBase(years=2026)
        combined.pop("2026-01-01")
        combined["2026-01-01"] = "Replacement"

        combined.years = {2026, 2027}

        self.assertEqual(combined.get("2026-01-01"), "Replacement")

    def test_rebuild_calls_subclass_clear(self):
        class Calendar(HolidayBase):
            clear_count = 0

            def clear(self):
                self.clear_count += 1
                super().clear()

        calendar = Calendar(years=2026)
        calendar.years = {2026, 2027}
        self.assertEqual(calendar.clear_count, 1)

    def test_setdefault_survives_rebuild(self):
        first = HolidayBase(years=2026)
        first["2026-01-01"] = "A"
        combined = first + HolidayBase(years=2026)
        combined.pop("2026-01-01")
        self.assertIsNone(combined.setdefault("2026-01-01"))
        self.assertEqual(combined.setdefault("2026-01-01", "B"), "B")
        self.assertEqual(combined.setdefault("2026-01-01", "C"), "B")

        combined.years = {2026, 2027}

        self.assertEqual(combined.get("2026-01-01"), "B")

    def test_clear_discards_manual_additions_outside_current_years(self):
        combined = HolidayBase(years=2026) + HolidayBase(years=2026)
        combined["2027-01-01"] = "Manual"
        combined.years = {2026}

        combined.clear()
        combined.years = {2027}

        self.assertNotIn("2027-01-01", combined)

    def test_preserve_name_order_for_single_operand(self):
        first = HolidayBase(years=2026)
        first["2026-01-01"] = "Z; A"
        combined = first + HolidayBase(years=2026)

        self.assertEqual(combined.get("2026-01-01"), "Z; A")

    def test_replacement_order_and_copy_isolation(self):
        first = HolidayBase(years=2026)
        first["2026-01-01"] = "A"
        combined = first + HolidayBase(years=2026)
        combined.pop("2026-01-01")
        combined["2026-01-01"] = "Z; B"
        other = combined.copy()
        other.clear()

        combined.years = {2026}
        self.assertEqual(combined.get("2026-01-01"), "Z; B")
        self.assertNotIn("2026-01-01", other)

    def test_operand_removal_after_manual_addition(self):
        first = HolidayBase(years=2026)
        first["2026-01-01"] = "A"
        combined = first + HolidayBase(years=2026)
        combined["2026-01-01"] = "C"
        first.pop("2026-01-01")

        combined.years = {2026}

        self.assertEqual(combined["2026-01-01"], "C")

    def test_operand_replacement_after_repeated_additions(self):
        first = HolidayBase(years=2026)
        first["2026-01-01"] = "A"
        combined = first + HolidayBase(years=2026)
        combined["2026-01-01"] = "C"
        combined["2026-01-01"] = "B; C"
        first.pop("2026-01-01")
        first["2026-01-01"] = "D"

        combined.years = {2026, 2027}

        self.assertEqual(combined["2026-01-01"], "B; C; D")

    def test_pop_named_keeps_only_explicit_additions_after_operand_change(self):
        first = HolidayBase(years=2026)
        first["2026-01-01"] = "A; B"
        combined = first + HolidayBase(years=2026)
        combined["2026-01-01"] = "C; Delete"
        combined.pop_named("Delete", lookup="exact")
        combined.pop_named("A", lookup="exact")
        first.pop("2026-01-01")
        first["2026-01-01"] = "A; D"

        combined.years = {2026}

        self.assertEqual(combined["2026-01-01"], "C; D")

    def test_expansion_refreshes_operand_names(self):
        first = HolidayBase(years=2026)
        first["2026-01-01"] = "A"
        combined = first + HolidayBase(years=2026)
        combined["2026-01-01"] = "C"
        first.pop("2026-01-01")
        first["2026-01-01"] = "D"

        combined.get("2027-01-01")

        self.assertEqual(combined["2026-01-01"], "C; D")

    def test_pop_named_removes_last_explicit_name(self):
        first = HolidayBase(years=2026)
        first["2026-01-01"] = "A"
        combined = first + HolidayBase(years=2026)
        combined["2026-01-01"] = "C"
        combined.pop_named("C", lookup="exact")
        first.pop("2026-01-01")

        combined.years = {2026}

        self.assertNotIn("2026-01-01", combined)

    def test_pop_named_removes_only_name_across_rebuild(self):
        first = HolidayBase(years=2026)
        first["2026-01-01"] = "New Year"
        combined = first + HolidayBase(years=2026)

        self.assertEqual(combined.pop_named("New Year", lookup="exact"), [date(2026, 1, 1)])
        self.assertNotIn("2026-01-01", combined)

        combined.years = {2026, 2027}

        self.assertNotIn("2026-01-01", combined)
        self.assertIn("2026-01-01", first)
