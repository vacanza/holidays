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

from holidays.countries.cyprus import Cyprus
from tests.common import CommonCountryTests


class TestCyprus(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Cyprus)

    def test_new_years_day(self):
        self.assertHolidayName("Πρωτοχρονιά", (f"{year}-01-01" for year in self.full_range))

    def test_epiphany(self):
        self.assertHolidayName(
            "Ημέρα των Θεοφανίων", (f"{year}-01-06" for year in self.full_range)
        )

    def test_green_monday(self):
        name = "Καθαρά Δευτέρα"
        self.assertHolidayName(
            name,
            "2020-03-02",
            "2021-03-15",
            "2022-03-07",
            "2023-02-27",
            "2024-03-18",
            "2025-03-03",
        )
        self.assertHolidayName(name, self.full_range)

    def test_greek_independence_day(self):
        self.assertHolidayName(
            "Ημέρα της Ελληνικής Ανεξαρτησίας", (f"{year}-03-25" for year in self.full_range)
        )

    def test_cyprus_national_day(self):
        self.assertHolidayName(
            "Εθνική Ημέρα Κύπρου", (f"{year}-04-01" for year in self.full_range)
        )

    def test_good_friday(self):
        name = "Μεγάλη Παρασκευή"
        self.assertHolidayName(
            name,
            "2020-04-17",
            "2021-04-30",
            "2022-04-22",
            "2023-04-14",
            "2024-05-03",
            "2025-04-18",
        )
        self.assertHolidayName(name, self.full_range)

    def test_holy_saturday(self):
        name = "Μεγάλο Σάββατο"
        self.assertNoHolidayName(name)
        self.assertOptionalHolidayName(
            name,
            "2020-04-18",
            "2021-05-01",
            "2022-04-23",
            "2023-04-15",
            "2024-05-04",
            "2025-04-19",
        )
        self.assertOptionalHolidayName(name, self.full_range)

    def test_easter_sunday(self):
        name = "Κυριακή του Πάσχα"
        self.assertHolidayName(
            name,
            "2020-04-19",
            "2021-05-02",
            "2022-04-24",
            "2023-04-16",
            "2024-05-05",
            "2025-04-20",
        )
        self.assertHolidayName(name, self.full_range)

    def test_easter_monday(self):
        name = "Δευτέρα της Διακαινησίμου"
        self.assertHolidayName(
            name,
            "2020-04-20",
            "2021-05-03",
            "2022-04-25",
            "2023-04-17",
            "2024-05-06",
            "2025-04-21",
        )
        self.assertHolidayName(name, self.full_range)

    def test_easter_tuesday(self):
        name = "Τρίτη της Διακαινησίμου"
        self.assertNoHolidayName(name)
        self.assertBankHolidayName(
            name,
            "2020-04-21",
            "2021-05-04",
            "2022-04-26",
            "2023-04-18",
            "2024-05-07",
            "2025-04-22",
        )
        self.assertBankHolidayName(name, self.full_range)

    def test_labor_day(self):
        self.assertHolidayName("Πρωτομαγιά", (f"{year}-05-01" for year in self.full_range))

    def test_whit_monday(self):
        name = "Δευτέρα του Αγίου Πνεύματος"
        self.assertHolidayName(
            name,
            "2020-06-08",
            "2021-06-21",
            "2022-06-13",
            "2023-06-05",
            "2024-06-24",
            "2025-06-09",
        )
        self.assertHolidayName(name, self.full_range)

    def test_assumption_day(self):
        self.assertHolidayName(
            "Κοίμηση της Θεοτόκου", (f"{year}-08-15" for year in self.full_range)
        )

    def test_cyprus_independence_day(self):
        name = "Ημέρα της Κυπριακής Ανεξαρτησίας"
        self.assertHolidayName(name, (f"{year}-10-01" for year in range(1979, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 1979))

    def test_ochi_day(self):
        self.assertHolidayName("Ημέρα του Όχι", (f"{year}-10-28" for year in self.full_range))

    def test_christmas_eve(self):
        name = "Παραμονή Χριστουγέννων"
        self.assertNoHolidayName(name)
        self.assertOptionalHolidayName(name, (f"{year}-12-24" for year in self.full_range))

    def test_christmas_day(self):
        self.assertHolidayName("Χριστούγεννα", (f"{year}-12-25" for year in self.full_range))

    def test_day_after_christmas(self):
        self.assertHolidayName(
            "Επομένη Χριστουγέννων", (f"{year}-12-26" for year in self.full_range)
        )

    def test_l10n_ar(self):
        self.assertLocalizedHolidays(
            "ar",
            ("2023-01-01", "رأس السنة الميلادية"),
            ("2023-01-06", "عيد الغطاس"),
            ("2023-02-27", "الاثنين الأخضر"),
            ("2023-03-25", "يوم استقلال اليونان"),
            ("2023-04-01", "اليوم الوطني القبرصي"),
            ("2023-04-14", "الجمعة العظيمة"),
            ("2023-04-15", "سبت النور"),
            ("2023-04-16", "أحد القيامة"),
            ("2023-04-17", "اثنين القيامة"),
            ("2023-04-18", "ثلاثاء القيامة"),
            ("2023-05-01", "عيد العمال"),
            ("2023-06-05", "اثنين الروح القدس"),
            ("2023-08-15", "رقاد السيدة العذراء"),
            ("2023-10-01", "يوم استقلال قبرص"),
            ("2023-10-28", "يوم الرفض (أوخي)"),
            ("2023-12-24", "ليلة عيد الميلاد"),
            ("2023-12-25", "عيد الميلاد"),
            ("2023-12-26", "اليوم التالي لعيد الميلاد"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2023-01-01", "Πρωτοχρονιά"),
            ("2023-01-06", "Ημέρα των Θεοφανίων"),
            ("2023-02-27", "Καθαρά Δευτέρα"),
            ("2023-03-25", "Ημέρα της Ελληνικής Ανεξαρτησίας"),
            ("2023-04-01", "Εθνική Ημέρα Κύπρου"),
            ("2023-04-14", "Μεγάλη Παρασκευή"),
            ("2023-04-15", "Μεγάλο Σάββατο"),
            ("2023-04-16", "Κυριακή του Πάσχα"),
            ("2023-04-17", "Δευτέρα της Διακαινησίμου"),
            ("2023-04-18", "Τρίτη της Διακαινησίμου"),
            ("2023-05-01", "Πρωτομαγιά"),
            ("2023-06-05", "Δευτέρα του Αγίου Πνεύματος"),
            ("2023-08-15", "Κοίμηση της Θεοτόκου"),
            ("2023-10-01", "Ημέρα της Κυπριακής Ανεξαρτησίας"),
            ("2023-10-28", "Ημέρα του Όχι"),
            ("2023-12-24", "Παραμονή Χριστουγέννων"),
            ("2023-12-25", "Χριστούγεννα"),
            ("2023-12-26", "Επομένη Χριστουγέννων"),
        )

    def test_l10n_en_cy(self):
        self.assertLocalizedHolidays(
            "en_CY",
            ("2023-01-01", "New Year's Day"),
            ("2023-01-06", "Epiphany"),
            ("2023-02-27", "Green Monday"),
            ("2023-03-25", "Greek Independence Day"),
            ("2023-04-01", "Cyprus National Day"),
            ("2023-04-14", "Good Friday"),
            ("2023-04-15", "Holy Saturday"),
            ("2023-04-16", "Easter Sunday"),
            ("2023-04-17", "Easter Monday"),
            ("2023-04-18", "Easter Tuesday"),
            ("2023-05-01", "Labour Day"),
            ("2023-06-05", "Pentecost"),
            ("2023-08-15", "Dormition of the Mother of God"),
            ("2023-10-01", "Cyprus Independence Day"),
            ("2023-10-28", "Ohi Day"),
            ("2023-12-24", "Christmas Eve"),
            ("2023-12-25", "Christmas Day"),
            ("2023-12-26", "Day After Christmas"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2023-01-01", "New Year's Day"),
            ("2023-01-06", "Epiphany"),
            ("2023-02-27", "Green Monday"),
            ("2023-03-25", "Greek Independence Day"),
            ("2023-04-01", "Cyprus National Day"),
            ("2023-04-14", "Good Friday"),
            ("2023-04-15", "Holy Saturday"),
            ("2023-04-16", "Easter Sunday"),
            ("2023-04-17", "Easter Monday"),
            ("2023-04-18", "Easter Tuesday"),
            ("2023-05-01", "Labor Day"),
            ("2023-06-05", "Pentecost Monday"),
            ("2023-08-15", "Dormition of the Mother of God"),
            ("2023-10-01", "Cyprus Independence Day"),
            ("2023-10-28", "Ohi Day"),
            ("2023-12-24", "Christmas Eve"),
            ("2023-12-25", "Christmas Day"),
            ("2023-12-26", "Day After Christmas"),
        )

    def test_l10n_tr(self):
        self.assertLocalizedHolidays(
            "tr",
            ("2023-01-01", "Yılbaşı"),
            ("2023-01-06", "Epifani Günü"),
            ("2023-02-27", "Temiz Pazartesi"),
            ("2023-03-25", "Yunanistan Bağımsızlık Günü"),
            ("2023-04-01", "Kıbrıs Ulusal Günü"),
            ("2023-04-14", "Kutsal Cuma"),
            ("2023-04-15", "Kutsal Cumartesi"),
            ("2023-04-16", "Paskalya Pazarı"),
            ("2023-04-17", "Paskalya Pazartesisi"),
            ("2023-04-18", "Paskalya Salısı"),
            ("2023-05-01", "İşçi Bayramı"),
            ("2023-06-05", "Kutsal Ruh Pazartesisi"),
            ("2023-08-15", "Meryem Ana'nın Uykuya Dalışı"),
            ("2023-10-01", "Kıbrıs Bağımsızlık Günü"),
            ("2023-10-28", "Ohi Günü"),
            ("2023-12-24", "Noel Arifesi"),
            ("2023-12-25", "Noel"),
            ("2023-12-26", "Noel'den Sonraki Gün"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2023-01-01", "Новий рік"),
            ("2023-01-06", "Богоявлення"),
            ("2023-02-27", "Чистий понеділок"),
            ("2023-03-25", "День незалежності Греції"),
            ("2023-04-01", "Національне свято Кіпру"),
            ("2023-04-14", "Страсна пʼятниця"),
            ("2023-04-15", "Велика субота"),
            ("2023-04-16", "Великдень"),
            ("2023-04-17", "Великодній понеділок"),
            ("2023-04-18", "Великодній вівторок"),
            ("2023-05-01", "День праці"),
            ("2023-06-05", "Другий день Пʼятидесятниці"),
            ("2023-08-15", "Успіння Пресвятої Богородиці"),
            ("2023-10-01", "День незалежності Кіпру"),
            ("2023-10-28", "День Охі"),
            ("2023-12-24", "Святий вечір"),
            ("2023-12-25", "Різдво Христове"),
            ("2023-12-26", "Другий день Різдва"),
        )
