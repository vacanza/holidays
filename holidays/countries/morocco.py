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

from holidays.calendars import _CustomIslamicHolidays
from holidays.calendars.gregorian import JAN, FEB, MAR, APR, MAY, JUN, JUL, AUG, SEP, OCT, NOV, DEC
from holidays.constants import GOVERNMENT, PUBLIC
from holidays.groups import IslamicHolidays, InternationalHolidays
from holidays.helpers import tr
from holidays.holiday_base import HolidayBase


class Morocco(HolidayBase, InternationalHolidays, IslamicHolidays):
    """Morocco holidays.

    References:
        * <https://fr.wikipedia.org/wiki/Fêtes_et_jours_fériés_au_Maroc>
        * Legislation:
            * [Décret n° 2-77-169 du 28 février 1977 (Public Sector - Consolidated Arabic)](https://web.archive.org/web/20261203173624/https://www.sgg.gov.ma/Portals/1/2_77_169.pdf)
            * [Décret n° 2-77-169 du 28 février 1977 (Public Sector - Original French BO n° 3358)](https://web.archive.org/web/20261203173614/https://www.sgg.gov.ma/BO/bo_fr/1977/bo_3358_fr.pdf)
            * [Décret n° 2-79-546 du 14 novembre 1979 (Oued Ed-Dahab Day - French BO n° 3500)](https://web.archive.org/web/20261203175204/https://www.sgg.gov.ma/BO/bo_fr/1979/bo_3500_fr.pdf)
            * [Décret n° 2-00-166 du 10 mai 2000 (Throne & Youth Days - French BO n° 4796)](https://web.archive.org/web/20261203175137/https://www.sgg.gov.ma/BO/bo_fr/2000/bo_4796_fr.pdf)
            * [Décret n° 2-04-426 du 29 décembre 2004 (Private Sector - French BO n° 5280)](https://web.archive.org/web/20261203173820/https://natlex.ilo.org/dyn/natlex2/natlex2/files/download/70104/MAR-70104.pdf)
            * [Décret n° 2-23-688 du 5 décembre 2023 (Amazigh New Year - Consolidated Arabic BO n° 7256)](https://web.archive.org/web/20261203175725/https://www.sgg.gov.ma/Portals/1/textesconsolides/2_77_169.pdf)
            * [Décrets n° 2-25-1140 & n° 2-26-14 du 27 janvier 2026 (Unity Day - French BO n° 7480)](https://web.archive.org/web/20261203173958/https://www.sgg.gov.ma/BO/FR/2873/2026/BO_7480_fr.pdf)
        * Religious & National Holidays (maroc.ma):
            * [Arabic](https://web.archive.org/web/20261203124753/https://maroc.ma/ar/المغرب/الأعياد-الدينية-والوطنية)
            * [English](https://web.archive.org/web/20261203125218/https://maroc.ma/en/morocco/religious-and-national-holidays)
            * [French](https://web.archive.org/web/20261203125509/https://maroc.ma/fr/le-maroc/fetes-nationales-et-religieuses)
            * [Spanish](https://web.archive.org/web/20261203125744/https://maroc.ma/es/marruecos/fiestas-nacionales-y-religiosas)
            * [Tamazight](https://web.archive.org/web/20261203125042/https://maroc.ma/amz/ⵍⵎⵖⵔⵉⴱ/ⵜⴰⵍⴳⴰⵎⵜ-ⵏ-ⵜⴼⵓⴳⵍⵉⵡⵉⵏ)
        * Working Hours and Public Holidays (MMSP):
            * [Arabic](https://web.archive.org/web/20261203124101/https://www.mmsp.gov.ma/ar/وظائفنا/ساعات-العمل-والعطل-الرسمية)
            * [French](https://web.archive.org/web/20261203123048/https://www.mmsp.gov.ma/fr/nos-metiers/horaires-de-travail-et-jours-fériés)
            * [French (earlier capture)](https://web.archive.org/web/20260606234454/https://mmsp.gov.ma/fr/nos-metiers/horaires-de-travail-et-jours-fériés)
            * [2011-2012, 2014, 2017-2021, 2023 Historical Records](https://web.archive.org/web/20230303001626/http://www.mmsp.gov.ma/fr/pratiques.aspx?id=38)
        * [Moroccan Public Holidays (Maintained Summary)](https://web.archive.org/web/20261008102019/https://www.wadifa-info.com/fr/jours-feries-maroc)

    Islamic Holidays Exact Dates:
        * Eid al-Fitr:
            * [2001](https://web.archive.org/web/20261203170025/https://lematin.ma/journal/2001/Demain-Aid-Al-Fitr/10819.html)
            * [2002](https://lematin.ma/journal/2002/S-M--le-Roi-accomplit-la-priere-de-l-Aid-Al-Fitr-a-la-mosquee-Ahl-Fes/23176.html)
            * [2003](https://web.archive.org/web/20261203165212/https://lematin.ma/journal/2003/Amir-Al-Mouminine-accomplit-la-priere-de-Aid-Al-Fitr/34888.html)
            * [2004](https://web.archive.org/web/20261203164838/https://lematin.ma/journal/2004/Le-Souverain-recoit-les-voeux-a-l-occasion-de-l-Aid--S-M--le-Roi-accomplit-la-priere-de-l-Aid-Al-Fitr-a-la-mosquee-Ahl-F_Le-Souverain-recoit-les-voeux-a-l-occasion-de-l-Aid--S-M--le-Roi-accomplit-la-priere-de-l-Aid-Al-Fitr-a-la-mosquee-Ahl-Fes/47066.html)
            * [2005](https://web.archive.org/web/20261203164349/https://lematin.ma/journal/2005/Aid-Al-Fitr-celebre-demain-au-Maroc/55745.html)
            * [2006](https://web.archive.org/web/20261203163814/https://lematin.ma/journal/2006/Activites-Royales_S-M--le-Roi-Mohammed-VI-accomplit-la-priere-de-l-Aid-Al-Fitr-recoit-les-voeux-et-les-marques-de-fidelite-du-peuple/70587.html)
            * [2007](https://web.archive.org/web/20261203163819/https://www.bladi.net/aid-al-fitr-maroc.html)
            * [2008](https://web.archive.org/web/20261203162125/https://lematin.ma/journal/2008/Le-Maroc-celebre-aujourd-hui-Aid-al-Fitr/99139.html)
            * [2009](https://web.archive.org/web/20261203162103/https://www.bladi.net/l-aid-al-fitr-lundi-au-maroc.html)
            * [2010](https://web.archive.org/web/20261203162035/https://www.bladi.net/aid-al-fitr-2010-maroc.html)
            * [2011](https://web.archive.org/web/20261203155726/https://www.bladi.net/aid-al-fitr-mercredi-31-aout-maroc.html)
            * [2012](https://web.archive.org/web/20261203160746/https://www.bladi.net/aid-al-fitr-2012-maroc.html)
            * [2013](https://web.archive.org/web/20261203160007/https://www.bladi.net/aid-al-fitr-vendredi-8-aout-maroc.html)
            * [2014](https://web.archive.org/web/20261203161347/https://www.bladi.net/aid-al-fitr-mardi-29-juillet-maroc,39967.html)
            * [2015](https://web.archive.org/web/20261203154134/https://www.bladi.net/aid-al-fitr-2015-maroc,42564.html)
            * [2016](https://web.archive.org/web/20160718123451/http://www.mapexpress.ma/actualite/activites-royales/sm-le-roi-amir-al-mouminine-accomplira-la-priere-de-aid-al-fitr-a-la-mosquee-mohammadi-au-quartier-des-habous-a-casablanca)
            * [2017](https://web.archive.org/web/20261203154217/https://fr.le360.ma/societe/aid-al-fitr-celebre-au-maroc-lundi-26-juin-124893/)
            * [2018](https://web.archive.org/web/20211203191617/https://telquel.ma/2018/06/14/laid-sera-celebre-le-vendredi-15-juin-au-maroc_1598905)
            * [2019](https://web.archive.org/web/20220120142758/https://medias24.com/2019/06/04/aid-al-fitr-2019-celebre-le-mercredi-5-juin-au-maroc-officiel/)
            * [2020](https://web.archive.org/web/20210902015220/https://lematin.ma/express/2020/id-al-fitr-celebre-dimanche-maroc/337900.html)
            * [2021](https://web.archive.org/web/20210731025258/https://medias24.com/2021/05/12/voici-la-date-officielle-de-aid-al-fitr-2021-1442/)
            * [2022](https://web.archive.org/web/20251127185031/https://fr.le360.ma/societe/aid-al-fitr-celebre-ce-lundi-2-mai-2022-au-maroc-259358/)
            * [2023](https://web.archive.org/web/20230606091156/https://medias24.com/2023/04/20/officiel-aid-al-fitr-sera-fete-samedi-22-avril-2023/)
            * [2024](https://web.archive.org/web/20261203152031/https://snrtnews.com/fr/article/aid-al-fitr-celebre-mercredi-au-maroc-94884)
            * [2025](https://web.archive.org/web/20261203152157/https://snrtnews.com/fr/article/aid-al-fitr-celebre-lundi-au-maroc-118453)
            * [2026](https://web.archive.org/web/20260321014256/https://telquel.ma/instant-t/2026/03/19/aid-al-fitr-celebre-vendredi-au-maroc-ministere-des-habous-et-des-affaires-islamiques_1979776/)
        * Eid al-Adha:
            * [2002](https://web.archive.org/web/20261203165637/https://lematin.ma/journal/2002/Amir-Al-Mouminine-accomplit-la-priere-de-Aid-Al-Adha/13323.html)
            * [2003](https://web.archive.org/web/20261203165232/https://lematin.ma/journal/2003/Aid-Al-Adha-celebre-mercredi-12-fevrier/25226.html)
            * [2004](https://web.archive.org/web/20261203164844/https://lematin.ma/journal/2004/L-Aid-Al-Adha-celebre-dimanche-1er-fevrier/36569.html)
            * [2005](https://web.archive.org/web/20261203164355/https://lematin.ma/journal/2005/Aid-Al-Adha-le-vendredi-21-janvier/49305.html)
            * [2006 (Jan 11)](https://web.archive.org/web/20261203163903/https://lematin.ma/journal/2006/Fete_L-Aid-Al-Adha-sera-celebre-le-mercredi-11-janvier-2006/58943.html)
            * [2006 (Dec 31)](https://web.archive.org/web/20261203163920/https://www.bladi.net/maroc-aid-al-adha-celebre-le-31-decembre.html)
            * [2007](https://web.archive.org/web/20261203163927/https://lematin.ma/journal/2006/Amir-Al-Mouminine-accomplit-la-priere-de-Aid-Al-Adha-a-la-mosquee-Ahl-Fes-a-Rabat-et-recoit-les-voeux/77708.html)
            * [2008](https://web.archive.org/web/20261203162216/https://www.agadirinou.com/le-1er-dou-al-hijja-dimanche-et-aid-al-adha-mardi-9-decembre/)
            * [2009](https://web.archive.org/web/20261203162303/https://www.bladi.net/date-aid-al-adha-maroc.html)
            * [2010](https://web.archive.org/web/20261203162250/https://www.bladi.net/aid-el-kebir-2010-maroc.html)
            * [2011](https://web.archive.org/web/20261203155739/https://www.bladi.net/aid-al-adha-2011-maroc.html)
            * [2012](https://web.archive.org/web/20261203160657/https://www.bladi.net/aid-al-adha-2012-maroc.html)
            * [2013](https://web.archive.org/web/20261203160310/https://www.bladi.net/aid-al-adha-2013-maroc.html)
            * [2014](https://web.archive.org/web/20261203161352/https://www.bladi.net/aid-al-adha-2014-maroc,40317.html)
            * [2015](https://web.archive.org/web/20261203152237/https://www.infomediaire.net/newsarchives/officiel-aid-al-adha-celebre-le-jeudi-24-septembre-au-maroc/)
            * [2016](https://web.archive.org/web/20250728143119/https://medias24.com/2016/09/03/maroc-laid-al-adha-lundi-12-septembre-officiel/)
            * [2017](https://web.archive.org/web/20260710145308/https://fr.le360.ma/societe/officiel-voici-la-date-de-celebration-de-laid-al-adha-au-maroc-132301/)
            * [2018](https://web.archive.org/web/20211203201852/https://telquel.ma/2018/08/13/laid-al-adha-sera-celebre-le-mercredi-22-aout-au-maroc_1607141)
            * [2019](https://web.archive.org/web/20261203152349/https://fr.le360.ma/societe/officiel-aid-al-adha-sera-celebre-le-lundi-12-aout-195570/)
            * [2020](https://web.archive.org/web/20210417200313/https://www.h24info.ma/maroc/laid-al-adha-sera-celebre-le-vendredi-31-juillet-ministere-des-habous/)
            * [2021](https://web.archive.org/web/20261203154338/https://fr.le360.ma/societe/officiel-laid-al-adha-celebree-le-mercredi-21-juillet-au-maroc-241858/)
            * [2022](https://web.archive.org/web/20220817164503/https://medias24.com/2022/06/29/officiel-aid-al-adha-sera-celebre-le-10-juillet-au-maroc/)
            * [2023](https://web.archive.org/web/20230630060951/https://medias24.com/2023/06/18/voici-la-date-de-aid-al-adha-2023-1444-officiel/)
            * [2024](https://web.archive.org/web/20240918143426/https://medias24.com/2024/06/07/officiel-aid-al-adha-1445-sera-celebre-le-17-juin-2024/)
            * [2025](https://web.archive.org/web/20261203154526/https://lecollimateur.ma/185388)
            * [2026](https://web.archive.org/web/20260614230125/https://medias24.com/2026/05/17/aid-al-adha-sera-celebre-le-mercredi-27-mai-2026-officiel-1679147/)
        * Islamic New Year:
            * [2002](https://web.archive.org/web/20261203165643/https://lematin.ma/journal/2002/Nouvel-an-de-l-Hegire--Message-de-S-M--le-Roi-aux-Souverains-Emirs-et-chefs-d-Etat-des-pays-islamiques/14075.html)
            * [2003](https://web.archive.org/web/20261203165226/https://lematin.ma/journal/2003/Aujourd-et-8217hui-1er-Moharram-de-la-nouvelle-annee-de-l-et-8217Hegire-1424/26318.html)
            * [2004](https://web.archive.org/web/20261203164851/https://lematin.ma/journal/2004/A-l-occasion-du-Nouvel-an-de-l-Hegire--Amir-Al-Mouminine-felicite-les-dirigeants-des-pays-islamiques/37503.html)
            * [2005](https://web.archive.org/web/20261203164509/https://lematin.ma/journal/2005/Messages-de-voeux-de-S-M--le-Roi-aux-dirigeants-musulmans--Determination-a-preserver-l-image-de-l-Islam-tolerant/50398.html)
            * [2006](https://web.archive.org/web/20261203164109/https://lematin.ma/journal/2006/Fete_Celebration-aujourd-hui-de-l-Achoura/60291.html)
            * [2007](https://web.archive.org/web/20261203164008/https://aujourdhui.ma/societe/les-enseignants-suspendent-leur-greve-47091)
            * [2008 (Jan 10)](https://web.archive.org/web/20261203163258/https://lematin.ma/journal/2008/Nouvel-An-De-L-hegire_Le-1er-Moharram-1429-celebre-ce-jeudi/78866.html)
            * [2008 (Dec 29)](https://web.archive.org/web/20261203162545/https://dafina.net/forums/read.php?50,237185)
            * [2009](https://web.archive.org/web/20261203162553/https://lematin.ma/journal/2009/Activite-Royale_Amir-Al-Mouminine-accomplit-la-priere-du-vendredi-a-la-mosquee-Sounna-a-Bouarfa/124867.html)
            * [2010](https://web.archive.org/web/20261203162600/https://lematin.ma/journal/2010/Le-1er-Moharram-de-l-an-1432-de-l-Hegire-celebre-mardi/143042.html)
            * [2011](https://web.archive.org/web/20261203155908/https://www.bladi.net/fatih-moharram-1433-calendrier-musulman.html)
            * [2012](https://web.archive.org/web/20261203160905/https://www.bladi.net/fatih-moharam-1434-vendredi-maroc.html)
            * [2013](https://web.archive.org/web/20131106211104/http://www.bladi.net/fatih-moharram-maroc.html)
            * [2014](https://web.archive.org/web/20261203161446/https://lematin.ma/express/2014/croissant-lunaire_le-1er-moharram-dimanche-26-octobre/211144.html)
            * [2015](https://web.archive.org/web/20261203150629/https://fr.le360.ma/societe/le-nouvel-an-de-lhegire-1437-celebre-jeudi-15-octobre-au-maroc-54247/)
            * [2016](https://web.archive.org/web/20261203154538/https://fr.le360.ma/societe/jour-ferie-le-1er-moharram-sera-lundi-89587/)
            * [2017](https://web.archive.org/web/20251127091536/https://fr.le360.ma/societe/officiel-jour-ferie-voici-la-date-du-1er-moharram-135665/)
            * [2018](https://web.archive.org/web/20261203154926/https://lematin.ma/express/2018/1er-moharram-mardi-11-septembre/300418.html)
            * [2019](https://web.archive.org/web/20261203154821/https://fr.hespress.com/92664-le-1er-moharram-de-la-nouvelle-annee-de-lhegire-1441-correspondra-au-dimanche-1er-septembre-2019.html)
            * [2020](https://web.archive.org/web/20261203154926/https://lematin.ma/express/2020/officiel-maroc-fete-nouvel-an-lhegire-vendredi/342920.html)
            * [2021](https://web.archive.org/web/20261203150809/https://snrtnews.com/fr/article/le-1er-moharram-1443-correspond-au-10-aout-2021-16086)
            * [2022](https://web.archive.org/web/20220815181628/https://medias24.com/2022/07/29/le-1er-moharram-nouvel-an-de-lhegire-samedi-30-juillet-2022-officiel/)
            * [2023](https://web.archive.org/web/20230719100803/https://medias24.com/2023/07/18/le-1er-moharram-1445-correspond-au-mercredi-19-juillet-2023-officiel/)
            * [2024](https://web.archive.org/web/20261203152959/https://snrtnews.com/fr/article/le-1er-moharram-de-la-nouvelle-annee-de-lhegire-1446-correspondra-au-dimanche-7-juillet)
            * [2025](https://web.archive.org/web/20261203153230/https://snrtnews.com/fr/article/ministere-le-1er-moharram-de-la-nouvelle-annee-de-lhegire-1447-correspond-au-vendredi-27)
            * [2026](https://web.archive.org/web/20261203150816/https://snrtnews.com/fr/article/le-1er-moharram-du-nouvel-an-de-lhegire-1448-correspond-au-mercredi-17-juin-153811)
        * Prophet's Birthday:
            * [2002](https://web.archive.org/web/20261203165742/https://lematin.ma/journal/2002/Aid-Al-Mawlid-samedi-25-mai/16594.html)
            * [2003](https://web.archive.org/web/20261203165355/https://lematin.ma/journal/2003/Aid-Al-Mawlid-sera-celebre-mercredi-14-mai-2003/28647.html)
            * [2004](https://web.archive.org/web/20261203164924/https://lematin.ma/journal/2004/Aid-Al-Mawlid-celebre-le-dimanche-2-mai-prochain/39670.html)
            * [2005](https://web.archive.org/web/20261203164416/https://lematin.ma/journal/2005/Le-moussem-des-cierges-une-tradition-propre-a-Sale/53192.html)
            * [2006](https://web.archive.org/web/20261203164116/https://lematin.ma/journal/2006/Fete_Celebration-aujourd-hui-de-la-naissance-du-Prophete-Sidna-Mohammed/62450.html)
            * [2007](https://web.archive.org/web/20261203164125/https://lematin.ma/journal/2007/Aid-Al-Mawlid-Annabaoui-correspondra-au-1er-avril-prochain/3865.html)
            * [2008](https://web.archive.org/web/20261203162405/https://lematin.ma/express/2008/Chose-religieuse-au-Maroc_Une-structure-coiffee-par-la-commanderie-des-croyants/87740.html)
            * [2009](https://web.archive.org/web/20261203162500/https://www.bladi.net/aid-al-mawlid-graces.html)
            * [2010](https://web.archive.org/web/20261203162534/https://lematin.ma/journal/2010/Flache---_Aid-Al-Mawlid-Annabawi-celebre-samedi-27-fevrier-2010/128038.html)
            * [2011](https://web.archive.org/web/20261203155720/https://lematin.ma/journal/2011/Aid-Al-Mawlid_A-chacun-sa-fete/146935.html)
            * [2012](https://web.archive.org/web/20261203161045/https://www.bladi.net/aid-al-mawlid-annabawi.html)
            * [2013](https://web.archive.org/web/20261203155959/https://www.bladi.net/aid-al-mawlid-24-janvier-maroc.html)
            * [2014](https://web.archive.org/web/20261203161529/https://www.bladi.net/aid-al-mawlid-14-janvier-maroc.html)
            * [2015 (Jan 4)](https://web.archive.org/web/20261203153341/https://fr.le360.ma/societe/laid-al-mawlid-le-4-janvier-2015-27957/)
            * [2015 (Dec 24)](https://web.archive.org/web/20261203153331/https://fr.le360.ma/societe/aid-al-mawlid-et-noel-le-24-decembre-59737/)
            * [2016](https://web.archive.org/web/20261203153535/https://fr.le360.ma/societe/aid-al-mawlid-celebre-le-lundi-12-decembre-97679/)
            * [2017](https://web.archive.org/web/20261203153613/https://fr.le360.ma/societe/voici-la-date-de-laid-al-mawlid-143741/)
            * [2018](https://web.archive.org/web/20261203154944/https://barlamane.com/fr/aid-al-mawlid-annabaoui-sera-celebre-le-mardi-20-novembre-2018/)
            * [2019](https://web.archive.org/web/20191105105838/http://fr.le360.ma/societe/officiel-aid-al-mawlid-annabaoui-celebre-le-10-novembre-au-maroc-201292)
            * [2020](https://web.archive.org/web/20261203153637/https://lematin.ma/express/2020/aid-al-mawlid-annabaoui-celebre-jeudi-29-octobre/346204.html)
            * [2021](https://web.archive.org/web/20261203153640/https://snrtnews.com/fr/article/le-maroc-fetera-aid-al-mawlid-annabaoui-mardi-19-octobre-20543)
            * [2022](https://web.archive.org/web/20261203155128/https://fr.le360.ma/societe/voici-la-date-de-la-celebration-de-laid-al-mawlid-au-maroc-267585/)
            * [2023](https://web.archive.org/web/20230926113923/https://medias24.com/2023/09/15/aid-al-mawlid-sera-celebre-le-28-septembre-officiel/)
            * [2024](https://web.archive.org/web/20261203153834/https://fr.le360.ma/societe/aid-al-mawlid-annabaoui-sera-celebre-au-maroc-le-lundi-16-septembre_FXBW4PDIWFCWHCBEWZWZQSBIW4/)
            * [2025](https://web.archive.org/web/20250825213829/https://medias24.com/2025/08/23/aid-al-mawlid-sera-celebre-le-vendredi-5-septembre-officiel/)
            * [2026](https://web.archive.org/web/20261203150925/https://snrtnews.com/fr/article/le-1er-rabie-i-1448-correspond-au-vendredi-14-aout-aid-al-mawlid-annabaoui-celebre-le-mardi)

    Islamic holidays dates are announced by the Ministry of Habous and Islamic Affairs after
    the local crescent sighting, and often differ by one day from other countries.
    """

    country = "MA"
    default_language = "ar"
    # %s (estimated).
    estimated_label = tr("%s (تقديري)")
    supported_categories = (GOVERNMENT, PUBLIC)
    supported_languages = ("ar", "en_US", "es", "fr", "hi", "ur_PK", "zgh")
    # Décret n° 2-77-169 du 28 février 1977.
    start_year = 1978

    def __init__(self, *args, islamic_show_estimated: bool = True, **kwargs):
        """
        Args:
            islamic_show_estimated:
                Whether to add "estimated" label to Islamic holidays name
                if holiday date is estimated.

        In Morocco, Islamic holidays usually fall a day later than the
        corresponding dates in the Umm al-Qura calendar.
        """
        InternationalHolidays.__init__(self)
        IslamicHolidays.__init__(
            self,
            cls=MoroccoIslamicHolidays,
            show_estimated=islamic_show_estimated,
            calendar_delta_days=+1,
        )
        super().__init__(*args, **kwargs)

    def _populate_public_holidays(self):
        # Décret n° 2-77-169 du 28 février 1977.
        # Décret n° 2-04-426 du 29 décembre 2004.

        # Proclamation of Independence Day.
        self._add_holiday_jan_11(tr("ذكرى تقديم وثيقة الاستقلال"))

        # Décret n° 2-23-1000 du 5 décembre 2023.
        if self._year >= 2024:
            # Amazigh New Year.
            self._add_holiday_jan_14(tr("رأس السنة الأمازيغية"))

        # Labor Day.
        self._add_labor_day(tr("عيد العمال"))

        # Throne Day.
        name = tr("عيد العرش")
        # Décret n° 2-00-166 du 10 mai 2000 - Date changed from Mar 3 to Jul 30.
        if self._year >= 2000:
            self._add_holiday_jul_30(name)
        else:
            self._add_holiday_mar_3(name)

        # Décret n° 2-79-546 du 14 novembre 1979.
        if self._year >= 1980:
            # Oued Ed-Dahab Day.
            self._add_holiday_aug_14(tr("ذكرى استرجاع إقليم وادي الذهب"))

        # Revolution Day.
        self._add_holiday_aug_20(tr("ذكرى ثورة الملك والشعب"))

        # Youth Day.
        name = tr("عيد الشباب")
        # Décret n° 2-00-166 du 10 mai 2000 - Date changed from Jul 9 to Aug 21.
        if self._year >= 2000:
            self._add_holiday_aug_21(name)
        else:
            self._add_holiday_jul_9(name)

        # Décret n° 2-26-14 du 27 janvier 2026.
        if self._year >= 2026:
            # Unity Day.
            self._add_holiday_oct_31(tr("عيد الوحدة"))

        # Green March.
        self._add_holiday_nov_6(tr("ذكرى المسيرة الخضراء"))

        # Independence Day.
        self._add_holiday_nov_18(tr("عيد الاستقلال"))

        # Eid al-Fitr.
        self._add_eid_al_fitr_day(tr("عيد الفطر"))

        # Eid al-Adha.
        self._add_eid_al_adha_day(tr("عيد الأضحى"))

        # Islamic New Year.
        self._add_islamic_new_year_day(tr("رأس السنة الهجرية"))

        # Prophet's Birthday.
        self._add_mawlid_day(tr("عيد المولد النبوي"))

    def _populate_government_holidays(self):
        # Décret n° 2-77-169 du 28 février 1977.

        # New Year's Day.
        self._add_new_years_day(tr("رأس السنة الميلادية"))

        # Eid al-Fitr.
        self._add_eid_al_fitr_day_two(tr("عيد الفطر"))

        # Eid al-Adha.
        self._add_eid_al_adha_day_two(tr("عيد الأضحى"))

        # Prophet's Birthday.
        self._add_mawlid_day_two(tr("عيد المولد النبوي"))


class MoroccoIslamicHolidays(_CustomIslamicHolidays):
    EID_AL_ADHA_DATES_CONFIRMED_YEARS = (2002, 2026)
    EID_AL_ADHA_DATES = {
        2004: (FEB, 1),
        2005: (JAN, 21),
        2006: ((JAN, 11), (DEC, 31)),
        2012: (OCT, 26),
        2017: (SEP, 1),
        2020: (JUL, 31),
        2026: (MAY, 27),
    }

    EID_AL_FITR_DATES_CONFIRMED_YEARS = (2001, 2026)
    EID_AL_FITR_DATES = {
        2002: (DEC, 5),
        2003: (NOV, 25),
        2004: (NOV, 14),
        2007: (OCT, 13),
        2008: (OCT, 1),
        2010: (SEP, 10),
        2016: (JUL, 6),
        2018: (JUN, 15),
        2020: (MAY, 24),
        2021: (MAY, 13),
        2022: (MAY, 2),
        2024: (APR, 10),
        2026: (MAR, 20),
    }

    HIJRI_NEW_YEAR_DATES_CONFIRMED_YEARS = (2002, 2026)
    HIJRI_NEW_YEAR_DATES = {
        2002: (MAR, 15),
        2006: (JAN, 30),
        2008: ((JAN, 10), (DEC, 29)),
        2009: (DEC, 18),
        2010: (DEC, 7),
        2018: (SEP, 11),
        2022: (JUL, 30),
        2023: (JUL, 19),
        2024: (JUL, 7),
    }

    MAWLID_DATES_CONFIRMED_YEARS = (2002, 2026)
    MAWLID_DATES = {
        2005: (APR, 21),
        2006: (APR, 10),
        2008: (MAR, 20),
        2013: (JAN, 24),
        2018: (NOV, 20),
        2020: (OCT, 29),
        2026: (AUG, 25),
    }


class MA(Morocco):
    pass


class MOR(Morocco):
    pass
