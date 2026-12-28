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

from holidays.countries.singapore import Singapore
from tests.common import CommonCountryTests


class TestSingapore(CommonCountryTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(Singapore)

    def test_special_holidays(self):
        self.assertHoliday(
            "2001-11-03",
            "2006-05-06",
            "2011-05-07",
            "2015-08-07",
            "2015-09-11",
            "2020-07-10",
            "2023-09-01",
            "2025-05-03",
        )

    def test_new_years_day(self):
        name = "New Year's Day"
        self.assertHolidayName(name, (f"{year}-01-01" for year in self.full_range))
        obs_dts = (
            "2006-01-02",
            "2012-01-02",
            "2017-01-02",
            "2023-01-02",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_chinese_new_year(self):
        name = "Chinese New Year"
        self.assertHolidayName(
            name,
            "2020-01-25",
            "2020-01-26",
            "2021-02-12",
            "2021-02-13",
            "2022-02-01",
            "2022-02-02",
            "2023-01-22",
            "2023-01-23",
            "2024-02-10",
            "2024-02-11",
            "2025-01-29",
            "2025-01-30",
        )
        obs_dts = (
            "2017-01-30",
            "2020-01-27",
            "2023-01-24",
            "2024-02-12",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_eid_al_fitr(self):
        name = "Hari Raya Puasa"
        self.assertHolidayName(
            name,
            "2020-05-24",
            "2021-05-13",
            "2022-05-03",
            "2023-04-22",
            "2024-04-10",
            "2025-03-31",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)
        obs_dts = (
            "2009-09-21",
            "2012-08-20",
            "2017-06-26",
            "2020-05-25",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

        name_day2 = f"Second Day of {name}"
        self.assertIslamicNoEstimatedHolidayName(
            name_day2,
            "1963-02-26",
            "1964-02-16",
            "1965-02-04",
            "1966-01-24",
            "1967-01-13",
            "1968-01-02",
            "1968-12-22",
        )
        self.assertIslamicNoEstimatedHolidayName(name_day2, range(self.start_year, 1969))
        self.assertNoIslamicNoEstimatedHolidayName(name_day2, range(1969, self.end_year))

    def test_eid_al_adha(self):
        name = "Hari Raya Haji"
        self.assertHolidayName(
            name,
            "2020-07-31",
            "2021-07-20",
            "2022-07-10",
            "2023-06-29",
            "2024-06-17",
            "2025-06-07",
        )
        self.assertIslamicNoEstimatedHolidayName(name, self.full_range)
        obs_dts = (
            "2007-01-02",
            "2011-11-07",
            "2014-10-06",
            "2019-08-12",
            "2022-07-11",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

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

    def test_holy_saturday(self):
        name = "Holy Saturday"
        self.assertHolidayName(
            name,
            "1963-04-13",
            "1964-03-28",
            "1965-04-17",
            "1966-04-09",
            "1967-03-25",
            "1968-04-13",
        )
        self.assertHolidayName(name, range(self.start_year, 1969))
        self.assertNoHolidayName(name, range(1969, self.end_year))

    def test_easter_monday(self):
        name = "Easter Monday"
        self.assertHolidayName(
            name,
            "1963-04-15",
            "1964-03-30",
            "1965-04-19",
            "1966-04-11",
            "1967-03-27",
            "1968-04-15",
        )
        self.assertHolidayName(name, range(self.start_year, 1969))
        self.assertNoHolidayName(name, range(1969, self.end_year))

    def test_labor_day(self):
        name = "Labour Day"
        self.assertHolidayName(name, (f"{year}-05-01" for year in self.full_range))
        obs_dts = (
            "2005-05-02",
            "2011-05-02",
            "2016-05-02",
            "2022-05-02",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_vesak_day(self):
        name = "Vesak Day"
        self.assertHolidayName(
            name,
            "2020-05-07",
            "2021-05-26",
            "2022-05-15",
            "2023-06-02",
            "2024-05-22",
            "2025-05-12",
        )
        obs_dts = (
            "2005-05-23",
            "2019-05-20",
            "2022-05-16",
            "2026-06-01",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_national_day(self):
        name = "National Day"
        self.assertHolidayName(name, (f"{year}-08-09" for year in self.full_range))
        obs_dts = (
            "2009-08-10",
            "2015-08-10",
            "2020-08-10",
            "2026-08-10",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_diwali(self):
        name = "Deepavali"
        self.assertHolidayName(
            name,
            "2003-10-24",
            "2009-10-17",
            "2020-11-14",
            "2021-11-04",
            "2022-10-24",
            "2023-11-12",
            "2024-10-31",
            "2025-10-20",
        )
        obs_dts = (
            "2019-10-28",
            "2023-11-13",
            "2026-11-09",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_christmas_day(self):
        name = "Christmas Day"
        self.assertHolidayName(name, (f"{year}-12-25" for year in self.full_range))
        obs_dts = (
            "2005-12-26",
            "2011-12-26",
            "2016-12-26",
            "2022-12-26",
        )
        self.assertHolidayName(f"{name} (observed)", obs_dts)
        self.assertNoNonObservedHoliday(obs_dts)

    def test_boxing_day(self):
        name = "Boxing Day"
        self.assertHolidayName(name, (f"{year}-12-26" for year in range(self.start_year, 1969)))
        self.assertNoHolidayName(name, range(1969, self.end_year))

    def test_2018(self):
        self.assertHolidaysInYear(
            2018,
            ("2018-01-01", "New Year's Day"),
            ("2018-02-16", "Chinese New Year"),
            ("2018-02-17", "Chinese New Year"),
            ("2018-03-30", "Good Friday"),
            ("2018-05-01", "Labour Day"),
            ("2018-05-29", "Vesak Day"),
            ("2018-06-15", "Hari Raya Puasa"),
            ("2018-08-09", "National Day"),
            ("2018-08-22", "Hari Raya Haji"),
            ("2018-11-06", "Deepavali"),
            ("2018-12-25", "Christmas Day"),
        )

    def test_2019(self):
        self.assertHolidaysInYear(
            2019,
            ("2019-01-01", "New Year's Day"),
            ("2019-02-05", "Chinese New Year"),
            ("2019-02-06", "Chinese New Year"),
            ("2019-04-19", "Good Friday"),
            ("2019-05-01", "Labour Day"),
            ("2019-05-19", "Vesak Day"),
            ("2019-05-20", "Vesak Day (observed)"),
            ("2019-06-05", "Hari Raya Puasa"),
            ("2019-08-09", "National Day"),
            ("2019-08-11", "Hari Raya Haji"),
            ("2019-08-12", "Hari Raya Haji (observed)"),
            ("2019-10-27", "Deepavali"),
            ("2019-10-28", "Deepavali (observed)"),
            ("2019-12-25", "Christmas Day"),
        )

    def test_2020(self):
        self.assertHolidaysInYear(
            2020,
            ("2020-01-01", "New Year's Day"),
            ("2020-01-25", "Chinese New Year"),
            ("2020-01-26", "Chinese New Year"),
            ("2020-01-27", "Chinese New Year (observed)"),
            ("2020-04-10", "Good Friday"),
            ("2020-05-01", "Labour Day"),
            ("2020-05-07", "Vesak Day"),
            ("2020-05-24", "Hari Raya Puasa"),
            ("2020-05-25", "Hari Raya Puasa (observed)"),
            ("2020-07-10", "Polling Day"),
            ("2020-07-31", "Hari Raya Haji"),
            ("2020-08-09", "National Day"),
            ("2020-08-10", "National Day (observed)"),
            ("2020-11-14", "Deepavali"),
            ("2020-12-25", "Christmas Day"),
        )

    def test_2021(self):
        self.assertHolidaysInYear(
            2021,
            ("2021-01-01", "New Year's Day"),
            ("2021-02-12", "Chinese New Year"),
            ("2021-02-13", "Chinese New Year"),
            ("2021-04-02", "Good Friday"),
            ("2021-05-01", "Labour Day"),
            ("2021-05-13", "Hari Raya Puasa"),
            ("2021-05-26", "Vesak Day"),
            ("2021-07-20", "Hari Raya Haji"),
            ("2021-08-09", "National Day"),
            ("2021-11-04", "Deepavali"),
            ("2021-12-25", "Christmas Day"),
        )

    def test_2022(self):
        self.assertHolidaysInYear(
            2022,
            ("2022-01-01", "New Year's Day"),
            ("2022-02-01", "Chinese New Year"),
            ("2022-02-02", "Chinese New Year"),
            ("2022-04-15", "Good Friday"),
            ("2022-05-01", "Labour Day"),
            ("2022-05-02", "Labour Day (observed)"),
            ("2022-05-03", "Hari Raya Puasa"),
            ("2022-05-15", "Vesak Day"),
            ("2022-05-16", "Vesak Day (observed)"),
            ("2022-07-10", "Hari Raya Haji"),
            ("2022-07-11", "Hari Raya Haji (observed)"),
            ("2022-08-09", "National Day"),
            ("2022-10-24", "Deepavali"),
            ("2022-12-25", "Christmas Day"),
            ("2022-12-26", "Christmas Day (observed)"),
        )

    def test_2024(self):
        self.assertHolidaysInYear(
            2024,
            ("2024-01-01", "New Year's Day"),
            ("2024-02-10", "Chinese New Year"),
            ("2024-02-11", "Chinese New Year"),
            ("2024-02-12", "Chinese New Year (observed)"),
            ("2024-03-29", "Good Friday"),
            ("2024-04-10", "Hari Raya Puasa"),
            ("2024-05-01", "Labour Day"),
            ("2024-05-22", "Vesak Day"),
            ("2024-06-17", "Hari Raya Haji"),
            ("2024-08-09", "National Day"),
            ("2024-10-31", "Deepavali"),
            ("2024-12-25", "Christmas Day"),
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
            ("2025-05-03", "Polling Day"),
            ("2025-05-12", "Vesak Day"),
            ("2025-06-07", "Hari Raya Haji"),
            ("2025-08-09", "National Day"),
            ("2025-10-20", "Deepavali"),
            ("2025-12-25", "Christmas Day"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "New Year's Day"),
            ("2026-02-17", "Chinese New Year"),
            ("2026-02-18", "Chinese New Year"),
            ("2026-03-21", "Hari Raya Puasa"),
            ("2026-04-03", "Good Friday"),
            ("2026-05-01", "Labour Day"),
            ("2026-05-27", "Hari Raya Haji"),
            ("2026-05-31", "Vesak Day"),
            ("2026-06-01", "Vesak Day (observed)"),
            ("2026-08-09", "National Day"),
            ("2026-08-10", "National Day (observed)"),
            ("2026-11-08", "Deepavali"),
            ("2026-11-09", "Deepavali (observed)"),
            ("2026-12-25", "Christmas Day"),
        )

    def test_2027(self):
        self.assertHolidaysInYear(
            2027,
            ("2027-01-01", "New Year's Day"),
            ("2027-02-06", "Chinese New Year"),
            ("2027-02-07", "Chinese New Year"),
            ("2027-02-08", "Chinese New Year (observed)"),
            ("2027-03-10", "Hari Raya Puasa"),
            ("2027-03-26", "Good Friday"),
            ("2027-05-01", "Labour Day"),
            ("2027-05-17", "Hari Raya Haji"),
            ("2027-05-20", "Vesak Day"),
            ("2027-08-09", "National Day"),
            ("2027-10-28", "Deepavali"),
            ("2027-12-25", "Christmas Day"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2023-01-01", "New Year's Day"),
            ("2023-01-02", "New Year's Day (observed)"),
            ("2023-01-22", "Chinese New Year"),
            ("2023-01-23", "Chinese New Year"),
            ("2023-01-24", "Chinese New Year (observed)"),
            ("2023-04-07", "Good Friday"),
            ("2023-04-22", "Hari Raya Puasa"),
            ("2023-05-01", "Labour Day"),
            ("2023-06-02", "Vesak Day"),
            ("2023-06-29", "Hari Raya Haji"),
            ("2023-08-09", "National Day"),
            ("2023-09-01", "Polling Day"),
            ("2023-11-12", "Deepavali"),
            ("2023-11-13", "Deepavali (observed)"),
            ("2023-12-25", "Christmas Day"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2023-01-01", "New Year's Day"),
            ("2023-01-02", "New Year's Day (observed)"),
            ("2023-01-22", "Chinese New Year"),
            ("2023-01-23", "Chinese New Year"),
            ("2023-01-24", "Chinese New Year (observed)"),
            ("2023-04-07", "Good Friday"),
            ("2023-04-22", "Eid al-Fitr"),
            ("2023-05-01", "Labor Day"),
            ("2023-06-02", "Vesak Day"),
            ("2023-06-29", "Eid al-Adha"),
            ("2023-08-09", "National Day"),
            ("2023-09-01", "Polling Day"),
            ("2023-11-12", "Diwali"),
            ("2023-11-13", "Diwali (observed)"),
            ("2023-12-25", "Christmas Day"),
        )

    def test_l10n_hi(self):
        self.assertLocalizedHolidays(
            "hi",
            ("2023-01-01", "नए साल का दिन"),
            ("2023-01-02", "नए साल का दिन (मनाया गया)"),
            ("2023-01-22", "चीनी वसंत उत्सव"),
            ("2023-01-23", "चीनी वसंत उत्सव"),
            ("2023-01-24", "चीनी वसंत उत्सव (मनाया गया)"),
            ("2023-04-07", "गुड फ्राइडे"),
            ("2023-04-22", "ईद-उल-फितर"),
            ("2023-05-01", "मजदूर दिवस"),
            ("2023-06-02", "बुद्ध पूर्णिमा"),
            ("2023-06-29", "ईद-उल-अज़हा"),
            ("2023-08-09", "राष्ट्रीय दिवस"),
            ("2023-09-01", "मतदान दिवस"),
            ("2023-11-12", "दिवाली"),
            ("2023-11-13", "दिवाली (मनाया गया)"),
            ("2023-12-25", "क्रिसमस"),
        )

    def test_l10n_kn(self):
        self.assertLocalizedHolidays(
            "kn",
            ("2023-01-01", "ಹೊಸ ವರ್ಷದ ದಿನ"),
            ("2023-01-02", "ಹೊಸ ವರ್ಷದ ದಿನ (ಆಚರಿಸಲಾಗಿದೆ)"),
            ("2023-01-22", "ಚೀನೀ ಹೊಸ ವರ್ಷ"),
            ("2023-01-23", "ಚೀನೀ ಹೊಸ ವರ್ಷ"),
            ("2023-01-24", "ಚೀನೀ ಹೊಸ ವರ್ಷ (ಆಚರಿಸಲಾಗಿದೆ)"),
            ("2023-04-07", "ಗುಡ್ ಫ್ರೈಡೆ"),
            ("2023-04-22", "ಈದ್ ಅಲ್-ಫಿತರ್"),
            ("2023-05-01", "ಕಾರ್ಮಿಕರ ದಿನ"),
            ("2023-06-02", "ಬುದ್ಧ ಪೂರ್ಣಿಮೆ"),
            ("2023-06-29", "ಈದ್ ಅಲ್-ಅಧಾ"),
            ("2023-08-09", "ರಾಷ್ಟ್ರೀಯ ದಿನ"),
            ("2023-09-01", "ಮತದಾನ ದಿನ"),
            ("2023-11-12", "ದೀಪಾವಳಿ"),
            ("2023-11-13", "ದೀಪಾವಳಿ (ಆಚರಿಸಲಾಗಿದೆ)"),
            ("2023-12-25", "ಕ್ರಿಸ್ಮಸ್ ದಿನ"),
        )

    def test_l10n_mr(self):
        self.assertLocalizedHolidays(
            "mr",
            ("2023-01-01", "नवीन वर्षाचा दिवस"),
            ("2023-01-02", "नवीन वर्षाचा दिवस (साजरा केलेला)"),
            ("2023-01-22", "चिनी नववर्ष"),
            ("2023-01-23", "चिनी नववर्ष"),
            ("2023-01-24", "चिनी नववर्ष (साजरा केलेला)"),
            ("2023-04-07", "गुड फ्रायडे"),
            ("2023-04-22", "ईद-उल-फितर"),
            ("2023-05-01", "कामगार दिन"),
            ("2023-06-02", "बुद्ध पौर्णिमा"),
            ("2023-06-29", "ईद-उल-अज़हा"),
            ("2023-08-09", "राष्ट्रीय दिन"),
            ("2023-09-01", "मतदान दिवस"),
            ("2023-11-12", "दिवाळी"),
            ("2023-11-13", "दिवाळी (साजरा केलेला)"),
            ("2023-12-25", "ख्रिसमस"),
        )

    def test_l10n_ml(self):
        self.assertLocalizedHolidays(
            "ml",
            ("2023-01-01", "പുതുവത്സര ദിനം"),
            ("2023-01-02", "പുതുവത്സര ദിനം (പകരം അവധി)"),
            ("2023-01-22", "ചൈനീസ് പുതുവത്സരം"),
            ("2023-01-23", "ചൈനീസ് പുതുവത്സരം"),
            ("2023-01-24", "ചൈനീസ് പുതുവത്സരം (പകരം അവധി)"),
            ("2023-04-07", "ദുഃഖവെള്ളി"),
            ("2023-04-22", "ചെറിയ പെരുന്നാൾ"),
            ("2023-05-01", "തൊഴിലാളി ദിനം"),
            ("2023-06-02", "വെസാക് ദിനം"),
            ("2023-06-29", "ബലിപെരുന്നാൾ"),
            ("2023-08-09", "ദേശീയ ദിനം"),
            ("2023-09-01", "വോട്ടെടുപ്പ് ദിനം"),
            ("2023-11-12", "ദീപാവലി"),
            ("2023-11-13", "ദീപാവലി (പകരം അവധി)"),
            ("2023-12-25", "ക്രിസ്മസ് ദിനം"),
        )

    def test_l10n_ms(self):
        self.assertLocalizedHolidays(
            "ms",
            ("2023-01-01", "Hari Tahun Baru"),
            ("2023-01-02", "Hari Tahun Baru (sebagai ganti)"),
            ("2023-01-22", "Tahun Baru Cina"),
            ("2023-01-23", "Tahun Baru Cina"),
            ("2023-01-24", "Tahun Baru Cina (sebagai ganti)"),
            ("2023-04-07", "Jumaat Agung"),
            ("2023-04-22", "Hari Raya Puasa"),
            ("2023-05-01", "Hari Buruh"),
            ("2023-06-02", "Hari Vesak"),
            ("2023-06-29", "Hari Raya Haji"),
            ("2023-08-09", "Hari Kebangsaan"),
            ("2023-09-01", "Hari Mengundi"),
            ("2023-11-12", "Hari Deepavali"),
            ("2023-11-13", "Hari Deepavali (sebagai ganti)"),
            ("2023-12-25", "Hari Krismas"),
        )

    def test_l10n_ta(self):
        self.assertLocalizedHolidays(
            "ta",
            ("2023-01-01", "புத்தாண்டு தினம்"),
            ("2023-01-02", "புத்தாண்டு தினம் (அனுசரிக்கப்பட்டது)"),
            ("2023-01-22", "சீனப் புத்தாண்டு"),
            ("2023-01-23", "சீனப் புத்தாண்டு"),
            ("2023-01-24", "சீனப் புத்தாண்டு (அனுசரிக்கப்பட்டது)"),
            ("2023-04-07", "புனித வெள்ளி"),
            ("2023-04-22", "ஹரி ராயா புவாசா"),
            ("2023-05-01", "தொழிலாளர் தினம்"),
            ("2023-06-02", "விசாக தினம்"),
            ("2023-06-29", "ஹரி ராயா ஹாஜி"),
            ("2023-08-09", "தேசிய தினம்"),
            ("2023-09-01", "வாக்களிப்பு தினம்"),
            ("2023-11-12", "தீபாவளி"),
            ("2023-11-13", "தீபாவளி (அனுசரிக்கப்பட்டது)"),
            ("2023-12-25", "கிறிஸ்துமஸ் தினம்"),
        )

    def test_l10n_te(self):
        self.assertLocalizedHolidays(
            "te",
            ("2023-01-01", "కొత్త సంవత్సరం రోజు"),
            ("2023-01-02", "కొత్త సంవత్సరం రోజు (ప్రత్యామ్నాయ సెలవు)"),
            ("2023-01-22", "చైనీస్ నూతన సంవత్సరం"),
            ("2023-01-23", "చైనీస్ నూతన సంవత్సరం"),
            ("2023-01-24", "చైనీస్ నూతన సంవత్సరం (ప్రత్యామ్నాయ సెలవు)"),
            ("2023-04-07", "గుడ్ ఫ్రైడే"),
            ("2023-04-22", "ఈద్-ఉల్-ఫితర్"),
            ("2023-05-01", "కార్మిక దినోత్సవం"),
            ("2023-06-02", "వైశాఖ దినోత్సవం"),
            ("2023-06-29", "ఈద్-ఉల్-జుహా"),
            ("2023-08-09", "జాతీయ దినోత్సవం"),
            ("2023-09-01", "పోలింగ్ దినోత్సవం"),
            ("2023-11-12", "దీపావళి"),
            ("2023-11-13", "దీపావళి (ప్రత్యామ్నాయ సెలవు)"),
            ("2023-12-25", "క్రిస్మస్ దినం"),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2023-01-01", "วันขึ้นปีใหม่"),
            ("2023-01-02", "ชดเชยวันขึ้นปีใหม่"),
            ("2023-01-22", "วันตรุษจีน"),
            ("2023-01-23", "วันตรุษจีน"),
            ("2023-01-24", "ชดเชยวันตรุษจีน"),
            ("2023-04-07", "วันศุกร์ประเสริฐ"),
            ("2023-04-22", "วันอีฎิ้ลฟิตริ"),
            ("2023-05-01", "วันแรงงาน"),
            ("2023-06-02", "วันวิสาขบูชา"),
            ("2023-06-29", "วันอีดิ้ลอัฎฮา"),
            ("2023-08-09", "วันชาติสิงคโปร์"),
            ("2023-09-01", "วันเลือกตั้ง"),
            ("2023-11-12", "วันดีปาวลี"),
            ("2023-11-13", "ชดเชยวันดีปาวลี"),
            ("2023-12-25", "วันคริสต์มาส"),
        )

    def test_l10n_vi(self):
        self.assertLocalizedHolidays(
            "vi",
            ("2023-01-01", "Tết Dương lịch"),
            ("2023-01-02", "Tết Dương lịch (nghỉ bù)"),
            ("2023-01-22", "Tết Nguyên Đán"),
            ("2023-01-23", "Tết Nguyên Đán"),
            ("2023-01-24", "Tết Nguyên Đán (nghỉ bù)"),
            ("2023-04-07", "Thứ Sáu Tuần Thánh"),
            ("2023-04-22", "Lễ Eid al-Fitr"),
            ("2023-05-01", "Ngày Quốc tế Lao động"),
            ("2023-06-02", "Lễ Phật Đản"),
            ("2023-06-29", "Lễ Eid al-Adha"),
            ("2023-08-09", "Quốc khánh"),
            ("2023-09-01", "Ngày Bầu cử"),
            ("2023-11-12", "Lễ hội Diwali"),
            ("2023-11-13", "Lễ hội Diwali (nghỉ bù)"),
            ("2023-12-25", "Lễ Giáng Sinh"),
        )

    def test_l10n_zh_cn(self):
        self.assertLocalizedHolidays(
            "zh_CN",
            ("2023-01-01", "元旦"),
            ("2023-01-02", "元旦（补假）"),
            ("2023-01-22", "农历新年"),
            ("2023-01-23", "农历新年"),
            ("2023-01-24", "农历新年（补假）"),
            ("2023-04-07", "耶稣受难日"),
            ("2023-04-22", "开斋节"),
            ("2023-05-01", "劳动节"),
            ("2023-06-02", "卫塞节"),
            ("2023-06-29", "哈芝节"),
            ("2023-08-09", "国庆日"),
            ("2023-09-01", "投票日"),
            ("2023-11-12", "屠妖节"),
            ("2023-11-13", "屠妖节（补假）"),
            ("2023-12-25", "圣诞节"),
        )
