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

from holidays.financial.stock_exchange_of_mauritius import StockExchangeOfMauritius
from tests.common import CommonFinancialTests


class TestStockExchangeOfMauritius(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(StockExchangeOfMauritius)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_special_holidays(self):
        self.assertHoliday(
            "2022-01-03",
            "2023-01-03",
        )

    def test_christmas_eve(self):
        name = "Christmas Eve (markets close at 12:00 p.m. MUT)"
        years_absent = {2022, 2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertNoHolidayName(name)
        self.assertNoHalfDayHolidayName(name, years_absent)
        self.assertHalfDayNonObservedHolidayName(
            name, (f"{year}-12-24" for year in self.full_range if year not in years_absent)
        )

    def test_new_years_eve(self):
        name = "New Year's Eve (markets close at 12:00 p.m. MUT)"
        years_absent = {2022, 2023, 2028, 2033, 2034, 2039, 2044, 2045}
        self.assertNoHolidayName(name)
        self.assertNoHalfDayHolidayName(name, years_absent)
        self.assertHalfDayNonObservedHolidayName(
            name, (f"{year}-12-31" for year in self.full_range if year not in years_absent)
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "New Year's Day"),
            ("2026-01-02", "Day after New Year's Day"),
            ("2026-02-17", "Chinese Spring Festival"),
            ("2026-03-12", "Independence and Republic Day"),
            ("2026-03-19", "Ougadi"),
            ("2026-05-01", "Labour Day"),
            ("2026-09-15", "Ganesh Chaturthi"),
            ("2026-11-02", "Arrival of Indentured Labourers"),
            ("2026-11-09", "Divali (observed)"),
            ("2026-12-25", "Christmas Day"),
        )

    def test_2026_half_day(self):
        self.assertHalfDayHolidaysInYear(
            2026,
            ("2026-12-24", "Christmas Eve (markets close at 12:00 p.m. MUT)"),
            ("2026-12-31", "New Year's Eve (markets close at 12:00 p.m. MUT)"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2026-01-01", "New Year's Day"),
            ("2026-01-02", "Day after New Year's Day"),
            ("2026-02-17", "Chinese Spring Festival"),
            ("2026-03-12", "Independence and Republic Day"),
            ("2026-03-19", "Ougadi"),
            ("2026-05-01", "Labour Day"),
            ("2026-09-15", "Ganesh Chaturthi"),
            ("2026-11-02", "Arrival of Indentured Labourers"),
            ("2026-11-09", "Divali (observed)"),
            ("2026-12-24", "Christmas Eve (markets close at 12:00 p.m. MUT)"),
            ("2026-12-25", "Christmas Day"),
            ("2026-12-31", "New Year's Eve (markets close at 12:00 p.m. MUT)"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2026-01-01", "New Year's Day"),
            ("2026-01-02", "Day after New Year's Day"),
            ("2026-02-17", "Chinese Spring Festival"),
            ("2026-03-12", "Independence and Republic Day"),
            ("2026-03-19", "Ugadi"),
            ("2026-05-01", "Labor Day"),
            ("2026-09-15", "Ganesh Chaturthi"),
            ("2026-11-02", "Arrival of Indentured Laborers"),
            ("2026-11-09", "Diwali (observed)"),
            ("2026-12-24", "Christmas Eve (markets close at 12:00 p.m. MUT)"),
            ("2026-12-25", "Christmas Day"),
            ("2026-12-31", "New Year's Eve (markets close at 12:00 p.m. MUT)"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2026-01-01", "नए साल का दिन"),
            ("2026-01-02", "नए साल के बाद का दिन"),
            ("2026-02-17", "चीनी वसंत उत्सव"),
            ("2026-03-12", "स्वतंत्रता और गणतंत्र दिवस"),
            ("2026-03-19", "उगादि"),
            ("2026-05-01", "मजदूर दिवस"),
            ("2026-09-15", "गणेश चतुर्थी"),
            ("2026-11-02", "गिरमिटिया मजदूरों का आगमन"),
            ("2026-11-09", "दिवाली (मनाया गया)"),
            ("2026-12-24", "क्रिसमस की पूर्व संध्या (बाज़ार मॉरीशस समयानुसार दोपहर 12:00 बजे बंद होते हैं)"),
            ("2026-12-25", "क्रिसमस डे"),
            ("2026-12-31", "नव वर्ष की पूर्व संध्या (बाज़ार मॉरीशस समयानुसार दोपहर 12:00 बजे बंद होते हैं)"),
        )

    def test_l10n_kn(self):
        self.assertLocalizedHolidays(
            "kn",
            ("2026-01-01", "ಹೊಸ ವರ್ಷದ ದಿನ"),
            ("2026-01-02", "ಹೊಸ ವರ್ಷದ ನಂತರದ ದಿನ"),
            ("2026-02-17", "ಚೀನೀ ವಸಂತ ಹಬ್ಬ"),
            ("2026-03-12", "ಸ್ವಾತಂತ್ರ್ಯ ಮತ್ತು ಗಣರಾಜ್ಯೋತ್ಸವ ದಿನ"),
            ("2026-03-19", "ಯುಗಾದಿ"),
            ("2026-05-01", "ಕಾರ್ಮಿಕರ ದಿನ"),
            ("2026-09-15", "ಗಣೇಶ ಚತುರ್ಥಿ"),
            ("2026-11-02", "ಒಪ್ಪಂದದಡಿ ಕರೆತರಲಾದ ಕಾರ್ಮಿಕರ ಆಗಮನ ದಿನ"),
            ("2026-11-09", "ದೀಪಾವಳಿ (ಆಚರಿಸಲಾಗಿದೆ)"),
            ("2026-12-24", "ಕ್ರಿಸ್ಮಸ್ ಈವ್ (ಮಾರುಕಟ್ಟೆಗಳು ಮಧ್ಯಾಹ್ನ 12:00ಕ್ಕೆ MUT ಸಮಯದಲ್ಲಿ ಮುಚ್ಚುತ್ತವೆ)"),
            ("2026-12-25", "ಕ್ರಿಸ್ಮಸ್ ದಿನ"),
            ("2026-12-31", "ಹೊಸ ವರ್ಷದ ಈವ್ (ಮಾರುಕಟ್ಟೆಗಳು ಮಧ್ಯಾಹ್ನ 12:00ಕ್ಕೆ MUT ಸಮಯದಲ್ಲಿ ಮುಚ್ಚುತ್ತವೆ)"),
        )

    def test_l10n_ta(self):
        self.assertLocalizedHolidays(
            "ta",
            ("2026-01-01", "புத்தாண்டு தினம்"),
            ("2026-01-02", "புத்தாண்டுக்கு அடுத்த நாள்"),
            ("2026-02-17", "சீன வசந்த விழா"),
            ("2026-03-12", "சுதந்திர மற்றும் குடியரசு தினம்"),
            ("2026-03-19", "உகாதி"),
            ("2026-05-01", "தொழிலாளர் தினம்"),
            ("2026-09-15", "விநாயகர் சதுர்த்தி"),
            ("2026-11-02", "ஒப்பந்தத் தொழிலாளர்கள் வருகை தினம்"),
            ("2026-11-09", "தீபாவளி (அனுசரிக்கப்பட்டது)"),
            ("2026-12-24", "கிறிஸ்துமஸ் முன்தினம் (சந்தைகள் 12:00 MUT-க்கு மூடப்படும்)"),
            ("2026-12-25", "கிறிஸ்துமஸ் தினம்"),
            ("2026-12-31", "புத்தாண்டு முன்தினம் (சந்தைகள் 12:00 MUT-க்கு மூடப்படும்)"),
        )
