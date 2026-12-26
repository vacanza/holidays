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

from holidays.financial.nasdaq_copenhagen import NasdaqCopenhagen
from tests.common import CommonFinancialTests


class TestNasdaqCopenhagen(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(NasdaqCopenhagen)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_day_after_ascension_day(self):
        name = "Dag efter Kristi himmelfartsdag"
        self.assertHolidayName(
            name,
            "2024-05-10",
            "2025-05-30",
            "2026-05-15",
            "2027-05-07",
        )
        self.assertHolidayName(name, self.full_range)

    def test_constitution_day(self):
        name = "Grundlovsdag"
        years_absent = {2027, 2032, 2033, 2038, 2039, 2044, 2049}
        self.assertNoHolidayName(name, years_absent)
        self.assertHolidayName(
            name, (f"{year}-06-05" for year in self.full_range if year not in years_absent)
        )

    def test_christmas_eve(self):
        name = "Juleaftensdag"
        years_absent = {2028, 2033, 2034, 2039, 2044, 2045}
        self.assertNoHolidayName(name, years_absent)
        self.assertHolidayName(
            name, (f"{year}-12-24" for year in self.full_range if year not in years_absent)
        )

    def test_new_years_eve(self):
        name = "Nytårsaften"
        years_absent = {2028, 2033, 2034, 2039, 2044, 2045}
        self.assertNoHolidayName(name, years_absent)
        self.assertHolidayName(
            name, (f"{year}-12-31" for year in self.full_range if year not in years_absent)
        )

    def test_2024(self):
        self.assertHolidaysInYear(
            2024,
            ("2024-01-01", "Nytårsdag"),
            ("2024-03-28", "Skærtorsdag"),
            ("2024-03-29", "Langfredag"),
            ("2024-04-01", "Anden påskedag"),
            ("2024-05-09", "Kristi himmelfartsdag"),
            ("2024-05-10", "Dag efter Kristi himmelfartsdag"),
            ("2024-05-20", "Anden pinsedag"),
            ("2024-06-05", "Grundlovsdag"),
            ("2024-12-24", "Juleaftensdag"),
            ("2024-12-25", "Juledag"),
            ("2024-12-26", "Anden juledag"),
            ("2024-12-31", "Nytårsaften"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "Nytårsdag"),
            ("2026-04-02", "Skærtorsdag"),
            ("2026-04-03", "Langfredag"),
            ("2026-04-06", "Anden påskedag"),
            ("2026-05-14", "Kristi himmelfartsdag"),
            ("2026-05-15", "Dag efter Kristi himmelfartsdag"),
            ("2026-05-25", "Anden pinsedag"),
            ("2026-06-05", "Grundlovsdag"),
            ("2026-12-24", "Juleaftensdag"),
            ("2026-12-25", "Juledag"),
            ("2026-12-31", "Nytårsaften"),
        )

    def test_2027(self):
        self.assertHolidaysInYear(
            2027,
            ("2027-01-01", "Nytårsdag"),
            ("2027-03-25", "Skærtorsdag"),
            ("2027-03-26", "Langfredag"),
            ("2027-03-29", "Anden påskedag"),
            ("2027-05-06", "Kristi himmelfartsdag"),
            ("2027-05-07", "Dag efter Kristi himmelfartsdag"),
            ("2027-05-17", "Anden pinsedag"),
            ("2027-12-24", "Juleaftensdag"),
            ("2027-12-31", "Nytårsaften"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "Nytårsdag"),
            ("2025-04-17", "Skærtorsdag"),
            ("2025-04-18", "Langfredag"),
            ("2025-04-21", "Anden påskedag"),
            ("2025-05-29", "Kristi himmelfartsdag"),
            ("2025-05-30", "Dag efter Kristi himmelfartsdag"),
            ("2025-06-05", "Grundlovsdag"),
            ("2025-06-09", "Anden pinsedag"),
            ("2025-12-24", "Juleaftensdag"),
            ("2025-12-25", "Juledag"),
            ("2025-12-26", "Anden juledag"),
            ("2025-12-31", "Nytårsaften"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "New Year's Day"),
            ("2025-04-17", "Maundy Thursday"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter Monday"),
            ("2025-05-29", "Ascension Day"),
            ("2025-05-30", "Day after Ascension Day"),
            ("2025-06-05", "Constitution Day"),
            ("2025-06-09", "Pentecost Monday"),
            ("2025-12-24", "Christmas Eve"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Second Day of Christmas"),
            ("2025-12-31", "New Year's Eve"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2025-01-01", "नए साल का दिन"),
            ("2025-04-17", "मॉन्डी गुरुवार"),
            ("2025-04-18", "गुड फ्राइडे"),
            ("2025-04-21", "ईस्टर सोमवार"),
            ("2025-05-29", "स्वर्गारोहण दिवस"),
            ("2025-05-30", "स्वर्गारोहण दिवस के बाद का दिन"),
            ("2025-06-05", "संविधान दिवस"),
            ("2025-06-09", "पेंतेकोस्त सोमवार"),
            ("2025-12-24", "क्रिसमस की पूर्व संध्या"),
            ("2025-12-25", "क्रिसमस दिवस"),
            ("2025-12-26", "क्रिसमस का दूसरा दिन"),
            ("2025-12-31", "नववर्ष की पूर्व संध्या"),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2025-01-01", "วันขึ้นปีใหม่"),
            ("2025-04-17", "วันพฤหัสศักดิ์สิทธิ์"),
            ("2025-04-18", "วันศุกร์ประเสริฐ"),
            ("2025-04-21", "วันจันทร์อีสเตอร์"),
            ("2025-05-29", "วันสมโภชพระเยซูเจ้าเสด็จขึ้นสวรรค์"),
            ("2025-05-30", "วันหลังวันสมโภชพระเยซูเจ้าเสด็จขึ้นสวรรค์"),
            ("2025-06-05", "วันรัฐธรรมนูญ"),
            ("2025-06-09", "วันจันทร์หลังวันสมโภชพระจิตเจ้า"),
            ("2025-12-24", "วันคริสต์มาสอีฟ"),
            ("2025-12-25", "วันคริสต์มาส"),
            ("2025-12-26", "วันคริสต์มาสวันที่สอง"),
            ("2025-12-31", "วันสิ้นปี"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2025-01-01", "Новий рік"),
            ("2025-04-17", "Великий четвер"),
            ("2025-04-18", "Страсна пʼятниця"),
            ("2025-04-21", "Великодній понеділок"),
            ("2025-05-29", "Вознесіння Господнє"),
            ("2025-05-30", "День після Вознесіння Господнього"),
            ("2025-06-05", "День Конституції"),
            ("2025-06-09", "Другий день Пʼятидесятниці"),
            ("2025-12-24", "Святий вечір"),
            ("2025-12-25", "Різдво Христове"),
            ("2025-12-26", "Другий день Різдва"),
            ("2025-12-31", "Переддень Нового року"),
        )
