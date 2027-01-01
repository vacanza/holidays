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

from holidays.financial.london_stock_exchange import LondonStockExchange
from tests.common import CommonFinancialTests


class TestLondonStockExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(LondonStockExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_weekend_holidays_are_not_trading_days(self):
        self.assertNoHoliday(
            "2020-12-26",
            "2021-12-25",
            "2021-12-26",
            "2022-01-01",
            "2022-12-25",
            "2023-01-01",
        )

    def test_christmas_eve(self):
        name = "Christmas Eve (markets close at 12:30pm)"
        self.assertNoHolidayName(name)
        self.assertHalfDayHolidayName(
            name,
            "2020-12-24",
            "2021-12-24",
            "2022-12-23",
            "2023-12-22",
            "2024-12-24",
            "2025-12-24",
        )
        self.assertHalfDayHolidayName(name, self.full_range)

    def test_new_years_eve(self):
        name = "New Year's Eve (markets close at 12:30pm)"
        self.assertNoHolidayName(name)
        self.assertHalfDayHolidayName(
            name,
            "2020-12-31",
            "2021-12-31",
            "2022-12-30",
            "2023-12-29",
            "2024-12-31",
            "2025-12-31",
        )
        self.assertHalfDayHolidayName(name, self.full_range)

    def test_2022(self):
        self.assertHolidaysInYear(
            2022,
            ("2022-01-03", "New Year's Day (observed)"),
            ("2022-04-15", "Good Friday"),
            ("2022-04-18", "Easter Monday"),
            ("2022-05-02", "May Day"),
            ("2022-06-02", "Spring Bank Holiday"),
            ("2022-06-03", "Platinum Jubilee of Elizabeth II"),
            ("2022-08-29", "Late Summer Bank Holiday"),
            ("2022-09-19", "State Funeral of Queen Elizabeth II"),
            ("2022-12-26", "Boxing Day"),
            ("2022-12-27", "Christmas Day (observed)"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2024-01-01", "New Year's Day"),
            ("2024-03-29", "Good Friday"),
            ("2024-04-01", "Easter Monday"),
            ("2024-05-06", "May Day"),
            ("2024-05-27", "Spring Bank Holiday"),
            ("2024-08-26", "Late Summer Bank Holiday"),
            ("2024-12-24", "Christmas Eve (markets close at 12:30pm)"),
            ("2024-12-25", "Christmas Day"),
            ("2024-12-26", "Boxing Day"),
            ("2024-12-31", "New Year's Eve (markets close at 12:30pm)"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2024-01-01", "New Year's Day"),
            ("2024-03-29", "Good Friday"),
            ("2024-04-01", "Easter Monday"),
            ("2024-05-06", "May Day"),
            ("2024-05-27", "Spring Bank Holiday"),
            ("2024-08-26", "Late Summer Bank Holiday"),
            ("2024-12-24", "Christmas Eve (markets close at 12:30pm)"),
            ("2024-12-25", "Christmas Day"),
            ("2024-12-26", "Boxing Day"),
            ("2024-12-31", "New Year's Eve (markets close at 12:30pm)"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2024-01-01", "नए साल का दिन"),
            ("2024-03-29", "गुड फ्राइडे"),
            ("2024-04-01", "ईस्टर सोमवार"),
            ("2024-05-06", "मई दिवस"),
            ("2024-05-27", "वसंत ऋतु बैंक अवकाश"),
            ("2024-08-26", "ग्रीष्म ऋतु के अंत का बैंक अवकाश"),
            ("2024-12-24", "क्रिसमस की पूर्व संध्या (बाज़ार दोपहर 12:30 बजे बंद होते हैं)"),
            ("2024-12-25", "क्रिसमस"),
            ("2024-12-26", "बॉक्सिंग डे"),
            ("2024-12-31", "नववर्ष की पूर्व संध्या (बाज़ार दोपहर 12:30 बजे बंद होते हैं)"),
        )

    def test_l10n_te(self):
        self.assertLocalizedHolidays(
            "te",
            ("2024-01-01", "కొత్త సంవత్సరం రోజు"),
            ("2024-03-29", "గుడ్ ఫ్రైడే"),
            ("2024-04-01", "ఈస్టర్ సోమవారం"),
            ("2024-05-06", "మే దినోత్సవం"),
            ("2024-05-27", "వసంత బ్యాంక్ సెలవు"),
            (
                "2024-08-26",
                "వేసవి ముగింపు బ్యాంక్ సెలవు",
            ),
            (
                "2024-12-24",
                "క్రిస్మస్ ముందు రోజు (మధ్యాహ్నం 12:30 గంటలకు "
                "మార్కెట్లు మూసివేయబడతాయి)",
            ),
            ("2024-12-25", "క్రిస్మస్ దినం"),
            ("2024-12-26", "బాక్సింగ్ డే"),
            (
                "2024-12-31",
                "కొత్త సంవత్సరం ముందు రోజు (మధ్యాహ్నం 12:30 గంటలకు "
                "మార్కెట్లు మూసివేయబడతాయి)",
            ),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2024-01-01", "วันขึ้นปีใหม่"),
            ("2024-03-29", "วันศุกร์ประเสริฐ"),
            ("2024-04-01", "วันจันทร์อีสเตอร์"),
            ("2024-05-06", "วันเมย์เดย์"),
            ("2024-05-27", "วันหยุดฤดูใบไม้ผลิของธนาคาร"),
            ("2024-08-26", "วันหยุดช่วงปลายฤดูร้อนของธนาคาร"),
            ("2024-12-24", "วันคริสต์มาสอีฟ (ตลาดปิดเวลา 12:30 น.)"),
            ("2024-12-25", "วันคริสต์มาส"),
            ("2024-12-26", "วันเปิดกล่องของขวัญ"),
            ("2024-12-31", "วันสิ้นปี (ตลาดปิดเวลา 12:30 น.)"),
        )

    def test_l10n_ur_pk(self):
        self.assertLocalizedHolidays(
            "ur_PK",
            ("2024-01-01", "نئے سال کا دن"),
            ("2024-03-29", "گڈ فرائیڈے"),
            ("2024-04-01", "ایسٹر پیر"),
            ("2024-05-06", "یوم مئی"),
            ("2024-05-27", "موسم بہار کی بینک تعطیل"),
            ("2024-08-26", "موسم گرما کے آخر کی بینک تعطیل"),
            ("2024-12-24", "کرسمس کی شام (مارکیٹیں دوپہر 12:30 بجے بند ہوتی ہیں)"),
            ("2024-12-25", "کرسمس کا دن"),
            ("2024-12-26", "باکسنگ ڈے"),
            ("2024-12-31", "نئے سال کی شام (مارکیٹیں دوپہر 12:30 بجے بند ہوتی ہیں)"),
        )
