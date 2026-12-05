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

from holidays.financial.nasdaq_helsinki import NasdaqHelsinki
from tests.common import CommonFinancialTests


class TestNasdaqHelsinki(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(NasdaqHelsinki)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_maundy_thursday_stays_open(self):
        # Maundy Thursday is not a closure in Helsinki, unlike in
        # Copenhagen: March 28, 2024 is a Thursday and the exchange
        # stays open.
        self.assertNoHoliday("2024-03-28")

    def test_whit_monday_not_observed(self):
        # Whit Monday is not a Finnish public holiday, so the exchange
        # stays open: May 20, 2024 is a Monday.
        self.assertNoHoliday("2024-05-20")

    def test_2024(self):
        self.assertHolidaysInYear(
            2024,
            ("2024-01-01", "Uudenvuodenpäivä"),
            ("2024-03-29", "Pitkäperjantai"),
            ("2024-04-01", "Toinen pääsiäispäivä"),
            ("2024-05-01", "Vappu"),
            ("2024-05-09", "Helatorstai"),
            ("2024-06-21", "Juhannusaatto"),
            ("2024-12-06", "Itsenäisyyspäivä"),
            ("2024-12-24", "Jouluaatto"),
            ("2024-12-25", "Joulupäivä"),
            ("2024-12-26", "Tapaninpäivä"),
            ("2024-12-31", "Uudenvuodenaatto"),
        )

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "Uudenvuodenpäivä"),
            ("2025-01-06", "Loppiainen"),
            ("2025-04-18", "Pitkäperjantai"),
            ("2025-04-21", "Toinen pääsiäispäivä"),
            ("2025-05-01", "Vappu"),
            ("2025-05-29", "Helatorstai"),
            ("2025-06-20", "Juhannusaatto"),
            ("2025-12-24", "Jouluaatto"),
            ("2025-12-25", "Joulupäivä"),
            ("2025-12-26", "Tapaninpäivä"),
            ("2025-12-31", "Uudenvuodenaatto"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "Uudenvuodenpäivä"),
            ("2026-01-06", "Loppiainen"),
            ("2026-04-03", "Pitkäperjantai"),
            ("2026-04-06", "Toinen pääsiäispäivä"),
            ("2026-05-01", "Vappu"),
            ("2026-05-14", "Helatorstai"),
            ("2026-06-19", "Juhannusaatto"),
            ("2026-12-24", "Jouluaatto"),
            ("2026-12-25", "Joulupäivä"),
            ("2026-12-31", "Uudenvuodenaatto"),
        )

    def test_2027(self):
        self.assertHolidaysInYear(
            2027,
            ("2027-01-01", "Uudenvuodenpäivä"),
            ("2027-01-06", "Loppiainen"),
            ("2027-03-26", "Pitkäperjantai"),
            ("2027-03-29", "Toinen pääsiäispäivä"),
            ("2027-05-06", "Helatorstai"),
            ("2027-06-25", "Juhannusaatto"),
            ("2027-12-06", "Itsenäisyyspäivä"),
            ("2027-12-24", "Jouluaatto"),
            ("2027-12-31", "Uudenvuodenaatto"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "Uudenvuodenpäivä"),
            ("2025-01-06", "Loppiainen"),
            ("2025-04-18", "Pitkäperjantai"),
            ("2025-04-21", "Toinen pääsiäispäivä"),
            ("2025-05-01", "Vappu"),
            ("2025-05-29", "Helatorstai"),
            ("2025-06-09", "Ahvenanmaan itsehallintopäivä"),
            ("2025-06-20", "Juhannusaatto"),
            ("2025-12-24", "Jouluaatto"),
            ("2025-12-25", "Joulupäivä"),
            ("2025-12-26", "Tapaninpäivä"),
            ("2025-12-31", "Uudenvuodenaatto"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "New Year's Day"),
            ("2025-01-06", "Epiphany"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter Monday"),
            ("2025-05-01", "May Day"),
            ("2025-05-29", "Ascension Day"),
            ("2025-06-09", "Åland's Autonomy Day"),
            ("2025-06-20", "Midsummer Eve"),
            ("2025-12-24", "Christmas Eve"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Second Day of Christmas"),
            ("2025-12-31", "New Year's Eve"),
        )

    def test_l10n_sv_fi(self):
        self.assertLocalizedHolidays(
            "sv_FI",
            ("2025-01-01", "Nyårsdagen"),
            ("2025-01-06", "Trettondag"),
            ("2025-04-18", "Långfredagen"),
            ("2025-04-21", "Annandag påsk"),
            ("2025-05-01", "Första maj"),
            ("2025-05-29", "Kristi himmelsfärdsdag"),
            ("2025-06-09", "Ålands självstyrelsedag"),
            ("2025-06-20", "Midsommarafton"),
            ("2025-12-24", "Julafton"),
            ("2025-12-25", "Juldagen"),
            ("2025-12-26", "Annandag jul"),
            ("2025-12-31", "Nyårsafton"),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2025-01-01", "วันขึ้นปีใหม่"),
            ("2025-01-06", "วันสมโภชพระคริสต์แสดงองค์"),
            ("2025-04-18", "วันศุกร์ประเสริฐ"),
            ("2025-04-21", "วันจันทร์อีสเตอร์"),
            ("2025-05-01", "วันเมย์เดย์ (วันแรงงาน)"),
            ("2025-05-29", "วันสมโภชพระเยซูเจ้าเสด็จขึ้นสวรรค์"),
            ("2025-06-09", "วันปกครองตนเองหมู่เกาะโอลันด์"),
            ("2025-06-20", "วันมิดซัมเมอร์อีฟ (วันก่อนวันกลางฤดูร้อน)"),
            ("2025-12-24", "วันคริสต์มาสอีฟ"),
            ("2025-12-25", "วันคริสต์มาส"),
            ("2025-12-26", "วันคริสต์มาสวันที่สอง"),
            ("2025-12-31", "วันสิ้นปี"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2025-01-01", "Новий рік"),
            ("2025-01-06", "Богоявлення"),
            ("2025-04-18", "Страсна пʼятниця"),
            ("2025-04-21", "Великодній понеділок"),
            ("2025-05-01", "Ваппу"),
            ("2025-05-29", "Вознесіння Господнє"),
            ("2025-06-09", "День автономії Аландських островів"),
            ("2025-06-20", "Переддень літнього сонцестояння"),
            ("2025-12-24", "Святий вечір"),
            ("2025-12-25", "Різдво Христове"),
            ("2025-12-26", "Другий день Різдва"),
            ("2025-12-31", "Переддень Нового року"),
        )
