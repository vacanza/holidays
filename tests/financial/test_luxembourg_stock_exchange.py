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

from holidays.financial.luxembourg_stock_exchange import LuxembourgStockExchange
from tests.common import CommonFinancialTests


class TestLuxembourgStockExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(LuxembourgStockExchange)

    def test_new_years_day(self):
        name = "Neijoerschdag"
        years_absent = {2023, 2028, 2033, 2034, 2039, 2040, 2045}
        self.assertHolidayName(name, set(self.full_range) - years_absent)
        self.assertNoHolidayName(name, years_absent)

    def test_good_friday(self):
        name = "Karfreideg"
        self.assertHolidayName(
            name,
            "2023-04-07",
            "2024-03-29",
            "2025-04-18",
            "2026-04-03",
        )
        self.assertHolidayName(name, self.full_range)

    def test_easter_monday(self):
        name = "Ouschterméindeg"
        self.assertHolidayName(
            name,
            "2023-04-10",
            "2024-04-01",
            "2025-04-21",
            "2026-04-06",
        )
        self.assertHolidayName(name, self.full_range)

    def test_labor_day(self):
        name = "Dag vun der Aarbecht"
        years_absent = {2027, 2032, 2033, 2038, 2039, 2044, 2049}
        self.assertHolidayName(name, set(self.full_range) - years_absent)
        self.assertNoHolidayName(name, years_absent)

    def test_christmas_day(self):
        name = "Chrëschtdag"
        years_absent = {2027, 2032, 2033, 2038, 2039, 2044, 2049}
        self.assertHolidayName(name, set(self.full_range) - years_absent)
        self.assertNoHolidayName(name, years_absent)

    def test_saint_stephens_day(self):
        name = "Stiefesdag"
        years_absent = {2026, 2027, 2032, 2037, 2038, 2043, 2048, 2049}
        self.assertHolidayName(name, set(self.full_range) - years_absent)
        self.assertNoHolidayName(name, years_absent)

    def test_christmas_eve(self):
        name = "Hellegowend (Mäert schléissen um 14:05 CET)"
        self.assertNoHolidayName(name)
        self.assertHalfDayHolidayName(
            name,
            "2024-12-24",
            "2025-12-24",
            "2026-12-24",
        )
        years_absent = {2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertHalfDayHolidayName(name, set(self.full_range) - years_absent)
        self.assertNoHalfDayHolidayName(name, years_absent)

    def test_new_years_eve(self):
        name = "Silvester (Mäert schléissen um 14:05 CET)"
        self.assertNoHolidayName(name)
        self.assertHalfDayHolidayName(
            name,
            "2024-12-31",
            "2025-12-31",
            "2026-12-31",
        )
        years_absent = {2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertHalfDayHolidayName(name, set(self.full_range) - years_absent)
        self.assertNoHalfDayHolidayName(name, years_absent)

    def test_2024(self):
        self.assertHolidaysInYear(
            2024,
            ("2024-01-01", "Neijoerschdag"),
            ("2024-03-29", "Karfreideg"),
            ("2024-04-01", "Ouschterméindeg"),
            ("2024-05-01", "Dag vun der Aarbecht"),
            ("2024-12-25", "Chrëschtdag"),
            ("2024-12-26", "Stiefesdag"),
        )

    def test_2024_half_day(self):
        self.assertHalfDayHolidaysInYear(
            2024,
            ("2024-12-24", "Hellegowend (Mäert schléissen um 14:05 CET)"),
            ("2024-12-31", "Silvester (Mäert schléissen um 14:05 CET)"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "Neijoerschdag"),
            ("2025-04-18", "Karfreideg"),
            ("2025-04-21", "Ouschterméindeg"),
            ("2025-05-01", "Dag vun der Aarbecht"),
            ("2025-12-24", "Hellegowend (Mäert schléissen um 14:05 CET)"),
            ("2025-12-25", "Chrëschtdag"),
            ("2025-12-26", "Stiefesdag"),
            ("2025-12-31", "Silvester (Mäert schléissen um 14:05 CET)"),
        )

    def test_l10n_de(self):
        self.assertLocalizedHolidays(
            "de",
            ("2025-01-01", "Neujahr"),
            ("2025-04-18", "Karfreitag"),
            ("2025-04-21", "Ostermontag"),
            ("2025-05-01", "Tag der Arbeit"),
            ("2025-12-24", "Heiligabend (Märkte schließen um 14:05 Uhr CET)"),
            ("2025-12-25", "Weihnachten"),
            ("2025-12-26", "Zweiter Weihnachtsfeiertag"),
            ("2025-12-31", "Silvester (Märkte schließen um 14:05 Uhr CET)"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "New Year's Day"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter Monday"),
            ("2025-05-01", "Labor Day"),
            ("2025-12-24", "Christmas Eve (markets close at 14:05 CET)"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Saint Stephen's Day"),
            ("2025-12-31", "New Year's Eve (markets close at 14:05 CET)"),
        )

    def test_l10n_fr(self):
        self.assertLocalizedHolidays(
            "fr",
            ("2025-01-01", "Jour de l'An"),
            ("2025-04-18", "Vendredi Saint"),
            ("2025-04-21", "Lundi de Pâques"),
            ("2025-05-01", "Fête du Travail"),
            ("2025-12-24", "Veille de Noël (fermeture des marchés à 14h05 CET)"),
            ("2025-12-25", "Noël"),
            ("2025-12-26", "Saint-Étienne"),
            ("2025-12-31", "Saint-Sylvestre (fermeture des marchés à 14h05 CET)"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2025-01-01", "नव वर्ष दिवस"),
            ("2025-04-18", "गुड फ्राइडे"),
            ("2025-04-21", "ईस्टर सोमवार"),
            ("2025-05-01", "श्रम दिवस"),
            ("2025-12-24", "क्रिसमस की पूर्व संध्या (बाज़ार मध्य यूरोपीय समयानुसार 14:05 बजे बंद होते हैं)"),
            ("2025-12-25", "क्रिसमस दिवस"),
            ("2025-12-26", "संत स्टीफन दिवस"),
            ("2025-12-31", "नव वर्ष की पूर्व संध्या (बाज़ार मध्य यूरोपीय समयानुसार 14:05 बजे बंद होते हैं)"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2025-01-01", "Новий рік"),
            ("2025-04-18", "Страсна пʼятниця"),
            ("2025-04-21", "Великодній понеділок"),
            ("2025-05-01", "День праці"),
            ("2025-12-24", "Святий вечір (закриття ринків о 14:05 CET)"),
            ("2025-12-25", "Різдво Христове"),
            ("2025-12-26", "День Святого Стефана"),
            ("2025-12-31", "Переддень Нового року (закриття ринків о 14:05 CET)"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2025-01-01", "نئے سال کا دن"),
            ("2025-04-18", "گڈ فرائیڈے"),
            ("2025-04-21", "ایسٹر پیر"),
            ("2025-05-01", "یوم مزدور"),
            ("2025-12-24", "کرسمس کی شام (مارکیٹیں 14:05 بجے CET بند ہوتی ہیں)"),
            ("2025-12-25", "کرسمس کا دن"),
            ("2025-12-26", "سینٹ اسٹیفن کا دن"),
            ("2025-12-31", "نئے سال کی شام (مارکیٹیں 14:05 بجے CET بند ہوتی ہیں)"),
        )
