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

from holidays.financial.japan_exchange import JapanExchange
from tests.common import CommonFinancialTests


class TestJapanExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(JapanExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_first_trading_day_of_the_year(self):
        name = "大発会"
        self.assertNoHolidayName(name)
        self.assertHalfDayHolidayName(
            name,
            "1986-01-04",
            "1987-01-05",
            "1988-01-04",
            "2001-01-04",
            "2002-01-04",
            "2003-01-06",
            "2004-01-05",
            "2005-01-04",
            "2006-01-04",
            "2007-01-04",
            "2008-01-04",
            "2009-01-05",
        )
        self.assertHalfDayHolidayName(name, range(self.start_year, 2010))
        self.assertNoHalfDayHolidayName(name, range(2010, self.end_year))

    def test_last_trading_day_of_the_year(self):
        name = "大納会"
        self.assertNoHolidayName(name)
        self.assertHalfDayHolidayName(
            name,
            "1986-12-27",
            "1987-12-28",
            "1988-12-28",
            "1989-12-29",
            "2000-12-29",
            "2001-12-28",
            "2002-12-30",
            "2003-12-30",
            "2004-12-30",
            "2005-12-30",
            "2006-12-29",
            "2007-12-28",
            "2008-12-30",
        )
        self.assertHalfDayHolidayName(name, range(self.start_year, 2009))
        self.assertNoHalfDayHolidayName(name, range(2009, self.end_year))

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2008-01-01", "元日; 銀行休業日"),
            ("2008-01-02", "銀行休業日"),
            ("2008-01-03", "銀行休業日"),
            ("2008-01-04", "大発会"),
            ("2008-01-14", "成人の日"),
            ("2008-02-11", "建国記念の日"),
            ("2008-03-20", "春分の日"),
            ("2008-04-29", "昭和の日"),
            ("2008-05-03", "憲法記念日"),
            ("2008-05-04", "みどりの日"),
            ("2008-05-05", "こどもの日"),
            ("2008-05-06", "振替休日"),
            ("2008-07-21", "海の日"),
            ("2008-09-15", "敬老の日"),
            ("2008-09-23", "秋分の日"),
            ("2008-10-13", "体育の日"),
            ("2008-11-03", "文化の日"),
            ("2008-11-23", "勤労感謝の日"),
            ("2008-11-24", "振替休日"),
            ("2008-12-23", "天皇誕生日"),
            ("2008-12-30", "大納会"),
            ("2008-12-31", "銀行休業日"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2008-01-01", "Bank Holiday; New Year's Day"),
            ("2008-01-02", "Bank Holiday"),
            ("2008-01-03", "Bank Holiday"),
            ("2008-01-04", "First Trading Day of the Year"),
            ("2008-01-14", "Coming of Age Day"),
            ("2008-02-11", "Foundation Day"),
            ("2008-03-20", "Vernal Equinox Day"),
            ("2008-04-29", "Showa Day"),
            ("2008-05-03", "Constitution Day"),
            ("2008-05-04", "Greenery Day"),
            ("2008-05-05", "Children's Day"),
            ("2008-05-06", "Substitute Holiday"),
            ("2008-07-21", "Marine Day"),
            ("2008-09-15", "Respect for the Aged Day"),
            ("2008-09-23", "Autumnal Equinox Day"),
            ("2008-10-13", "Physical Education Day"),
            ("2008-11-03", "Culture Day"),
            ("2008-11-23", "Labor Thanksgiving Day"),
            ("2008-11-24", "Substitute Holiday"),
            ("2008-12-23", "Emperor's Birthday"),
            ("2008-12-30", "Last Trading Day of the Year"),
            ("2008-12-31", "Bank Holiday"),
        )

    def test_l10n_ko(self):
        self.assertLocalizedHolidays(
            "ko",
            ("2008-01-01", "새해 첫날; 은행 휴무일"),
            ("2008-01-02", "은행 휴무일"),
            ("2008-01-03", "은행 휴무일"),
            ("2008-01-04", "대발회"),
            ("2008-01-14", "성인의 날"),
            ("2008-02-11", "건국기념일"),
            ("2008-03-20", "춘분의 날"),
            ("2008-04-29", "쇼와의 날"),
            ("2008-05-03", "헌법 기념일"),
            ("2008-05-04", "녹색의 날"),
            ("2008-05-05", "어린이날"),
            ("2008-05-06", "대체 휴일"),
            ("2008-07-21", "바다의 날"),
            ("2008-09-15", "경로의 날"),
            ("2008-09-23", "추분의 날"),
            ("2008-10-13", "체육의 날"),
            ("2008-11-03", "문화의 날"),
            ("2008-11-23", "근로감사의 날"),
            ("2008-11-24", "대체 휴일"),
            ("2008-12-23", "천황탄생일"),
            ("2008-12-30", "대납회"),
            ("2008-12-31", "은행 휴무일"),
        )

    def test_l10n_mr(self):
        self.assertLocalizedHolidays(
            "mr",
            ("2008-01-01", "नवीन वर्षाचा दिवस; बँक सुट्टी"),
            ("2008-01-02", "बँक सुट्टी"),
            ("2008-01-03", "बँक सुट्टी"),
            ("2008-01-04", "वर्षाचा पहिला व्यवहार दिवस"),
            ("2008-01-14", "प्रौढत्व दिन"),
            ("2008-02-11", "राष्ट्रीय स्थापना दिन"),
            ("2008-03-20", "वसंत संपात दिन"),
            ("2008-04-29", "शोवा दिन"),
            ("2008-05-03", "संविधान दिन"),
            ("2008-05-04", "हरित दिन"),
            ("2008-05-05", "बाल दिन"),
            ("2008-05-06", "पर्यायी सुट्टी"),
            ("2008-07-21", "समुद्र दिन"),
            ("2008-09-15", "ज्येष्ठ नागरिक आदर दिन"),
            ("2008-09-23", "शरद संपात दिन"),
            ("2008-10-13", "शारीरिक शिक्षण दिन"),
            ("2008-11-03", "संस्कृती दिन"),
            ("2008-11-23", "कामगार आभार दिन"),
            ("2008-11-24", "पर्यायी सुट्टी"),
            ("2008-12-23", "सम्राटाचा वाढदिवस"),
            ("2008-12-30", "वर्षाचा शेवटचा व्यवहार दिवस"),
            ("2008-12-31", "बँक सुट्टी"),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2008-01-01", "วันขึ้นปีใหม่; วันหยุดธนาคาร"),
            ("2008-01-02", "วันหยุดธนาคาร"),
            ("2008-01-03", "วันหยุดธนาคาร"),
            ("2008-01-04", "วันทำการซื้อขายวันแรกของปี"),
            ("2008-01-14", "วันฉลองบรรลุนิติภาวะ"),
            ("2008-02-11", "วันชาติญี่ปุ่น"),
            ("2008-03-20", "วันวสันตวิษุวัต"),
            ("2008-04-29", "วันโชวะ"),
            ("2008-05-03", "วันรัฐธรรมนูญ"),
            ("2008-05-04", "วันพฤกษชาติ"),
            ("2008-05-05", "วันเด็กแห่งชาติ"),
            ("2008-05-06", "วันหยุดชดเชย"),
            ("2008-07-21", "วันแห่งทะเล"),
            ("2008-09-15", "วันเคารพผู้สูงอายุ"),
            ("2008-09-23", "วันศารทวิษุวัต"),
            ("2008-10-13", "วันพลศึกษา"),
            ("2008-11-03", "วันวัฒนธรรม"),
            ("2008-11-23", "วันขอบคุณแรงงาน"),
            ("2008-11-24", "วันหยุดชดเชย"),
            ("2008-12-23", "วันคล้ายวันพระราชสมภพ สมเด็จพระจักรพรรดินารุฮิโตะ"),
            ("2008-12-30", "วันทำการซื้อขายวันสุดท้ายของปี"),
            ("2008-12-31", "วันหยุดธนาคาร"),
        )

    def test_l10n_vi(self):
        self.assertLocalizedHolidays(
            "vi",
            ("2008-01-01", "Ngày nghỉ ngân hàng; Tết Dương lịch"),
            ("2008-01-02", "Ngày nghỉ ngân hàng"),
            ("2008-01-03", "Ngày nghỉ ngân hàng"),
            ("2008-01-04", "Ngày giao dịch đầu tiên của năm"),
            ("2008-01-14", "Ngày Thành nhân"),
            ("2008-02-11", "Ngày Kỷ niệm thành lập đất nước"),
            ("2008-03-20", "Ngày Xuân phân"),
            ("2008-04-29", "Ngày Showa"),
            ("2008-05-03", "Ngày Hiến pháp"),
            ("2008-05-04", "Ngày Xanh"),
            ("2008-05-05", "Ngày Thiếu nhi"),
            ("2008-05-06", "Ngày nghỉ bù"),
            ("2008-07-21", "Ngày của Biển"),
            ("2008-09-15", "Ngày Kính lão"),
            ("2008-09-23", "Ngày Thu phân"),
            ("2008-10-13", "Ngày Thể dục"),
            ("2008-11-03", "Ngày Văn hóa"),
            ("2008-11-23", "Ngày Cảm tạ Lao động"),
            ("2008-11-24", "Ngày nghỉ bù"),
            ("2008-12-23", "Sinh nhật Nhật hoàng"),
            ("2008-12-30", "Ngày giao dịch cuối cùng của năm"),
            ("2008-12-31", "Ngày nghỉ ngân hàng"),
        )

    def test_l10n_zh_tw(self):
        self.assertLocalizedHolidays(
            "zh_TW",
            ("2008-01-01", "元旦; 銀行休業日"),
            ("2008-01-02", "銀行休業日"),
            ("2008-01-03", "銀行休業日"),
            ("2008-01-04", "新年首個交易日"),
            ("2008-01-14", "成人之日"),
            ("2008-02-11", "建國紀念日"),
            ("2008-03-20", "春分之日"),
            ("2008-04-29", "昭和之日"),
            ("2008-05-03", "憲法紀念日"),
            ("2008-05-04", "綠之日"),
            ("2008-05-05", "兒童節"),
            ("2008-05-06", "補假"),
            ("2008-07-21", "海之日"),
            ("2008-09-15", "敬老之日"),
            ("2008-09-23", "秋分之日"),
            ("2008-10-13", "體育日"),
            ("2008-11-03", "文化之日"),
            ("2008-11-23", "勤勞感謝日"),
            ("2008-11-24", "補假"),
            ("2008-12-23", "天皇誕生日"),
            ("2008-12-30", "年終最後交易日"),
            ("2008-12-31", "銀行休業日"),
        )
