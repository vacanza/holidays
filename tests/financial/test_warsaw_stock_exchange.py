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

from holidays.financial.warsaw_stock_exchange import WarsawStockExchange
from tests.common import CommonFinancialTests


class TestWarsawStockExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(WarsawStockExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_special_holidays(self):
        self.assertHolidayName("Dzień bez sesji", "2013-04-16", "2018-01-02")

    def test_good_friday(self):
        name = "Wielki Piątek"
        self.assertHolidayName(
            name,
            "2021-04-02",
            "2022-04-15",
            "2023-04-07",
            "2024-03-29",
            "2025-04-18",
            "2026-04-03",
        )
        self.assertHolidayName(name, self.full_range)

    def test_christmas_eve(self):
        name = "Wigilia Bożego Narodzenia"
        years_absent = {2011, 2016, 2017, 2022, 2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertNoHolidayName(name, years_absent)
        self.assertHolidayName(
            name, (f"{year}-12-24" for year in self.full_range if year not in years_absent)
        )

    def test_new_years_eve(self):
        name = "Sylwester"
        years_absent = {2011, 2016, 2017, 2022, 2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertNoHolidayName(name, years_absent)
        self.assertHolidayName(
            name, (f"{year}-12-31" for year in self.full_range if year not in years_absent)
        )

    def test_2023(self):
        self.assertHolidaysInYear(
            2023,
            ("2023-01-06", "Święto Trzech Króli"),
            ("2023-04-07", "Wielki Piątek"),
            ("2023-04-10", "Poniedziałek Wielkanocny"),
            ("2023-05-01", "Święto Państwowe"),
            ("2023-05-03", "Święto Narodowe Trzeciego Maja"),
            ("2023-06-08", "Dzień Bożego Ciała"),
            ("2023-08-15", "Wniebowzięcie Najświętszej Marii Panny"),
            ("2023-11-01", "Uroczystość Wszystkich Świętych"),
            ("2023-12-25", "Boże Narodzenie (pierwszy dzień)"),
            ("2023-12-26", "Boże Narodzenie (drugi dzień)"),
        )

    def test_2024(self):
        self.assertHolidaysInYear(
            2024,
            ("2024-01-01", "Nowy Rok"),
            ("2024-03-29", "Wielki Piątek"),
            ("2024-04-01", "Poniedziałek Wielkanocny"),
            ("2024-05-01", "Święto Państwowe"),
            ("2024-05-03", "Święto Narodowe Trzeciego Maja"),
            ("2024-05-30", "Dzień Bożego Ciała"),
            ("2024-08-15", "Wniebowzięcie Najświętszej Marii Panny"),
            ("2024-11-01", "Uroczystość Wszystkich Świętych"),
            ("2024-11-11", "Narodowe Święto Niepodległości"),
            ("2024-12-24", "Wigilia Bożego Narodzenia"),
            ("2024-12-25", "Boże Narodzenie (pierwszy dzień)"),
            ("2024-12-26", "Boże Narodzenie (drugi dzień)"),
            ("2024-12-31", "Sylwester"),
        )

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "Nowy Rok"),
            ("2025-01-06", "Święto Trzech Króli"),
            ("2025-04-18", "Wielki Piątek"),
            ("2025-04-21", "Poniedziałek Wielkanocny"),
            ("2025-05-01", "Święto Państwowe"),
            ("2025-06-19", "Dzień Bożego Ciała"),
            ("2025-08-15", "Wniebowzięcie Najświętszej Marii Panny"),
            ("2025-11-11", "Narodowe Święto Niepodległości"),
            ("2025-12-24", "Wigilia Bożego Narodzenia"),
            ("2025-12-25", "Boże Narodzenie (pierwszy dzień)"),
            ("2025-12-26", "Boże Narodzenie (drugi dzień)"),
            ("2025-12-31", "Sylwester"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "Nowy Rok"),
            ("2026-01-06", "Święto Trzech Króli"),
            ("2026-04-03", "Wielki Piątek"),
            ("2026-04-06", "Poniedziałek Wielkanocny"),
            ("2026-05-01", "Święto Państwowe"),
            ("2026-06-04", "Dzień Bożego Ciała"),
            ("2026-11-11", "Narodowe Święto Niepodległości"),
            ("2026-12-24", "Wigilia Bożego Narodzenia"),
            ("2026-12-25", "Boże Narodzenie (pierwszy dzień)"),
            ("2026-12-31", "Sylwester"),
        )

    def test_2027(self):
        self.assertHolidaysInYear(
            2027,
            ("2027-01-01", "Nowy Rok"),
            ("2027-01-06", "Święto Trzech Króli"),
            ("2027-03-26", "Wielki Piątek"),
            ("2027-03-29", "Poniedziałek Wielkanocny"),
            ("2027-05-03", "Święto Narodowe Trzeciego Maja"),
            ("2027-05-27", "Dzień Bożego Ciała"),
            ("2027-11-01", "Uroczystość Wszystkich Świętych"),
            ("2027-11-11", "Narodowe Święto Niepodległości"),
            ("2027-12-24", "Wigilia Bożego Narodzenia"),
            ("2027-12-31", "Sylwester"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2018-01-01", "Nowy Rok"),
            ("2018-01-02", "Dzień bez sesji"),
            ("2018-03-30", "Wielki Piątek"),
            ("2018-04-02", "Poniedziałek Wielkanocny"),
            ("2018-05-01", "Święto Państwowe"),
            ("2018-05-03", "Święto Narodowe Trzeciego Maja"),
            ("2018-05-31", "Dzień Bożego Ciała"),
            ("2018-08-15", "Wniebowzięcie Najświętszej Marii Panny"),
            ("2018-11-01", "Uroczystość Wszystkich Świętych"),
            ("2018-11-12", "Narodowe Święto Niepodległości - 100-lecie"),
            ("2018-12-24", "Wigilia Bożego Narodzenia"),
            ("2018-12-25", "Boże Narodzenie (pierwszy dzień)"),
            ("2018-12-26", "Boże Narodzenie (drugi dzień)"),
            ("2018-12-31", "Sylwester"),
        )

    def test_l10n_de(self):
        self.assertLocalizedHolidays(
            "de",
            ("2018-01-01", "Neujahr"),
            ("2018-01-02", "Handelsfreier Tag"),
            ("2018-03-30", "Karfreitag"),
            ("2018-04-02", "Ostermontag"),
            ("2018-05-01", "Nationalfeiertag"),
            ("2018-05-03", "Nationalfeiertag am 3. Mai"),
            ("2018-05-31", "Fronleichnam"),
            ("2018-08-15", "Mariä Himmelfahrt"),
            ("2018-11-01", "Allerheiligen"),
            ("2018-11-12", "Nationalfeiertag der Unabhängigkeit - 100. Jahrestag"),
            ("2018-12-24", "Heiligabend"),
            ("2018-12-25", "Erster Weihnachtstag"),
            ("2018-12-26", "Zweiter Weihnachtstag"),
            ("2018-12-31", "Silvester"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2018-01-01", "New Year's Day"),
            ("2018-01-02", "Non-trading day"),
            ("2018-03-30", "Good Friday"),
            ("2018-04-02", "Easter Monday"),
            ("2018-05-01", "National Day"),
            ("2018-05-03", "National Day of the Third of May"),
            ("2018-05-31", "Corpus Christi"),
            ("2018-08-15", "Assumption Day"),
            ("2018-11-01", "All Saints' Day"),
            ("2018-11-12", "National Independence Day - 100th anniversary"),
            ("2018-12-24", "Christmas Eve"),
            ("2018-12-25", "Christmas Day"),
            ("2018-12-26", "Second Day of Christmas"),
            ("2018-12-31", "New Year's Eve"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2018-01-01", "नए साल का दिन"),
            ("2018-01-02", "गैर-व्यापारिक दिवस"),
            ("2018-03-30", "गुड फ्राइडे"),
            ("2018-04-02", "ईस्टर सोमवार"),
            ("2018-05-01", "राष्ट्रीय दिवस"),
            ("2018-05-03", "तीन मई का राष्ट्रीय दिवस"),
            ("2018-05-31", "कॉर्पस क्रिस्टी"),
            ("2018-08-15", "धन्य कुँवारी मरियम का स्वर्गारोहण"),
            ("2018-11-01", "सर्व संत दिवस"),
            ("2018-11-12", "राष्ट्रीय स्वतंत्रता दिवस - 100वीं वर्षगाँठ"),
            ("2018-12-24", "क्रिसमस की पूर्व संध्या"),
            ("2018-12-25", "क्रिसमस दिवस"),
            ("2018-12-26", "क्रिसमस का दूसरा दिन"),
            ("2018-12-31", "नववर्ष की पूर्व संध्या"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2018-01-01", "Новий рік"),
            ("2018-01-02", "День без торгів"),
            ("2018-03-30", "Страсна пʼятниця"),
            ("2018-04-02", "Великодній понеділок"),
            ("2018-05-01", "Національне свято"),
            ("2018-05-03", "Національне свято Третього Травня"),
            ("2018-05-31", "Свято Тіла і Крові Христових"),
            ("2018-08-15", "Внебовзяття Пресвятої Діви Марії"),
            ("2018-11-01", "День усіх святих"),
            ("2018-11-12", "100-а річниця Дня незалежності"),
            ("2018-12-24", "Святвечір"),
            ("2018-12-25", "Різдво Христове"),
            ("2018-12-26", "Другий день Різдва"),
            ("2018-12-31", "Переддень Нового року"),
        )
