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

from holidays.financial.toronto_stock_exchange import TorontoStockExchange
from tests.common import CommonFinancialTests


class TestTorontoStockExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(TorontoStockExchange)

    def test_special_holidays(self):
        self.assertHoliday("2008-12-17")

    def test_new_years_day(self):
        name = "New Year's Day"
        self.assertNonObservedHolidayName(name, (f"{year}-01-01" for year in self.full_range))
        self.assertHolidayName(
            name,
            "2005-01-03",
            "2006-01-02",
            "2011-01-03",
            "2012-01-02",
            "2017-01-02",
            "2022-01-03",
            "2023-01-02",
        )
        self.assertNoHoliday(
            "2005-01-01",
            "2006-01-01",
            "2011-01-01",
            "2012-01-01",
            "2017-01-01",
            "2022-01-01",
            "2023-01-01",
        )

    def test_family_day(self):
        name = "Family Day"
        self.assertHolidayName(
            name,
            "2020-02-17",
            "2021-02-15",
            "2022-02-21",
            "2023-02-20",
            "2024-02-19",
            "2025-02-17",
        )
        self.assertHolidayName(name, range(2008, self.end_year))
        self.assertNoHolidayName(name, range(self.start_year, 2008))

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
        )
        self.assertHolidayName(name, self.full_range)

    def test_victoria_day(self):
        name = "Victoria Day"
        self.assertHolidayName(
            name,
            "2020-05-18",
            "2021-05-24",
            "2022-05-23",
            "2023-05-22",
            "2024-05-20",
            "2025-05-19",
        )
        self.assertHolidayName(name, self.full_range)

    def test_canada_day(self):
        name = "Canada Day"
        self.assertNonObservedHolidayName(name, (f"{year}-07-01" for year in self.full_range))
        self.assertHolidayName(
            name,
            "2006-07-03",
            "2007-07-02",
            "2012-07-02",
            "2017-07-03",
            "2018-07-02",
            "2023-07-03",
        )
        self.assertNoHoliday(
            "2006-07-01",
            "2007-07-01",
            "2012-07-01",
            "2017-07-01",
            "2018-07-01",
            "2023-07-01",
        )

    def test_civic_holiday(self):
        name = "Civic Holiday"
        self.assertHolidayName(
            name,
            "2020-08-03",
            "2021-08-02",
            "2022-08-01",
            "2023-08-07",
            "2024-08-05",
            "2025-08-04",
        )
        self.assertHolidayName(name, self.full_range)

    def test_labor_day(self):
        name = "Labour Day"
        self.assertHolidayName(
            name,
            "2020-09-07",
            "2021-09-06",
            "2022-09-05",
            "2023-09-04",
            "2024-09-02",
            "2025-09-01",
        )
        self.assertHolidayName(name, self.full_range)

    def test_thanksgiving_day(self):
        name = "Thanksgiving Day"
        self.assertHolidayName(
            name,
            "2020-10-12",
            "2021-10-11",
            "2022-10-10",
            "2023-10-09",
            "2024-10-14",
            "2025-10-13",
        )
        self.assertHolidayName(name, self.full_range)

    def test_christmas_day(self):
        name = "Christmas Day"
        self.assertNonObservedHolidayName(name, (f"{year}-12-25" for year in self.full_range))
        self.assertHolidayName(
            name,
            "2004-12-27",
            "2005-12-27",
            "2010-12-27",
            "2011-12-26",
            "2016-12-26",
            "2021-12-27",
            "2022-12-26",
        )
        self.assertNoHoliday(
            "2004-12-25",
            "2005-12-25",
            "2010-12-25",
            "2011-12-25",
            "2016-12-25",
            "2021-12-25",
            "2022-12-25",
        )

    def test_boxing_day(self):
        name = "Boxing Day"
        self.assertNonObservedHolidayName(name, (f"{year}-12-26" for year in self.full_range))
        self.assertHolidayName(
            name,
            "2004-12-28",
            "2005-12-26",  # special case.
            "2009-12-28",
            "2010-12-28",
            "2011-12-27",
            "2015-12-28",
            "2016-12-27",
            "2020-12-28",
            "2021-12-28",
            "2022-12-27",
        )
        self.assertNoHoliday(
            "2004-12-26",
            "2009-12-26",
            "2010-12-26",
            "2015-12-26",
            "2020-12-26",
            "2021-12-26",
        )

    def test_christmas_eve_half_day(self):
        name = "Christmas Eve (markets close at 1:00 p.m. ET)"
        self.assertNoHolidayName(name)
        self.assertHalfDayHolidayName(
            name,
            "2020-12-24",
            "2021-12-24",
            "2024-12-24",
            "2025-12-24",
            "2026-12-24",
        )
        self.assertNoHalfDayHolidayName(
            name,
            "2022-12-24",
            "2023-12-24",
        )

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "New Year's Day"),
            ("2025-02-17", "Family Day"),
            ("2025-04-18", "Good Friday"),
            ("2025-05-19", "Victoria Day"),
            ("2025-07-01", "Canada Day"),
            ("2025-08-04", "Civic Holiday"),
            ("2025-09-01", "Labour Day"),
            ("2025-10-13", "Thanksgiving Day"),
            ("2025-12-25", "Christmas Day"),
            ("2025-12-26", "Boxing Day"),
        )

    def test_half_day_2025(self):
        self.assertHalfDayHolidaysInYear(
            2025,
            ("2025-12-24", "Christmas Eve (markets close at 1:00 p.m. ET)"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2008-01-01", "New Year's Day"),
            ("2008-02-18", "Family Day"),
            ("2008-03-21", "Good Friday"),
            ("2008-05-19", "Victoria Day"),
            ("2008-07-01", "Canada Day"),
            ("2008-08-04", "Civic Holiday"),
            ("2008-09-01", "Labour Day"),
            ("2008-10-13", "Thanksgiving Day"),
            ("2008-12-17", "Market Closed (Computer Failure)"),
            ("2008-12-24", "Christmas Eve (markets close at 1:00 p.m. ET)"),
            ("2008-12-25", "Christmas Day"),
            ("2008-12-26", "Boxing Day"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2008-01-01", "New Year's Day"),
            ("2008-02-18", "Family Day"),
            ("2008-03-21", "Good Friday"),
            ("2008-05-19", "Victoria Day"),
            ("2008-07-01", "Canada Day"),
            ("2008-08-04", "Civic Holiday"),
            ("2008-09-01", "Labor Day"),
            ("2008-10-13", "Thanksgiving Day"),
            ("2008-12-17", "Market Closed (Computer Failure)"),
            ("2008-12-24", "Christmas Eve (markets close at 1:00 p.m. ET)"),
            ("2008-12-25", "Christmas Day"),
            ("2008-12-26", "Boxing Day"),
        )

    def test_l10n_fr(self):
        self.assertLocalizedHolidays(
            "fr",
            ("2008-01-01", "Jour de l'an"),
            ("2008-02-18", "Fête de la famille"),
            ("2008-03-21", "Vendredi saint"),
            ("2008-05-19", "Fête de la Reine"),
            ("2008-07-01", "Fête du Canada"),
            ("2008-08-04", "Premier lundi d'août"),
            ("2008-09-01", "Fête du Travail"),
            ("2008-10-13", "Action de grâce"),
            ("2008-12-17", "Marché fermé (panne informatique)"),
            ("2008-12-24", "Veille de Noël (fermeture des marchés à 13h00 HE)"),
            ("2008-12-25", "Jour de Noël"),
            ("2008-12-26", "Boxing Day"),
        )

    def test_l10n_ar(self):
        self.assertLocalizedHolidays(
            "ar",
            ("2008-01-01", "يوم السنة الجديدة"),
            ("2008-02-18", "يوم العائلة"),
            ("2008-03-21", "الجمعة العظيمة"),
            ("2008-05-19", "يوم فيكتوريا"),
            ("2008-07-01", "يوم كندا"),
            ("2008-08-04", "عطلة المدنية"),
            ("2008-09-01", "عيد العمال"),
            ("2008-10-13", "عيد الشكر"),
            ("2008-12-17", "السوق مغلق (عطل في الكمبيوتر)"),
            ("2008-12-24", "عشية عيد الميلاد (تغلق الأسواق في الساعة 1:00 مساءً بالتوقيت الشرقي)"),
            ("2008-12-25", "عيد الميلاد"),
            ("2008-12-26", "يوم الملاكمة"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2008-01-01", "नव वर्ष दिवस"),
            ("2008-02-18", "परिवार दिवस"),
            ("2008-03-21", "गुड फ्राइडे"),
            ("2008-05-19", "विक्टोरिया दिवस"),
            ("2008-07-01", "कनाडा दिवस"),
            ("2008-08-04", "नागरिक अवकाश"),
            ("2008-09-01", "श्रम दिवस"),
            ("2008-10-13", "थैंक्सगिविंग डे"),
            ("2008-12-17", "बाज़ार बंद (कंप्यूटर विफलता)"),
            (
                "2008-12-24",
                "क्रिसमस की पूर्व संध्या (बाज़ार पूर्वी समयानुसार दोपहर 1:00 बजे बंद होते हैं)",
            ),
            ("2008-12-25", "क्रिसमस दिवस"),
            ("2008-12-26", "बॉक्सिंग डे"),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2008-01-01", "วันขึ้นปีใหม่"),
            ("2008-02-18", "วันครอบครัว"),
            ("2008-03-21", "วันศุกร์ประเสริฐ"),
            ("2008-05-19", "วันวิคตอเรีย"),
            ("2008-07-01", "วันชาติแคนาดา"),
            ("2008-08-04", "วันหยุดราชการ"),
            ("2008-09-01", "วันแรงงาน"),
            ("2008-10-13", "วันขอบคุณพระเจ้า"),
            ("2008-12-17", "ตลาดปิด (ระบบคอมพิวเตอร์ขัดข้อง)"),
            ("2008-12-24", "วันคริสต์มาสอีฟ (ตลาดปิดเวลา 13:00 น. ET)"),
            ("2008-12-25", "วันคริสต์มาส"),
            ("2008-12-26", "วันเปิดกล่องของขวัญ"),
        )

    def test_l10n_uk(self):
        self.assertLocalizedHolidays(
            "uk",
            ("2008-01-01", "Новий рік"),
            ("2008-02-18", "День родини"),
            ("2008-03-21", "Страсна пʼятниця"),
            ("2008-05-19", "День Вікторії"),
            ("2008-07-01", "День Канади"),
            ("2008-08-04", "Цивільне свято"),
            ("2008-09-01", "День праці"),
            ("2008-10-13", "День подяки"),
            ("2008-12-17", "Ринок зачинено (компʼютерний збій)"),
            ("2008-12-24", "Святий вечір (закриття ринків о 13:00 ET)"),
            ("2008-12-25", "Різдво Христове"),
            ("2008-12-26", "День подарунків"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2008-01-01", "نئے سال کا دن"),
            ("2008-02-18", "خاندانی دن"),
            ("2008-03-21", "گڈ فرائیڈے"),
            ("2008-05-19", "وکٹوریہ کا دن"),
            ("2008-07-01", "کینیڈا کا قومی دن"),
            ("2008-08-04", "شہری تعطیل"),
            ("2008-09-01", "یوم مزدور"),
            ("2008-10-13", "یوم تشکر"),
            ("2008-12-17", "مارکیٹ بند (کمپیوٹر کی خرابی)"),
            ("2008-12-24", "کرسمس کی شام (مارکیٹیں دوپہر 1:00 بجے ET بند ہوتی ہیں)"),
            ("2008-12-25", "کرسمس کا دن"),
            ("2008-12-26", "باکسنگ ڈے"),
        )
