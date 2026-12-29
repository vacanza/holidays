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

from holidays.financial.nasdaq_riga import NasdaqRiga
from tests.common import CommonFinancialTests


class TestNasdaqRiga(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(NasdaqRiga)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_ascension_day(self):
        name = "Debesbraukšanas diena"
        self.assertHolidayName(
            name,
            "2021-05-13",
            "2022-05-26",
            "2023-05-18",
            "2024-05-09",
            "2025-05-29",
            "2026-05-14",
        )
        self.assertHolidayName(name, self.full_range)

    def test_weekend_workdays_closed(self):
        self.assertEqual(len(self.holidays.weekend_workdays), 0)
        for dt in (
            "2021-05-08",
            "2023-05-20",
            "2024-12-14",
            "2025-05-10",
            "2026-01-17",
        ):
            self.assertFalse(self.holidays.is_working_day(dt))

    def test_2023(self):
        self.assertHolidaysInYear(
            2023,
            ("2023-04-07", "Lielā Piektdiena"),
            ("2023-04-10", "Otrās Lieldienas"),
            (
                "2023-05-01",
                "Darba svētki; Latvijas Republikas Satversmes sapulces sasaukšanas diena",
            ),
            ("2023-05-04", "Latvijas Republikas Neatkarības atjaunošanas diena"),
            ("2023-05-05", "Brīvdiena (pārcelta no 20.05.2023)"),
            ("2023-05-18", "Debesbraukšanas diena"),
            ("2023-06-23", "Līgo diena"),
            ("2023-07-10", "Vispārējo latviešu Dziesmu un deju svētku noslēguma diena"),
            ("2023-11-20", "Latvijas Republikas Proklamēšanas diena (brīvdiena)"),
            ("2023-12-25", "Pirmie Ziemassvētki"),
            ("2023-12-26", "Otrie Ziemassvētki"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "Jaungada diena"),
            ("2026-01-02", "Brīvdiena (pārcelta no 17.01.2026)"),
            ("2026-04-03", "Lielā Piektdiena"),
            ("2026-04-06", "Otrās Lieldienas"),
            (
                "2026-05-01",
                "Darba svētki; Latvijas Republikas Satversmes sapulces sasaukšanas diena",
            ),
            ("2026-05-04", "Latvijas Republikas Neatkarības atjaunošanas diena"),
            ("2026-05-14", "Debesbraukšanas diena"),
            ("2026-06-22", "Brīvdiena (pārcelta no 27.06.2026)"),
            ("2026-06-23", "Līgo diena"),
            ("2026-06-24", "Jāņu diena"),
            ("2026-11-18", "Latvijas Republikas Proklamēšanas diena"),
            ("2026-12-24", "Ziemassvētku vakars"),
            ("2026-12-25", "Pirmie Ziemassvētki"),
            ("2026-12-31", "Vecgada diena"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2025-01-01", "Jaungada diena"),
            ("2025-04-18", "Lielā Piektdiena"),
            ("2025-04-21", "Otrās Lieldienas"),
            (
                "2025-05-01",
                "Darba svētki; Latvijas Republikas Satversmes sapulces sasaukšanas diena",
            ),
            ("2025-05-02", "Brīvdiena (pārcelta no 10.05.2025)"),
            ("2025-05-05", "Latvijas Republikas Neatkarības atjaunošanas diena (brīvdiena)"),
            ("2025-05-29", "Debesbraukšanas diena"),
            ("2025-06-23", "Līgo diena"),
            ("2025-06-24", "Jāņu diena"),
            ("2025-11-17", "Brīvdiena (pārcelta no 08.11.2025)"),
            ("2025-11-18", "Latvijas Republikas Proklamēšanas diena"),
            ("2025-12-24", "Ziemassvētku vakars"),
            ("2025-12-25", "Pirmie Ziemassvētki"),
            ("2025-12-26", "Otrie Ziemassvētki"),
            ("2025-12-31", "Vecgada diena"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2025-01-01", "New Year's Day"),
            ("2025-04-18", "Good Friday"),
            ("2025-04-21", "Easter Monday"),
            ("2025-05-01", "Constitutional Assembly Convocation Day; Labor Day"),
            ("2025-05-02", "Day off (substituted from 05/10/2025)"),
            ("2025-05-05", "Restoration of Independence Day (observed)"),
            ("2025-05-29", "Ascension Day"),
            ("2025-06-23", "Midsummer Eve"),
            ("2025-06-24", "Midsummer Day"),
            ("2025-11-17", "Day off (substituted from 11/08/2025)"),
            ("2025-11-18", "Republic of Latvia Proclamation Day"),
            ("2025-12-24", "Christmas Eve"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Second Day of Christmas"),
            ("2025-12-31", "New Year's Eve"),
        )

    def test_l10n_ru(self):
        self.assertLocalizedHolidays(
            "ru",
            ("2025-01-01", "Новый год"),
            ("2025-04-18", "Страстная пятница"),
            ("2025-04-21", "Пасхальный понедельник"),
            (
                "2025-05-01",
                "День созыва Учредительного собрания Латвийской Республики; День труда",
            ),
            ("2025-05-02", "Выходной (перенесено с 10.05.2025)"),
            ("2025-05-05", "День восстановления независимости Латвийской Республики (выходной)"),
            ("2025-05-29", "Вознесение Господне"),
            ("2025-06-23", "Лиго"),
            ("2025-06-24", "Янов день"),
            ("2025-11-17", "Выходной (перенесено с 08.11.2025)"),
            ("2025-11-18", "День провозглашения Латвийской Республики"),
            ("2025-12-24", "Рождественский сочельник"),
            ("2025-12-25", "Рождество Христово"),
            ("2025-12-26", "Второй день Рождества"),
            ("2025-12-31", "Канун Нового года"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2025-01-01", "Новий рік"),
            ("2025-04-18", "Страсна пʼятниця"),
            ("2025-04-21", "Великодній понеділок"),
            (
                "2025-05-01",
                "День праці; День скликання Конституційних зборів Латвійської Республіки",
            ),
            ("2025-05-02", "Вихідний день (перенесено з 10.05.2025)"),
            ("2025-05-05", "День відновлення незалежности Латвійської Республіки (вихідний)"),
            ("2025-05-29", "Вознесіння Господнє"),
            ("2025-06-23", "Ліго"),
            ("2025-06-24", "Янів день"),
            ("2025-11-17", "Вихідний день (перенесено з 08.11.2025)"),
            ("2025-11-18", "День проголошення Латвійської Республіки"),
            ("2025-12-24", "Святий вечір"),
            ("2025-12-25", "Різдво Христове"),
            ("2025-12-26", "Другий день Різдва"),
            ("2025-12-31", "Переддень Нового року"),
        )
