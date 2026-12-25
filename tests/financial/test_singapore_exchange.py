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

from holidays.financial.singapore_exchange import SingaporeExchange
from tests.common import CommonFinancialTests


class TestSingaporeExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        cls.full_range = range(2000, 2027)
        super().setUpClass(SingaporeExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_christmas_eve(self):
        name = "Christmas Eve (markets close at 12:00 p.m. SGT)"
        years_absent = {2000, 2005, 2006, 2011, 2016, 2017, 2022, 2023}
        self.assertNoHolidayName(name)
        self.assertNoHalfDayHolidayName(name, (f"{year}-12-24" for year in years_absent))
        self.assertHalfDayNonObservedHolidayName(
            name, (f"{year}-12-24" for year in self.full_range if year not in years_absent)
        )

    def test_new_years_eve(self):
        name = "New Year's Eve (markets close at 12:00 p.m. SGT)"
        years_absent = {2000, 2005, 2006, 2011, 2016, 2017, 2022, 2023}
        self.assertNoHolidayName(name)
        self.assertNoHalfDayHolidayName(name, (f"{year}-12-31" for year in years_absent))
        self.assertHalfDayNonObservedHolidayName(
            name, (f"{year}-12-31" for year in self.full_range if year not in years_absent)
        )

    def test_chinese_new_years_eve(self):
        name = "Chinese New Year's Eve (markets close at 12:00 p.m. SGT)"
        self.assertNoHolidayName(name)
        self.assertHalfDayHolidayName(
            name,
            "2020-01-24",
            "2021-02-11",
            "2022-01-31",
            "2024-02-09",
            "2025-01-28",
            "2026-02-16",
        )
        self.assertNoHalfDayHolidayName(
            name,
            "2023-01-21",
        )

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "New Year's Day"),
            ("2025-01-29", "Chinese New Year"),
            ("2025-01-30", "Chinese New Year"),
            ("2025-03-31", "Hari Raya Puasa"),
            ("2025-04-18", "Good Friday"),
            ("2025-05-01", "Labour Day"),
            ("2025-05-12", "Vesak Day"),
            ("2025-10-20", "Deepavali"),
            ("2025-12-25", "Christmas Day"),
        )

    def test_half_day_2025(self):
        self.assertHalfDayHolidaysInYear(
            2025,
            ("2025-01-28", "Chinese New Year's Eve (markets close at 12:00 p.m. SGT)"),
            ("2025-12-24", "Christmas Eve (markets close at 12:00 p.m. SGT)"),
            ("2025-12-31", "New Year's Eve (markets close at 12:00 p.m. SGT)"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2024-01-01", "New Year's Day"),
            ("2024-02-09", "Chinese New Year's Eve (markets close at 12:00 p.m. SGT)"),
            ("2024-02-12", "Chinese New Year"),
            ("2024-03-29", "Good Friday"),
            ("2024-04-10", "Hari Raya Puasa"),
            ("2024-05-01", "Labour Day"),
            ("2024-05-22", "Vesak Day"),
            ("2024-06-17", "Hari Raya Haji"),
            ("2024-08-09", "National Day"),
            ("2024-10-31", "Deepavali"),
            ("2024-12-24", "Christmas Eve (markets close at 12:00 p.m. SGT)"),
            ("2024-12-25", "Christmas Day"),
            ("2024-12-31", "New Year's Eve (markets close at 12:00 p.m. SGT)"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2024-01-01", "New Year's Day"),
            ("2024-02-09", "Chinese New Year's Eve (markets close at 12:00 p.m. SGT)"),
            ("2024-02-12", "Chinese New Year"),
            ("2024-03-29", "Good Friday"),
            ("2024-04-10", "Eid al-Fitr"),
            ("2024-05-01", "Labor Day"),
            ("2024-05-22", "Vesak Day"),
            ("2024-06-17", "Eid al-Adha"),
            ("2024-08-09", "National Day"),
            ("2024-10-31", "Diwali"),
            ("2024-12-24", "Christmas Eve (markets close at 12:00 p.m. SGT)"),
            ("2024-12-25", "Christmas Day"),
            ("2024-12-31", "New Year's Eve (markets close at 12:00 p.m. SGT)"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2024-01-01", "नए साल का दिन"),
            (
                "2024-02-09",
                "चीनी वसंत उत्सव की पूर्व संध्या (बाज़ार सिंगापुर समयानुसार दोपहर 12:00 बजे बंद होते हैं)",
            ),
            ("2024-02-12", "चीनी वसंत उत्सव"),
            ("2024-03-29", "गुड फ्राइडे"),
            ("2024-04-10", "ईद-उल-फितर"),
            ("2024-05-01", "मजदूर दिवस"),
            ("2024-05-22", "बुद्ध पूर्णिमा"),
            ("2024-06-17", "ईद-उल-अज़हा"),
            ("2024-08-09", "राष्ट्रीय दिवस"),
            ("2024-10-31", "दिवाली"),
            (
                "2024-12-24",
                "क्रिसमस की पूर्व संध्या (बाज़ार सिंगापुर समयानुसार दोपहर 12:00 बजे बंद होते हैं)",
            ),
            ("2024-12-25", "क्रिसमस"),
            (
                "2024-12-31",
                "नववर्ष की पूर्व संध्या (बाज़ार सिंगापुर समयानुसार दोपहर 12:00 बजे बंद होते हैं)",
            ),
        )

    def test_l10n_kn(self):
        self.assertLocalizedHolidays(
            "kn",
            ("2024-01-01", "ಹೊಸ ವರ್ಷದ ದಿನ"),
            (
                "2024-02-09",
                "ಚೀನೀ ಹೊಸ ವರ್ಷದ ಈವ್ (ಮಾರುಕಟ್ಟೆಗಳು ಮಧ್ಯಾಹ್ನ 12:00ಕ್ಕೆ SGT ಸಮಯದಲ್ಲಿ ಮುಚ್ಚುತ್ತವೆ)",
            ),
            ("2024-02-12", "ಚೀನೀ ಹೊಸ ವರ್ಷ"),
            ("2024-03-29", "ಗುಡ್ ಫ್ರೈಡೆ"),
            ("2024-04-10", "ಈದ್ ಅಲ್-ಫಿತರ್"),
            ("2024-05-01", "ಕಾರ್ಮಿಕರ ದಿನ"),
            ("2024-05-22", "ಬುದ್ಧ ಪೂರ್ಣಿಮೆ"),
            ("2024-06-17", "ಈದ್ ಅಲ್-ಅಧಾ"),
            ("2024-08-09", "ರಾಷ್ಟ್ರೀಯ ದಿನ"),
            ("2024-10-31", "ದೀಪಾವಳಿ"),
            (
                "2024-12-24",
                "ಕ್ರಿಸ್ಮಸ್ ಈವ್ (ಮಾರುಕಟ್ಟೆಗಳು ಮಧ್ಯಾಹ್ನ 12:00ಕ್ಕೆ SGT ಸಮಯದಲ್ಲಿ ಮುಚ್ಚುತ್ತವೆ)",
            ),
            ("2024-12-25", "ಕ್ರಿಸ್ಮಸ್ ದಿನ"),
            (
                "2024-12-31",
                "ಹೊಸ ವರ್ಷದ ಈವ್ (ಮಾರುಕಟ್ಟೆಗಳು ಮಧ್ಯಾಹ್ನ 12:00ಕ್ಕೆ SGT ಸಮಯದಲ್ಲಿ ಮುಚ್ಚುತ್ತವೆ)",
            ),
        )

    def test_l10n_mr(self):
        self.assertLocalizedHolidays(
            "mr",
            ("2024-01-01", "नवीन वर्षाचा दिवस"),
            ("2024-02-09", "चिनी नववर्षाची पूर्वसंध्या (बाजार दुपारी 12:00 वाजता SGT बंद होतात)"),
            ("2024-02-12", "चिनी नववर्ष"),
            ("2024-03-29", "गुड फ्रायडे"),
            ("2024-04-10", "ईद-उल-फितर"),
            ("2024-05-01", "कामगार दिन"),
            ("2024-05-22", "बुद्ध पौर्णिमा"),
            ("2024-06-17", "ईद-उल-अज़हा"),
            ("2024-08-09", "राष्ट्रीय दिन"),
            ("2024-10-31", "दिवाळी"),
            ("2024-12-24", "ख्रिसमसची पूर्वसंध्या (बाजार दुपारी 12:00 वाजता SGT बंद होतात)"),
            ("2024-12-25", "ख्रिसमस"),
            ("2024-12-31", "नवीन वर्षाची पूर्वसंध्या (बाजार दुपारी 12:00 वाजता SGT बंद होतात)"),
        )

    def test_l10n_ml(self):
        self.assertLocalizedHolidays(
            "ml",
            ("2024-01-01", "പുതുവത്സര ദിനം"),
            (
                "2024-02-09",
                "ചൈനീസ് പുതുവത്സരത്തലേന്ന് (സിംഗപ്പൂർ പ്രാദേശിക സമയം ഉച്ചയ്ക്ക് 12:00-ന് വിപണി അടയ്ക്കും)",
            ),
            ("2024-02-12", "ചൈനീസ് പുതുവത്സരം"),
            ("2024-03-29", "ദുഃഖവെള്ളി"),
            ("2024-04-10", "ചെറിയ പെരുന്നാൾ"),
            ("2024-05-01", "തൊഴിലാളി ദിനം"),
            ("2024-05-22", "വെസാക് ദിനം"),
            ("2024-06-17", "ബലിപെരുന്നാൾ"),
            ("2024-08-09", "ദേശീയ ദിനം"),
            ("2024-10-31", "ദീപാവലി"),
            (
                "2024-12-24",
                "ക്രിസ്മസ് തലേന്ന് (സിംഗപ്പൂർ പ്രാദേശിക സമയം ഉച്ചയ്ക്ക് 12:00-ന് വിപണി അടയ്ക്കും)",
            ),
            ("2024-12-25", "ക്രിസ്മസ് ദിനം"),
            (
                "2024-12-31",
                "പുതുവത്സരത്തലേന്ന് (സിംഗപ്പൂർ പ്രാദേശിക സമയം ഉച്ചയ്ക്ക് 12:00-ന് വിപണി അടയ്ക്കും)",
            ),
        )

    def test_l10n_ms(self):
        self.assertLocalizedHolidays(
            "ms",
            ("2024-01-01", "Hari Tahun Baru"),
            ("2024-02-09", "Malam Tahun Baru Cina (pasaran ditutup pada 12:00 tengah hari SGT)"),
            ("2024-02-12", "Tahun Baru Cina"),
            ("2024-03-29", "Jumaat Agung"),
            ("2024-04-10", "Hari Raya Puasa"),
            ("2024-05-01", "Hari Buruh"),
            ("2024-05-22", "Hari Vesak"),
            ("2024-06-17", "Hari Raya Haji"),
            ("2024-08-09", "Hari Kebangsaan"),
            ("2024-10-31", "Hari Deepavali"),
            ("2024-12-24", "Malam Krismas (pasaran ditutup pada 12:00 tengah hari SGT)"),
            ("2024-12-25", "Hari Krismas"),
            ("2024-12-31", "Malam Tahun Baru (pasaran ditutup pada 12:00 tengah hari SGT)"),
        )

    def test_l10n_ta(self):
        self.assertLocalizedHolidays(
            "ta",
            ("2024-01-01", "புத்தாண்டு தினம்"),
            ("2024-02-09", "சீனப் புத்தாண்டு முன்தினம் (சந்தைகள் 12:00 SGT-க்கு மூடப்படும்)"),
            ("2024-02-12", "சீனப் புத்தாண்டு"),
            ("2024-03-29", "புனித வெள்ளி"),
            ("2024-04-10", "ஹரி ராயா புவாசா"),
            ("2024-05-01", "தொழிலாளர் தினம்"),
            ("2024-05-22", "விசாக தினம்"),
            ("2024-06-17", "ஹரி ராயா ஹாஜி"),
            ("2024-08-09", "தேசிய தினம்"),
            ("2024-10-31", "தீபாவளி"),
            ("2024-12-24", "கிறிஸ்துமஸ் முன்தினம் (சந்தைகள் 12:00 SGT-க்கு மூடப்படும்)"),
            ("2024-12-25", "கிறிஸ்துமஸ் தினம்"),
            ("2024-12-31", "புத்தாண்டு முன்தினம் (சந்தைகள் 12:00 SGT-க்கு மூடப்படும்)"),
        )

    def test_l10n_te(self):
        self.assertLocalizedHolidays(
            "te",
            ("2024-01-01", "కొత్త సంవత్సరం రోజు"),
            ("2024-02-09", "చైనీస్ నూతన సంవత్సర ఈవ్ (మధ్యాహ్నం 12:00 SGTకి మార్కెట్లు మూసివేయబడతాయి)"),
            ("2024-02-12", "చైనీస్ నూతన సంవత్సరం"),
            ("2024-03-29", "గుడ్ ఫ్రైడే"),
            ("2024-04-10", "ఈద్-ఉల్-ఫితర్"),
            ("2024-05-01", "కార్మిక దినోత్సవం"),
            ("2024-05-22", "వైశాఖ దినోత్సవం"),
            ("2024-06-17", "ఈద్-ఉల్-జుహా (బక్రీద్)"),
            ("2024-08-09", "జాతీయ దినోత్సవం"),
            ("2024-10-31", "దీపావళి"),
            ("2024-12-24", "క్రిస్మస్ ఈవ్ (మధ్యాహ్నం 12:00 SGTకి మార్కెట్లు మూసివేయబడతాయి)"),
            ("2024-12-25", "క్రిస్మస్ దినం"),
            ("2024-12-31", "నూతన సంవత్సర ఈవ్ (మధ్యాహ్నం 12:00 SGTకి మార్కెట్లు మూసివేయబడతాయి)"),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2024-01-01", "วันขึ้นปีใหม่"),
            ("2024-02-09", "วันก่อนวันตรุษจีน (ตลาดปิดเวลา 12:00 น. SGT)"),
            ("2024-02-12", "วันตรุษจีน"),
            ("2024-03-29", "วันศุกร์ประเสริฐ"),
            ("2024-04-10", "วันอีฎิ้ลฟิตริ"),
            ("2024-05-01", "วันแรงงาน"),
            ("2024-05-22", "วันวิสาขบูชา"),
            ("2024-06-17", "วันอีดิ้ลอัฎฮา"),
            ("2024-08-09", "วันชาติสิงคโปร์"),
            ("2024-10-31", "วันดีปาวลี"),
            ("2024-12-24", "วันคริสต์มาสอีฟ (ตลาดปิดเวลา 12:00 น. SGT)"),
            ("2024-12-25", "วันคริสต์มาส"),
            ("2024-12-31", "วันสิ้นปี (ตลาดปิดเวลา 12:00 น. SGT)"),
        )

    def test_l10n_vi(self):
        self.assertLocalizedHolidays(
            "vi",
            ("2024-01-01", "Tết Dương lịch"),
            ("2024-02-09", "Giao thừa Tết Nguyên Đán (thị trường đóng cửa lúc 12:00 trưa SGT)"),
            ("2024-02-12", "Tết Nguyên Đán"),
            ("2024-03-29", "Thứ Sáu Tuần Thánh"),
            ("2024-04-10", "Lễ Eid al-Fitr"),
            ("2024-05-01", "Ngày Quốc tế Lao động"),
            ("2024-05-22", "Lễ Phật Đản"),
            ("2024-06-17", "Lễ Eid al-Adha"),
            ("2024-08-09", "Quốc khánh"),
            ("2024-10-31", "Lễ hội Diwali"),
            ("2024-12-24", "Đêm Giáng Sinh (thị trường đóng cửa lúc 12:00 trưa SGT)"),
            ("2024-12-25", "Lễ Giáng Sinh"),
            ("2024-12-31", "Giao thừa Tết Dương lịch (thị trường đóng cửa lúc 12:00 trưa SGT)"),
        )

    def test_l10n_zh_cn(self):
        self.assertLocalizedHolidays(
            "zh_CN",
            ("2024-01-01", "元旦"),
            ("2024-02-09", "农历除夕（新加坡时间中午12:00休市）"),
            ("2024-02-12", "农历新年"),
            ("2024-03-29", "耶稣受难日"),
            ("2024-04-10", "开斋节"),
            ("2024-05-01", "劳动节"),
            ("2024-05-22", "卫塞节"),
            ("2024-06-17", "哈芝节"),
            ("2024-08-09", "国庆日"),
            ("2024-10-31", "屠妖节"),
            ("2024-12-24", "圣诞节前夕（新加坡时间中午12:00休市）"),
            ("2024-12-25", "圣诞节"),
            ("2024-12-31", "新年前夕（新加坡时间中午12:00休市）"),
        )
