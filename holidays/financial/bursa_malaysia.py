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

from holidays.calendars.gregorian import APR, AUG, DEC
from holidays.constants import PUBLIC
from holidays.countries.malaysia import Malaysia
from holidays.groups import StaticHolidays
from holidays.helpers import tr
from holidays.mixins.child_entity import ChildEntity


class BursaMalaysia(ChildEntity, Malaysia):
    """Bursa Malaysia (MYX) holidays.

    The exchange follows Malaysian federal public holidays observed in the
    Federal Territory of Kuala Lumpur. Weekend holidays are excluded; when a
    public holiday falls on Sunday, the following Monday observed holiday
    is kept. Malaysia does not observe Awal Muharam, but Bursa still closes
    on the following Monday when it falls on Sunday.

    References:
        * [2006](https://web.archive.org/web/20060716155250/http://www.bursamalaysia.com:80/website/bm/about_us/our_holidays.html)
        * [2007](https://web.archive.org/web/20070526050541/http://www.bursamalaysia.com:80/website/bm/about_us/our_holidays.html)
        * [2011-2012](https://web.archive.org/web/20111105191658/http://www.bursamalaysia.com/website/bm/about_us/our_holidays.html)
        * [2012](https://web.archive.org/web/20120506151242/http://www.bursamalaysia.com/website/bm/about_us/our_holidays.html)
        * [2013-2014](https://web.archive.org/web/20130807070817/http://www.bursamalaysia.com/corporate/about-us/holidays/)
        * [2015](https://web.archive.org/web/20150223155856/http://www.bursamalaysia.com/corporate/about-us/holidays/)
        * [2016](https://web.archive.org/web/20160115172333/http://www.bursamalaysia.com/corporate/about-us/holidays/)
        * [2017](https://web.archive.org/web/20170113041218/http://www.bursamalaysia.com/corporate/about-us/holidays/)
        * [2018](https://web.archive.org/web/20181224130446/http://www.bursamalaysia.com:80/corporate/about-us/holidays)
        * [2019-2020](https://web.archive.org/web/20191210044334/https://www.bursamalaysia.com/about_bursa/about_us/calendar)
        * [2020-2021](https://web.archive.org/web/20201210045038/https://www.bursamalaysia.com/about_bursa/about_us/calendar)
        * [2022](https://web.archive.org/web/20220111170725/https://www.bursamalaysia.com/about_bursa/about_us/calendar)
        * [2023-2024](https://web.archive.org/web/20240101135520/https://www.bursamalaysia.com/about_bursa/about_us/calendar)
        * [2025-2026](https://web.archive.org/web/20260911115934/https://www.bursamalaysia.com/about_bursa/about_us/calendar)
        * [Closure for Thaipusam, Jan 23, 2008](https://web.archive.org/web/20261130162925/https://ir2.chartnexus.com/axisreit/onenew.php?id=1227339&type=Announcement)
        * [Closure for Eid al-Adha, Dec 8, 2008](https://web.archive.org/web/20261210015310/https://mondovisione.com/media-and-resources/news/closure-of-bursa-malaysia-berhad-market-holiday-december-8-2011124/)
        * [Closure for Awal Muharam, Jul 8, 2024](https://web.archive.org/web/20261130072337/https://www.thestar.com.my/business/business-news/2024/07/03/bursa-malaysia-to-close-on-july-8-for-awal-muharram)
        * [Closure for Chinese New Year, Feb 17-18, 2026](https://web.archive.org/web/20261130072355/https://www.thestar.com.my/business/business-news/2026/02/11/bursa-malaysia-closed-for-cny-holiday-on-feb-17-18)
        * [Closure for Eid al-Fitr, Mar 20-23, 2026](https://web.archive.org/web/20261130072357/https://www.thestar.com.my/business/business-news/2026/03/18/bursa-malaysia-subsidiaries-to-be-closed-in-conjunction-with-hari-raya-aidilfitri)
        * [Closure for Eid al-Adha, Agong's Birthday and Vesak, May 27 and Jun 1-2, 2026](https://web.archive.org/web/20261130072414/https://www.thestar.com.my/business/business-news/2026/05/20/bursa-malaysia-closed-for-public-holidays-on-may-27-june-1-2)
    """

    country = None  # type: ignore[assignment]
    market = "XKLS"
    parent_entity = Malaysia
    parent_entity_subdivision_code = "14"
    subdivisions: tuple[str, ...] = ()
    subdivisions_aliases: dict[str, str] = {}
    supported_categories = (PUBLIC,)
    start_year = 2006

    def __init__(self, *args, **kwargs):
        StaticHolidays.__init__(self, BursaMalaysiaStaticHolidays)
        super().__init__(*args, **kwargs)

    def _populate_subdiv_holidays(self) -> None:
        # Islamic New Year.
        self.dts_observed.update(self._add_islamic_new_year_day(tr("Awal Muharam")))

        super()._populate_subdiv_holidays()

        for dt in tuple(self.keys()):
            if dt.year == self._year and self._is_weekend(dt):
                self.pop(dt)


class XKLS(BursaMalaysia):
    pass


class MYX(BursaMalaysia):
    pass


class BursaMalaysiaStaticHolidays:
    """Bursa Malaysia (MYX) special holidays.

    References:
        * [2007-04-26](https://web.archive.org/web/20251206213120/https://www.upi.com/Top_News/2007/04/26/Malaysias-new-king-installed/38011177613216/)
        * [2010-12-31](https://web.archive.org/web/20110131132209/http://bursa.listedcompany.com:80/newsroom/Media_Release_30Dec2010.pdf)
        * [2011-08-30](https://web.archive.org/web/20261210015116/https://mondovisione.com/media-and-resources/news/closure-of-bursa-malaysia-in-conjunction-with-hari-raya-aidil-fitri-and-national-201188/)
    """

    special_public_holidays = {
        # Day of Installation of the 13th Yang di-Pertuan Agong.
        2007: (APR, 26, tr("Hari Pertabalan Yang di-Pertuan Agong ke-13")),
        # Additional holiday.
        2010: (DEC, 31, tr("Cuti Peristiwa")),
        # Eid al-Fitr.
        2011: (AUG, 30, tr("Hari Raya Puasa")),
        # Day of Installation of the 14th Yang di-Pertuan Agong.
        2012: (APR, 11, tr("Hari Pertabalan Yang di-Pertuan Agong ke-14")),
    }
