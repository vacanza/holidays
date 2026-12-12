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

from holidays.calendars.gregorian import JAN
from holidays.countries.vietnam import Vietnam
from holidays.groups import StaticHolidays
from holidays.helpers import tr


class HoChiMinhCityStockExchange(Vietnam):
    """Ho Chi Minh City Stock Exchange (HOSE) holidays.

    The exchange is closed on Vietnam public holidays falling on weekdays, including
    observed and substituted days off. Saturday make-up workdays are not trading days.

    References:
        * [2015](https://web.archive.org/web/20261212161626/https://en.vietstock.vn/2014/12/hose-notice-of-holiday-schedule-2015-36-192062.htm)
        * [2017](https://web.archive.org/web/20261212161722/https://static2.vietstock.vn/vietstock/2016/12/8/20161208_20161208%20Cong%20bo%20lich%20nghi%20giao%20dich%202017.pdf)
        * [2021](https://web.archive.org/web/20261212161751/https://en.vietstock.vn/2020/12/hose-notice-of-holiday-schedule-2021-36-430999.htm)
        * [2022](https://web.archive.org/web/20250813125505/https://vneconomy.vn/san-chung-khoan-nghi-giao-dich-11-ngay-trong-nam-2022-dip-le-tet.htm)
        * [2023](https://web.archive.org/web/20261212161943/https://en.vietstock.vn/2022/12/hose-notice-of-holiday-schedule-2023-36-496898.htm)
        * [2024](https://web.archive.org/web/20261212162043/https://static2.vietstock.vn/vietstock/2023/12/11/20231211_hose_231208_notice_of_holiday_schedule_2024___pv.pdf)
        * [2024 update](https://web.archive.org/web/20261212162110/https://static2.vietstock.vn/vietstock/2024/4/22/20240422_hose_240422_update_on_holiday_schedule_in_2024__tl_2.pdf)
        * [2025](https://web.archive.org/web/20261212162137/https://static2.vietstock.vn/vietstock/2024/12/27/20241227_hose_241227_notice_of_holiday_schedule_2025____pv.pdf)
        * [2026](https://web.archive.org/web/20261212162250/https://static2.vietstock.vn/vietstock/2025/12/9/4__20251209_thong_bao_ve_lich_nghi_2026_toan_thi_truong.pdf)
        * [2026 New Year update](https://web.archive.org/web/20261212162429/https://static2.vietstock.vn/vietstock/2025/12/25/20251225_thong_bao__ve__viec_cap_nhat_lich_nghi_giao_dich_tet_duong_lich_2026_toan_thi_truong.pdf)
        * [2026 Vietnam Cultural Day](https://web.archive.org/web/20261112003914/https://cafef.vn/chung-khoan-viet-nam-se-nghi-giao-dich-mot-ngay-trong-thang-11-188261111144759066.chn)
    """

    country = None  # type: ignore[assignment]
    market = "XSTC"
    parent_entity = Vietnam
    start_year = 2015

    def __init__(self, *args, **kwargs):
        StaticHolidays.__init__(self, HoChiMinhCityStockExchangeStaticHolidays)
        super().__init__(*args, **kwargs)
        # Also clear the make-up workdays preloaded before any year is populated.
        self.weekend_workdays.clear()

    def _populate_common_holidays(self):
        super()._populate_common_holidays()

        # HOSE keeps Saturday make-up workdays closed.
        self.weekend_workdays.clear()

    def _populate_public_holidays(self):
        super()._populate_public_holidays()

        for dt in tuple(self.keys()):
            if self._is_weekend(dt):
                self.pop(dt)


class XSTC(HoChiMinhCityStockExchange):
    pass


class HOSE(HoChiMinhCityStockExchange):
    pass


class HoChiMinhCityStockExchangeStaticHolidays:
    """Ho Chi Minh City Stock Exchange (HOSE) special holidays.

    References:
        * [2018 trading suspension](https://web.archive.org/web/20260419212307/https://vneconomy.vn/hose-tiep-tuc-ngung-giao-dich-ngay-24-1.htm)
        * [2018 trading resumption](https://web.archive.org/web/20260212003314/https://vneconomy.vn/tu-25-1-hose-chinh-thuc-giao-dich-tro-lai.htm)
    """

    # Technical Halt Trading Suspension.
    technical_halt = tr("Tạm ngừng giao dịch do sự cố kỹ thuật")

    special_public_holidays = {
        2018: (
            (JAN, 23, technical_halt),
            (JAN, 24, technical_halt),
        ),
    }
