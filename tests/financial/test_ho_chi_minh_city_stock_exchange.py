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

from holidays.financial.ho_chi_minh_city_stock_exchange import HoChiMinhCityStockExchange
from tests.common import CommonFinancialTests


class TestHoChiMinhCityStockExchange(CommonFinancialTests, TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass(HoChiMinhCityStockExchange)

    def test_code(self):
        self.assertTrue(hasattr(self.holidays, "market"))
        self.assertIsNone(getattr(self.holidays, "country", None))

    def test_special_holidays(self):
        self.assertHolidayName("Tạm ngừng giao dịch do sự cố kỹ thuật", "2018-01-23", "2018-01-24")

    def test_substituted_holidays(self):
        self.assertHoliday(
            "2015-01-02",
            "2015-02-16",
            "2015-04-29",
            "2018-12-31",
            "2019-04-29",
            "2024-04-29",
            "2025-05-02",
            "2026-01-02",
            "2026-08-31",
        )

    def test_weekend_workdays_closed(self):
        self.assertEqual(len(self.holidays.weekend_workdays), 0)
        for dt in (
            "2015-02-14",
            "2015-04-25",
            "2019-01-05",
            "2019-05-04",
            "2024-05-04",
            "2025-04-26",
            "2026-01-10",
            "2026-08-22",
        ):
            self.assertNoHoliday(dt)
            self.assertFalse(self.holidays.is_working_day(dt))

    def test_weekend_holidays_are_not_trading_days(self):
        self.assertNoHoliday(
            "2016-04-16",
            "2016-04-30",
            "2016-05-01",
            "2017-01-28",
            "2017-01-29",
            "2018-09-02",
            "2023-09-02",
            "2025-02-01",
            "2026-04-26",
        )

    def test_2015(self):
        self.assertHolidaysInYear(
            2015,
            ("2015-01-01", "Tết Dương lịch"),
            ("2015-01-02", "Ngày nghỉ (thay cho ngày 27/12/2014)"),
            ("2015-02-16", "Ngày nghỉ (thay cho ngày 14/02/2015)"),
            ("2015-02-17", "29 Tết"),
            ("2015-02-18", "Giao thừa Tết Nguyên Đán"),
            ("2015-02-19", "Tết Nguyên Đán"),
            ("2015-02-20", "Mùng hai Tết Nguyên Đán"),
            ("2015-02-23", "Mùng năm Tết Nguyên Đán"),
            ("2015-04-28", "Ngày Giỗ Tổ Hùng Vương"),
            ("2015-04-29", "Ngày nghỉ (thay cho ngày 25/04/2015)"),
            ("2015-04-30", "Ngày Chiến thắng"),
            ("2015-05-01", "Ngày Quốc tế Lao động"),
            ("2015-09-02", "Quốc khánh"),
        )

    def test_2017(self):
        self.assertHolidaysInYear(
            2017,
            ("2017-01-02", "Tết Dương lịch (nghỉ bù)"),
            ("2017-01-26", "29 Tết"),
            ("2017-01-27", "Giao thừa Tết Nguyên Đán"),
            ("2017-01-30", "Mùng ba Tết Nguyên Đán"),
            ("2017-01-31", "Mùng bốn Tết Nguyên Đán"),
            ("2017-02-01", "Mùng năm Tết Nguyên Đán"),
            ("2017-04-06", "Ngày Giỗ Tổ Hùng Vương"),
            ("2017-05-01", "Ngày Quốc tế Lao động"),
            ("2017-05-02", "Ngày Chiến thắng (nghỉ bù)"),
            ("2017-09-04", "Quốc khánh (nghỉ bù)"),
        )

    def test_2018(self):
        self.assertHolidaysInYear(
            2018,
            ("2018-01-01", "Tết Dương lịch"),
            ("2018-01-23", "Tạm ngừng giao dịch do sự cố kỹ thuật"),
            ("2018-01-24", "Tạm ngừng giao dịch do sự cố kỹ thuật"),
            ("2018-02-14", "29 Tết"),
            ("2018-02-15", "Giao thừa Tết Nguyên Đán"),
            ("2018-02-16", "Tết Nguyên Đán"),
            ("2018-02-19", "Mùng bốn Tết Nguyên Đán"),
            ("2018-02-20", "Mùng năm Tết Nguyên Đán"),
            ("2018-04-25", "Ngày Giỗ Tổ Hùng Vương"),
            ("2018-04-30", "Ngày Chiến thắng"),
            ("2018-05-01", "Ngày Quốc tế Lao động"),
            ("2018-09-03", "Quốc khánh (nghỉ bù)"),
            ("2018-12-31", "Ngày nghỉ (thay cho ngày 05/01/2019)"),
        )

    def test_2021(self):
        self.assertHolidaysInYear(
            2021,
            ("2021-01-01", "Tết Dương lịch"),
            ("2021-02-10", "29 Tết"),
            ("2021-02-11", "Giao thừa Tết Nguyên Đán"),
            ("2021-02-12", "Tết Nguyên Đán"),
            ("2021-02-15", "Mùng bốn Tết Nguyên Đán"),
            ("2021-02-16", "Mùng năm Tết Nguyên Đán"),
            ("2021-04-21", "Ngày Giỗ Tổ Hùng Vương"),
            ("2021-04-30", "Ngày Chiến thắng"),
            ("2021-05-03", "Ngày Quốc tế Lao động (nghỉ bù)"),
            ("2021-09-02", "Quốc khánh"),
            ("2021-09-03", "Quốc khánh"),
        )

    def test_2022(self):
        self.assertHolidaysInYear(
            2022,
            ("2022-01-03", "Tết Dương lịch (nghỉ bù)"),
            ("2022-01-31", "Giao thừa Tết Nguyên Đán"),
            ("2022-02-01", "Tết Nguyên Đán"),
            ("2022-02-02", "Mùng hai Tết Nguyên Đán"),
            ("2022-02-03", "Mùng ba Tết Nguyên Đán"),
            ("2022-02-04", "Mùng bốn Tết Nguyên Đán"),
            ("2022-04-11", "Ngày Giỗ Tổ Hùng Vương (nghỉ bù)"),
            ("2022-05-02", "Ngày Chiến thắng (nghỉ bù)"),
            ("2022-05-03", "Ngày Quốc tế Lao động (nghỉ bù)"),
            ("2022-09-01", "Quốc khánh"),
            ("2022-09-02", "Quốc khánh"),
        )

    def test_2023(self):
        self.assertHolidaysInYear(
            2023,
            ("2023-01-02", "Tết Dương lịch (nghỉ bù)"),
            ("2023-01-20", "29 Tết"),
            ("2023-01-23", "Mùng hai Tết Nguyên Đán"),
            ("2023-01-24", "Mùng ba Tết Nguyên Đán"),
            ("2023-01-25", "Mùng bốn Tết Nguyên Đán"),
            ("2023-01-26", "Mùng năm Tết Nguyên Đán"),
            ("2023-05-01", "Ngày Quốc tế Lao động"),
            ("2023-05-02", "Ngày Giỗ Tổ Hùng Vương (nghỉ bù)"),
            ("2023-05-03", "Ngày Chiến thắng (nghỉ bù)"),
            ("2023-09-01", "Quốc khánh"),
            ("2023-09-04", "Quốc khánh (nghỉ bù)"),
        )

    def test_2024(self):
        self.assertHolidaysInYear(
            2024,
            ("2024-01-01", "Tết Dương lịch"),
            ("2024-02-08", "29 Tết"),
            ("2024-02-09", "Giao thừa Tết Nguyên Đán"),
            ("2024-02-12", "Mùng ba Tết Nguyên Đán"),
            ("2024-02-13", "Mùng bốn Tết Nguyên Đán"),
            ("2024-02-14", "Mùng năm Tết Nguyên Đán"),
            ("2024-04-18", "Ngày Giỗ Tổ Hùng Vương"),
            ("2024-04-29", "Ngày nghỉ (thay cho ngày 04/05/2024)"),
            ("2024-04-30", "Ngày Chiến thắng"),
            ("2024-05-01", "Ngày Quốc tế Lao động"),
            ("2024-09-02", "Quốc khánh"),
            ("2024-09-03", "Quốc khánh"),
        )

    def test_2025(self):
        self.assertHolidaysInYear(
            2025,
            ("2025-01-01", "Tết Dương lịch"),
            ("2025-01-27", "29 Tết"),
            ("2025-01-28", "Giao thừa Tết Nguyên Đán"),
            ("2025-01-29", "Tết Nguyên Đán"),
            ("2025-01-30", "Mùng hai Tết Nguyên Đán"),
            ("2025-01-31", "Mùng ba Tết Nguyên Đán"),
            ("2025-04-07", "Ngày Giỗ Tổ Hùng Vương"),
            ("2025-04-30", "Ngày Chiến thắng"),
            ("2025-05-01", "Ngày Quốc tế Lao động"),
            ("2025-05-02", "Ngày nghỉ (thay cho ngày 26/04/2025)"),
            ("2025-09-01", "Quốc khánh"),
            ("2025-09-02", "Quốc khánh"),
        )

    def test_2026(self):
        self.assertHolidaysInYear(
            2026,
            ("2026-01-01", "Tết Dương lịch"),
            ("2026-01-02", "Ngày nghỉ (thay cho ngày 10/01/2026)"),
            ("2026-02-16", "Giao thừa Tết Nguyên Đán"),
            ("2026-02-17", "Tết Nguyên Đán"),
            ("2026-02-18", "Mùng hai Tết Nguyên Đán"),
            ("2026-02-19", "Mùng ba Tết Nguyên Đán"),
            ("2026-02-20", "Mùng bốn Tết Nguyên Đán"),
            ("2026-04-27", "Ngày Giỗ Tổ Hùng Vương (nghỉ bù)"),
            ("2026-04-30", "Ngày Chiến thắng"),
            ("2026-05-01", "Ngày Quốc tế Lao động"),
            ("2026-08-31", "Ngày nghỉ (thay cho ngày 22/08/2026)"),
            ("2026-09-01", "Quốc khánh"),
            ("2026-09-02", "Quốc khánh"),
            ("2026-11-24", "Ngày Văn hóa Việt Nam"),
        )

    def test_l10n_default(self):
        self.assertLocalizedHolidays(
            ("2026-01-01", "Tết Dương lịch"),
            ("2026-01-02", "Ngày nghỉ (thay cho ngày 10/01/2026)"),
            ("2026-02-16", "Giao thừa Tết Nguyên Đán"),
            ("2026-02-17", "Tết Nguyên Đán"),
            ("2026-02-18", "Mùng hai Tết Nguyên Đán"),
            ("2026-02-19", "Mùng ba Tết Nguyên Đán"),
            ("2026-02-20", "Mùng bốn Tết Nguyên Đán"),
            ("2026-04-27", "Ngày Giỗ Tổ Hùng Vương (nghỉ bù)"),
            ("2026-04-30", "Ngày Chiến thắng"),
            ("2026-05-01", "Ngày Quốc tế Lao động"),
            ("2026-08-31", "Ngày nghỉ (thay cho ngày 22/08/2026)"),
            ("2026-09-01", "Quốc khánh"),
            ("2026-09-02", "Quốc khánh"),
            ("2026-11-24", "Ngày Văn hóa Việt Nam"),
        )

    def test_l10n_en_us(self):
        self.assertLocalizedHolidays(
            "en_US",
            ("2026-01-01", "New Year's Day"),
            ("2026-01-02", "Day off (substituted from 01/10/2026)"),
            ("2026-02-16", "Lunar New Year's Eve"),
            ("2026-02-17", "Lunar New Year"),
            ("2026-02-18", "Second Day of Lunar New Year"),
            ("2026-02-19", "Third Day of Lunar New Year"),
            ("2026-02-20", "Fourth Day of Lunar New Year"),
            ("2026-04-27", "Hung Kings' Commemoration Day (observed)"),
            ("2026-04-30", "Liberation Day/Reunification Day"),
            ("2026-05-01", "International Labor Day"),
            ("2026-08-31", "Day off (substituted from 08/22/2026)"),
            ("2026-09-01", "National Day"),
            ("2026-09-02", "National Day"),
            ("2026-11-24", "Vietnam Cultural Day"),
        )

    def test_l10n_th(self):
        self.assertLocalizedHolidays(
            "th",
            ("2026-01-01", "วันปีใหม่สากล"),
            ("2026-01-02", "วันหยุด (แทน 10/01/2026)"),
            ("2026-02-16", "วันก่อนวันตรุษเต๊ต"),
            ("2026-02-17", "วันตรุษเต๊ต"),
            ("2026-02-18", "วันตรุษเต๊ตวันที่สอง"),
            ("2026-02-19", "วันตรุษเต๊ตวันที่สาม"),
            ("2026-02-20", "วันตรุษเต๊ตวันที่สี่"),
            ("2026-04-27", "ชดเชยวันสักการะบูชาบรรพกษัตริย์หุ่ง"),
            ("2026-04-30", "วันปลดปล่อยภาคใต้เพื่อรวมชาติ"),
            ("2026-05-01", "วันแรงงานสากล"),
            ("2026-08-31", "วันหยุด (แทน 22/08/2026)"),
            ("2026-09-01", "วันชาติเวียตนาม"),
            ("2026-09-02", "วันชาติเวียตนาม"),
            ("2026-11-24", "วันวัฒนธรรมเวียดนาม"),
        )
