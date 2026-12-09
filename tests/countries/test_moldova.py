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

from holidays.countries.moldova import Moldova
from tests.common import CommonCountryTests


class TestMoldova(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Moldova)

    def test_new_years_day(self):
        self.assertHolidayName("Anul Nou", (f"{year}-01-01" for year in self.full_range))

    def test_christmas_old_style(self):
        name_1991 = "Nașterea lui Iisus Hristos (Crăciunul)"
        name_2014 = "Nașterea lui Iisus Hristos (Crăciunul pe stil vechi)"
        self.assertHolidayName(
            name_1991,
            (f"{year}-01-07" for year in range(self.start_year, 2014)),
            (f"{year}-01-08" for year in range(self.start_year, 2014)),
        )
        self.assertHolidayName(
            name_2014,
            (f"{year}-01-07" for year in range(2014, self.end_year)),
            (f"{year}-01-08" for year in range(2014, self.end_year)),
        )
        self.assertNoHolidayName(name_1991, range(2014, self.end_year))
        self.assertNoHolidayName(name_2014, range(self.start_year, 2014))

    def test_womens_day(self):
        self.assertHolidayName(
            "Ziua internațională a femeii", (f"{year}-03-08" for year in self.full_range)
        )

    def test_easter(self):
        name = "Paștele"
        self.assertHolidayName(
            name,
            "2020-04-19",
            "2020-04-20",
            "2021-05-02",
            "2021-05-03",
            "2022-04-24",
            "2022-04-25",
            "2023-04-16",
            "2023-04-17",
            "2024-05-05",
            "2024-05-06",
            "2025-04-20",
            "2025-04-21",
        )
        self.assertHolidayName(name, self.full_range)
        self.assertHolidayNameCount(name, 2, self.full_range)

    def test_day_of_rejoicing(self):
        name = "Paștele blajinilor"
        self.assertHolidayName(
            name,
            "2020-04-27",
            "2021-05-10",
            "2022-05-02",
            "2023-04-24",
            "2024-05-13",
            "2025-04-28",
        )
        self.assertHolidayName(name, self.full_range)

    def test_labor_day(self):
        self.assertHolidayName(
            "Ziua internațională a solidarității oamenilor muncii",
            (f"{year}-05-01" for year in self.full_range),
        )

    def test_victory_day(self):
        name = "Ziua Victoriei și a comemorării eroilor căzuți pentru Independența Patriei"
        self.assertHolidayName(name, (f"{year}-05-09" for year in self.full_range))

    def test_europe_day(self):
        name = "Ziua Europei"
        self.assertHolidayName(name, (f"{year}-05-09" for year in range(2017, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2017))

    def test_childrens_day(self):
        name = "Ziua Ocrotirii Copilului"
        self.assertHolidayName(name, (f"{year}-06-01" for year in range(2016, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2016))

    def test_independence_day(self):
        self.assertHolidayName(
            "Ziua independenței Republicii Moldova", (f"{year}-08-27" for year in self.full_range)
        )

    def test_national_language_day(self):
        self.assertHolidayName("Limba noastră", (f"{year}-08-31" for year in self.full_range))

    def test_christmas_new_style(self):
        name = "Nașterea lui Iisus Hristos (Crăciunul pe stil nou)"
        self.assertHolidayName(name, (f"{year}-12-25" for year in range(2013, self.end_year)))
        self.assertNoHolidayName(name, range(self.start_year, 2013))

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2022-01-01", "Anul Nou"),
            ("2022-01-07", "Nașterea lui Iisus Hristos (Crăciunul pe stil vechi)"),
            ("2022-01-08", "Nașterea lui Iisus Hristos (Crăciunul pe stil vechi)"),
            ("2022-03-08", "Ziua internațională a femeii"),
            ("2022-04-24", "Paștele"),
            ("2022-04-25", "Paștele"),
            ("2022-05-01", "Ziua internațională a solidarității oamenilor muncii"),
            ("2022-05-02", "Paștele blajinilor"),
            (
                "2022-05-09",
                "Ziua Europei; Ziua Victoriei și a comemorării eroilor "
                "căzuți pentru Independența Patriei",
            ),
            ("2022-06-01", "Ziua Ocrotirii Copilului"),
            ("2022-08-27", "Ziua independenței Republicii Moldova"),
            ("2022-08-31", "Limba noastră"),
            ("2022-12-25", "Nașterea lui Iisus Hristos (Crăciunul pe stil nou)"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2022-01-01", "New Year's Day"),
            ("2022-01-07", "Christmas Day (by old style)"),
            ("2022-01-08", "Christmas Day (by old style)"),
            ("2022-03-08", "International Women's Day"),
            ("2022-04-24", "Easter"),
            ("2022-04-25", "Easter"),
            ("2022-05-01", "International Workers' Solidarity Day"),
            ("2022-05-02", "Day of Rejoicing"),
            (
                "2022-05-09",
                "Europe Day; Victory Day and Commemoration of the heroes "
                "fallen for Independence of Fatherland",
            ),
            ("2022-06-01", "International Children's Day"),
            ("2022-08-27", "Republic of Moldova Independence Day"),
            ("2022-08-31", "National Language Day"),
            ("2022-12-25", "Christmas Day (by new style)"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2022-01-01", "Новий рік"),
            ("2022-01-07", "Різдво Христове (за старим стилем)"),
            ("2022-01-08", "Різдво Христове (за старим стилем)"),
            ("2022-03-08", "Міжнародний жіночий день"),
            ("2022-04-24", "Великдень"),
            ("2022-04-25", "Великдень"),
            ("2022-05-01", "День міжнародної солідарності трудящих"),
            ("2022-05-02", "Проводи"),
            (
                "2022-05-09",
                "День Європи; День Перемоги та вшанування памʼяті героїв, "
                "полеглих за незалежність Батьківщини",
            ),
            ("2022-06-01", "День захисту дітей"),
            ("2022-08-27", "День незалежності Республіки Молдова"),
            ("2022-08-31", "День рідної мови"),
            ("2022-12-25", "Різдво Христове (за новим стилем)"),
        )
