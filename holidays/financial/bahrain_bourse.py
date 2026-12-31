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

from holidays.calendars.gregorian import JAN, MAR, MAY, JUN
from holidays.constants import PUBLIC
from holidays.countries.bahrain import Bahrain
from holidays.groups import StaticHolidays
from holidays.helpers import tr


class BahrainBourse(Bahrain):
    """Bahrain Bourse (BHB) holidays.

    BHB follows the Bahrain public holidays and trades from Sunday to Thursday.

    References:
        * [New Year's Day 2026](https://web.archive.org/web/20261229173155/https://bahrainbourse.com/en/News%20and%20Events/MarketMessages/pages/MarketMsg1495.aspx)
        * [Islamic New Year 2026](https://web.archive.org/web/20261229173037/https://bahrainbourse.com/en/News%20and%20Events/MarketMessages/pages/MarketMsg1699.aspx)
        * [Prophet's Birthday 2026](https://web.archive.org/web/20261229173049/https://bahrainbourse.com/en/News%20and%20Events/MarketMessages/pages/MarketMsg1813.aspx)
        * [National Day 2026](https://web.archive.org/web/20261229174014/https://bahrainbourse.com/en/News%20and%20Events/MarketMessages/pages/MarketMsg2026.aspx)
        * [Trading Hours](https://web.archive.org/web/20260513225214/https://bahrainbourse.com/en/Corporate%20Profile/AboutUs/Pages/Trading-Hours.aspx)
    """

    country = None  # type: ignore[assignment]
    market = "XBAH"
    parent_entity = Bahrain
    supported_categories = (PUBLIC,)  # type: ignore[assignment]
    supported_languages = ("ar", "en_US", "ml")  # type: ignore[assignment]
    start_year = 2026

    def __init__(self, *args, **kwargs):
        StaticHolidays.__init__(self, BahrainBourseStaticHolidays)
        super().__init__(*args, **kwargs)

    def _add_holiday(self, name, *args):
        if self._is_weekend(*args):
            return None

        return super()._add_holiday(name, *args)


class XBAH(BahrainBourse):
    pass


class BHB(BahrainBourse):
    pass


class BahrainBourseStaticHolidays:
    """Bahrain Bourse (BHB) special holidays.

    References:
        * [Eid al-Fitr 2026](https://web.archive.org/web/20261224110539/https://bahrainbourse.com/en/News%20and%20Events/MarketMessages/pages/MarketMsg1590.aspx)
        * [Labor Day 2026](https://web.archive.org/web/20261224110542/https://bahrainbourse.com/en/News%20and%20Events/MarketMessages/pages/MarketMsg1645.aspx)
        * [Eid al-Adha 2026](https://web.archive.org/web/20261224110633/https://bahrainbourse.com/en/News%20and%20Events/MarketMessages/pages/MarketMsg1669.aspx)
        * [Ashura 2026](https://web.archive.org/web/20261224111229/https://bahrainbourse.com/en/News%20and%20Events/MarketMessages/pages/MarketMsg1703.aspx)
        * [New Year's Day 2027](https://web.archive.org/web/20261230164741/https://bahrainbourse.com/en/News%20and%20Events/MarketMessages/pages/MarketMsg2051.aspx)
    """

    # Eid al-Fitr.
    eid_al_fitr = tr("عيد الفطر")

    # Eid al-Adha.
    eid_al_adha = tr("عيد الأضحى")

    special_public_holidays = {
        2026: (
            (MAR, 23, eid_al_fitr),
            (MAR, 24, eid_al_fitr),
            # Labor Day.
            (MAY, 3, tr("عيد العمال")),
            (MAY, 26, eid_al_adha),
            (MAY, 31, eid_al_adha),
            # Ashura.
            (JUN, 28, tr("عاشوراء")),
        ),
        # New Year's Day.
        2027: (JAN, 3, tr("رأس السنة الميلادية")),
    }
