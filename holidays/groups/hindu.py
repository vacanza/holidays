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

from calendar import isleap
from collections.abc import Iterable
from datetime import date

from holidays.calendars.gregorian import APR, MAY, AUG, _timedelta
from holidays.calendars.hindu import _HinduLunisolar
from holidays.groups.eastern import EasternCalendarHolidays


class HinduCalendarHolidays(EasternCalendarHolidays):
    """
    Hindu lunisolar calendar holidays.
    """

    def __init__(self, cls=None, *, show_estimated=False) -> None:
        self._hindu_calendar = cls() if cls else _HinduLunisolar()
        self._hindu_calendar_show_estimated = show_estimated

    @property
    def _ram_navami(self) -> date | None:
        """
        Return Ram Navami date.
        """
        return self._hindu_calendar.ram_navami_date(self._year)[0]

    def _add_hindu_calendar_holiday(
        self, name: str, dt_estimated: tuple[date | None, bool], days_delta: int = 0
    ) -> date | None:
        """
        Add Hindu calendar holiday.

        Adds customizable estimation label to holiday name if holiday date
        is an estimation.
        """

        return self._add_eastern_calendar_holiday(
            name,
            dt_estimated,
            show_estimated=self._hindu_calendar_show_estimated,
            days_delta=days_delta,
        )

    def _add_hindu_calendar_holiday_set(
        self, name: str, dts_estimated: Iterable[tuple[date, bool]], days_delta: int = 0
    ) -> set[date]:
        """
        Add Hindu calendar holidays.

        Adds customizable estimation label to holiday name if holiday date
        is an estimation.
        """
        return self._add_eastern_calendar_holiday_set(
            name,
            dts_estimated,
            show_estimated=self._hindu_calendar_show_estimated,
            days_delta=days_delta,
        )

    def _add_adi_shankaracharya_jayanti(self, name) -> date | None:
        """
        Add Adi Shankaracharya Jayanti.

        Adi Shankaracharya Jayanti commemorates the birth anniversary
        of Adi Shankaracharya, the renowned Hindu philosopher and
        theologian who consolidated the doctrine of Advaita Vedanta.
        It is observed on the fifth day (Panchami) of the bright
        fortnight of the Hindu month of Vaisakha (April/May).

        https://en.wikipedia.org/wiki/Adi_Shankara
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.adi_shankaracharya_jayanti_date(self._year),
        )

    def _add_anant_chaturdashi(self, name) -> date | None:
        """
        Add Anant Chaturdashi.

        Anant Chaturdashi is a Hindu festival dedicated to Lord Vishnu
        in his Ananta form. It is observed on the fourteenth day
        (Chaturdashi) of the bright fortnight of the Hindu month of
        Bhadrapada (August/September).

        https://en.wikipedia.org/wiki/Anant_Chaturdashi
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.anant_chaturdashi_date(self._year)
        )

    def _add_basant_panchami(self, name) -> date | None:
        """
        Add Basant Panchami.

        Basant Panchami, also known as Vasant Panchami, is a Hindu festival
        dedicated to Goddess Saraswati and marks the arrival of spring.
        It is observed on the fifth day (Panchami) of the bright fortnight
        of the Hindu month of Magha (January/February).

        https://en.wikipedia.org/wiki/Vasant_Panchami
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.basant_panchami_date(self._year)
        )

    def _add_bathukamma(self, name) -> date | None:
        """
        Add Bathukamma Festival.

        Bathukamma is a floral festival celebrated predominantly in Telangana
        and some parts of Andhra Pradesh. It starts on Mahalaya Amavasya.
        https://en.wikipedia.org/wiki/Bathukamma
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.bathukamma_date(self._year)
        )

    def _add_bonalu(self, name) -> date | None:
        """
        Add Bonalu.

        Bonalu is a Hindu festival celebrated in Telangana during Ashada Masam
        (4th month of the Hindu lunar calendar).
        https://en.wikipedia.org/wiki/Bonalu
        """
        return self._add_hindu_calendar_holiday(name, self._hindu_calendar.bonalu_date(self._year))

    def _add_bhai_dooj(self, name) -> date | None:
        """
        Add Bhai Dooj.

        Bhai Dooj, also known as Bhai Tika or Bhaiya Dooj, is a Hindu festival celebrating the bond
        between brothers and sisters. It is observed two days after Diwali on the second lunar day
        of the Shukla Paksha in the Hindu month of Kartika.
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.govardhan_puja_date(self._year), days_delta=+1
        )

    def _add_buddha_purnima(self, name) -> date | None:
        """
        Add Buddha Purnima.

        Buddha Purnima, also known as Vesak, commemorates the birth, enlightenment,
        and passing of Gautama Buddha. It falls on the full moon day of the
        Hindu month of Vaisakha (April-May).
        https://en.wikipedia.org/wiki/Vesak
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.buddha_purnima_date(self._year)
        )

    def _add_chaitra_navratri(self, name) -> date | None:
        """
        Add Chaitra Navratri.

        Chaitra Navratri is a nine-night Hindu festival dedicated to
        Goddess Durga. It begins on the first day (Pratipada) of the
        bright fortnight of the Hindu month of Chaitra (March/April).

        https://en.wikipedia.org/wiki/Chaitra_Navratri
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.chaitra_navratri_date(self._year)
        )

    def _add_chhath_puja(self, name) -> date | None:
        """
        Add Chhath Puja.

        Chhath Puja is a Hindu festival dedicated to the Sun God (Surya).
        It is observed six days after Diwali in the month of Kartika (October-November).
        https://en.wikipedia.org/wiki/Chhath
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.chhath_puja_date(self._year)
        )

    def _add_chhath_puja_day_two(self, name) -> date | None:
        """
        Add Chhath Puja (Day 2).

        The day after Chhath Puja, when the morning offering (Usha Arghya)
        is made to the rising Sun.
        https://en.wikipedia.org/wiki/Chhath
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.chhath_puja_date(self._year), days_delta=+1
        )

    def _add_dattatreya_jayanti(self, name) -> date | None:
        """
        Add Dattatreya Jayanti.

        Dattatreya Jayanti commemorates the birth anniversary of Lord
        Dattatreya, regarded as a combined incarnation of Brahma,
        Vishnu, and Shiva. It is observed on the full moon day
        (Purnima) of the Hindu month of Margashirsha
        (November/December).

        https://en.wikipedia.org/wiki/Dattatreya
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.dattatreya_jayanti_date(self._year),
        )

    def _add_dev_diwali(self, name) -> date | None:
        """
        Add Dev Diwali.

        Dev Diwali, also known as Dev Deepawali, is a Hindu festival
        celebrated on the full moon day (Purnima) of the Hindu month
        of Kartika (October/November). It is believed that the gods
        descend to Earth to celebrate the victory of Lord Shiva over
        the demon Tripurasura.

        https://en.wikipedia.org/wiki/Dev_Deepavali
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.dev_diwali_date(self._year),
        )

    def _add_diwali(self, name) -> date | None:
        """
        Add Diwali Festival.

        Diwali (Deepavali, Festival of Lights) is one of the most important
        festivals in Indian religions. It is celebrated during the Hindu
        lunisolar months of Ashvin and Kartika (between mid-October and
        mid-November).
        https://en.wikipedia.org/wiki/Diwali
        """
        return self._add_hindu_calendar_holiday(name, self._hindu_calendar.diwali_date(self._year))

    def _add_diwali_india(self, name) -> date | None:
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.diwali_india_date(self._year)
        )

    def _add_diwali_south_india(self, name) -> date | None:
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.diwali_india_date(self._year), days_delta=-1
        )

    def _add_dussehra(self, name) -> date | None:
        """
        Add Dussehra Festival.

        Dussehra (Vijayadashami) is a major Hindu festival that marks the end
        of Navratri. It is celebrated on the 10th day of the Hindu lunisolar
        month of Ashvin (September-October).
        https://en.wikipedia.org/wiki/Vijayadashami
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.dussehra_date(self._year)
        )

    def _add_ganesh_chaturthi(self, name) -> date | None:
        """
        Add Ganesh Chaturthi.

        Ganesh Chaturthi is a Hindu festival celebrating the birth of Lord Ganesha.
        It falls on the fourth day of the Hindu month of Bhadrapada (August/September).
        https://en.wikipedia.org/wiki/Ganesh_Chaturthi
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.ganesh_chaturthi_date(self._year)
        )

    def _add_ganesh_chaturthi_day_two(self, name) -> date | None:
        """
        Add Ganesh Chaturthi.

        Ganesh Chaturthi is a Hindu festival celebrating the birth of Lord Ganesha.
        It falls on the fourth day of the Hindu month of Bhadrapada (August/September).
        https://en.wikipedia.org/wiki/Ganesh_Chaturthi
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.ganesh_chaturthi_date(self._year), days_delta=+1
        )

    def _add_garia_puja(self, name: str) -> None:
        """
        Add Garia Puja.

        Garia Puja falls on the 7th day of the Hindu solar month of Vaisakha
        (Boishakh 7). It is usually observed on April 21, but falls on
        April 20 in leap years.
        """
        self._add_holiday(name, date(self._year, APR, 20 if isleap(self._year) else 21))

    def _add_gau_krida(self, name) -> date | None:
        """
        Add Gau Krida.

        Gau Krida, is celebrated the day after Diwali to honor cows.
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.govardhan_puja_date(self._year), days_delta=-1
        )

    def _add_govardhan_puja(self, name) -> date | None:
        """
        Add Govardhan Puja.

        Govardhan Puja, also known as Annakut, is celebrated after Diwali
        to honor Lord Krishna. It falls on the first lunar day of the Hindu month of Kartika.
        https://en.wikipedia.org/wiki/Govardhan_Puja
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.govardhan_puja_date(self._year)
        )

    def _add_gudi_padwa(self, name) -> date | None:
        """
        Add Gudi Padwa / Ugadi.

        Gudi Padwa is the traditional New Year festival celebrated in
        Maharashtra. On the same day, the festival is also observed as
        Ugadi in Karnataka, Telangana, and Andhra Pradesh.

        It falls on the first day of Chaitra (March-April) according to
        the Hindu lunisolar calendar.

        References:
            * https://en.wikipedia.org/wiki/Gudi_Padwa
            * https://en.wikipedia.org/wiki/Ugadi
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.gudi_padwa_date(self._year)
        )

    def _add_guru_arjun_dev_martyrdom_day(self, name) -> date | None:
        """
        Add the Martyrdom of Guru Arjun Dev Ji.

        Guru Arjun Dev Ji, the fifth Sikh Guru, attained martyrdom in 1606.
        The day is observed according to the Bikrami calendar and is
        recognized as a gazetted holiday in Punjab.
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.guru_arjun_dev_martyrdom_date(self._year)
        )

    def _add_guru_gobind_singh_jayanti(self, name) -> set[date]:
        """
        Add Guru Gobind Singh Jayanti.

        Guru Gobind Singh Jayanti commemorates the birth anniversary of
        Guru Gobind Singh, the tenth Sikh Guru. It follows the Nanakshahi calendar.
        https://en.wikipedia.org/wiki/Guru_Gobind_Singh
        """
        return self._add_hindu_calendar_holiday_set(
            name, self._hindu_calendar.guru_gobind_singh_jayanti_date(self._year)
        )

    def _add_guru_nanak_jayanti(self, name) -> date | None:
        """
        Add Guru Nanak Jayanti.

        Guru Nanak Jayanti celebrates the birth anniversary of Guru Nanak,
        the founder of Sikhism. It is observed on the full moon day of
        Kartik (October-November).
        https://en.wikipedia.org/wiki/Guru_Nanak_Gurpurab
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.guru_nanak_jayanti_date(self._year)
        )

    def _add_guru_purnima(self, name) -> date | None:
        """
        Add Guru Purnima.

        Guru Purnima is a Hindu, Buddhist, and Jain festival dedicated
        to honoring spiritual and academic teachers (gurus). It is
        observed on the full moon day (Purnima) of the Hindu month of
        Ashadha (June/July).

        https://en.wikipedia.org/wiki/Guru_Purnima
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.guru_purnima_date(self._year),
        )

    def _add_guru_ravidas_jayanti(self, name) -> date | None:
        """
        Add Guru Ravidas Jayanti.

        Guru Ravidas Jayanti is a Sikh and Hindu festival celebrating
        the birth anniversary of Guru Ravidas. It is observed on the
        full moon day (Purnima) in the Hindu month of Magha
        (January/February).
        https://en.wikipedia.org/wiki/Ravidassia
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.guru_ravidas_jayanti_date(self._year)
        )

    def _add_gyalpo_losar(self, name) -> date | None:
        """
        Add Gyalpo Losar.

        Gyalpo Losar marks the Tibetan New Year and is widely celebrated by the
        Tibetan and Sherpa communities in Nepal. It falls on the first day of the
        Tibetan lunar calendar, typically in February or March.
        https://en.wikipedia.org/wiki/Gyalpo_Losar
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.gyalpo_losar_date(self._year)
        )

    def _add_hal_shashthi(self, name) -> date | None:
        """
        Add Hal Shashthi.

        Hal Shashthi, also known as Lalahi Chhath, is a Hindu festival
        observed primarily by mothers for the well-being and longevity
        of their children. It is celebrated on the sixth day (Shashthi)
        of the Krishna Paksha in the Hindu month of Bhadrapada
        (August/September).

        https://en.wikipedia.org/wiki/Lalahi_Chhath
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.hal_shashthi_date(self._year),
        )

    def _add_hanuman_jayanti(self, name) -> date | None:
        """
        Add Hanuman Jayanti.

        Hanuman Jayanti commemorates the birth anniversary of Lord
        Hanuman, a devoted follower of Lord Rama and a central figure
        in the Ramayana. It is observed on the full moon day (Purnima)
        of the Hindu month of Chaitra (March/April).

        https://en.wikipedia.org/wiki/Hanuman_Jayanti
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.hanuman_jayanti_date(self._year),
        )

    def _add_hariyali_amavasya(self, name) -> date | None:
        """
        Add Hariyali Amavasya.

        Hariyali Amavasya is a Hindu festival celebrated during the
        monsoon season to honor nature, greenery, and prosperity. It is
        observed on the new moon day (Amavasya) of the Hindu month of
        Shravana (July/August).

        https://en.wikipedia.org/wiki/Hariyali_Amavasya
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.hariyali_amavasya_date(self._year)
        )

    def _add_hartalika_teej(self, name) -> date | None:
        """
        Add Hartalika Teej.

        Hartalika Teej is a Hindu festival observed primarily by women
        in honor of Goddess Parvati and Lord Shiva. It is celebrated on
        the third day (Tritiya) of the bright fortnight of the Hindu
        month of Bhadrapada (August/September).

        https://en.wikipedia.org/wiki/Teej#Hartalika_Teej
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.hartalika_teej_date(self._year)
        )

    def _add_hatkeshwar_jayanti(self, name) -> date | None:
        """
        Add Hatkeshwar Jayanti.

        Hatkeshwar Jayanti commemorates the appearance of Lord
        Hatkeshwar, a form of Lord Shiva who is revered as the
        presiding deity of the Nagar Brahmin community. It is observed
        on the fourteenth day (Chaturdashi) of the bright fortnight of
        the Hindu month of Chaitra (March/April).

        https://en.wikipedia.org/wiki/Hatkeshwar_Temple
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.hanuman_jayanti_date(self._year), days_delta=-1
        )

    def _add_hola_mohalla(self, name) -> date | None:
        """
        Add Hola Mohalla.

        Hola Mohalla is a Sikh festival established by Guru Gobind Singh.
        It is celebrated around Holi and features martial
        arts demonstrations, processions, and community gatherings.
        It is observed during the Hindu month of Phalguna (March).

        https://en.wikipedia.org/wiki/Hola_Mohalla
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.hola_mohalla_date(self._year)
        )

    def _add_nepal_holi(self, name) -> date | None:
        """
        Add Holi Festival for Nepal (Mountain & Hilly).

        Holi, known as the Festival of Colors, is a Hindu festival that marks
        the arrival of spring. It is celebrated on the full moon day of the
        Hindu month of Phalguna (February/March).
        https://en.wikipedia.org/wiki/Holi
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.holi_date(self._year), days_delta=-1
        )

    def _add_nirjala_ekadashi(self, name) -> date | None:
        """
        Add Nirjala Ekadashi.

        Nirjala Ekadashi is a Hindu fasting day dedicated to Lord Vishnu.
        It falls on the 11th day (Ekadashi) of the bright fortnight of the
        Hindu month of Jyeshtha (May/June).
        https://en.wikipedia.org/wiki/Nirjala_Ekadashi
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.nirjala_ekadashi_date(self._year)
        )

    def _add_holi(self, name) -> date | None:
        """
        Add Holi Festival.

        Holi, known as the Festival of Colors, is a Hindu festival that marks
        the arrival of spring. It is celebrated on the full moon day of the
        Hindu month of Phalguna (February/March).
        https://en.wikipedia.org/wiki/Holi
        """
        return self._add_hindu_calendar_holiday(name, self._hindu_calendar.holi_date(self._year))

    def _add_holika_dahan(self, name) -> date | None:
        """
        Add Holika Dahan.

        Holika Dahan is a Hindu festival that symbolizes the victory
        of good over evil through the burning of Holika. It is observed
        on the full moon day (Purnima) of the Hindu month of Phalguna
        (February/March), on the eve of Holi.

        https://en.wikipedia.org/wiki/Holika_Dahan
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.holi_date(self._year), days_delta=-1
        )

    def _add_janmashtami(self, name) -> date | None:
        """
        Add Janmashtami.

        Janmashtami is a Hindu festival that celebrates the birth of Lord Krishna.
        It falls on the eighth day of the Hindu month of Bhadrapada (August/September).
        https://en.wikipedia.org/wiki/Krishna_Janmashtami
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.janmashtami_date(self._year)
        )

    def _add_kabir_jayanti(self, name) -> date | None:
        """
        Add Kabir Jayanti.

        Kabir Jayanti commemorates the birth anniversary of Saint Kabir,
        the 15th-century Indian mystic poet and saint. It is observed on
        the full moon day (Purnima) of the Hindu month of Jyeshtha
        (May/June).

        https://en.wikipedia.org/wiki/Kabir
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.kabir_jayanti_date(self._year)
        )

    def _add_kali_puja(self, name) -> date | None:
        """
        Add Kali Puja.

        Kali Puja is a Hindu festival dedicated to Goddess Kali.
        It is observed on the new moon day (Amavasya) of the Hindu
        month of Kartika (October/November).

        https://en.wikipedia.org/wiki/Kali_Puja
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.kali_puja_date(self._year),
        )

    def _add_karwa_chauth(self, name) -> date | None:
        """
        Add Karwa Chauth.

        Karwa Chauth, also known as Karaka Chaturthi, is a Hindu festival
        observed primarily by married women for the well-being and longevity
        of their husbands. It is observed on the fourth day (Chaturthi) of
        the कृष्ण पक्ष (waning phase) in the Hindu month of Kartika
        (October/November).

        https://en.wikipedia.org/wiki/Karva_Chauth
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.karwa_chauth_date(self._year)
        )

    def _add_ker_puja(self, name) -> date | None:
        """
        Add Ker Puja.

        Ker Puja is a traditional festival of Tripura associated with
        the worship of the deity Ker and is observed a few weeks after
        Kharchi Puja.

        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.ker_puja_date(self._year)
        )

    def _add_kharchi_puja(self, name) -> date | None:
        """
        Add Kharchi Puja.

        Kharchi Puja is a Hindu festival celebrated in Tripura in
        honor of the fourteen deities of the Tripuri tradition. It is
        observed on the eighth day (Ashtami) of the bright fortnight
        of the Hindu month of Ashadha (June/July).

        https://en.wikipedia.org/wiki/Kharchi_puja
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.kharchi_puja_date(self._year)
        )

    def _add_lohri(self, name) -> date | None:
        """
        Add Lohri.

        Lohri is a popular harvest festival celebrated primarily in
        northern India, especially Punjab. It is observed on the eve
        of Makar Sankranti, marking the end of the winter solstice period.

        https://en.wikipedia.org/wiki/Lohri
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.makar_sankranti_date(self._year), days_delta=-1
        )

    def _add_maha_saptami(self, name) -> date | None:
        """
        Add Maha Saptami.

        Maha Saptami is the seventh day of Navratri, dedicated to Goddess Durga.
        It is observed in Ashvin (September-October).
        https://en.wikipedia.org/wiki/Navaratri
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.maha_ashtami_date(self._year), days_delta=-1
        )

    def _add_maha_ashtami(self, name) -> date | None:
        """
        Add Maha Ashtami.

        Maha Ashtami is the eighth day of Navratri, dedicated to Goddess Durga.
        It is observed in Ashvin (September-October).
        https://en.wikipedia.org/wiki/Navaratri
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.maha_ashtami_date(self._year)
        )

    def _add_maha_navami(self, name) -> date | None:
        """
        Add Maha Navami.

        Maha Navami is the ninth day of Navratri, dedicated to Goddess Durga.
        It is observed in Ashvin (September-October).
        https://en.wikipedia.org/wiki/Navaratri
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.maha_navami_date(self._year)
        )

    def _add_maha_shivaratri(self, name) -> date | None:
        """
        Add Maha Shivaratri.

        Maha Shivaratri is a Hindu festival dedicated to Lord Shiva. It is celebrated
        on the 14th night of the Hindu month of Phalguna (February/March).
        https://en.wikipedia.org/wiki/Maha_Shivaratri
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.maha_shivaratri_date(self._year)
        )

    def _add_maha_visuva_sankranti(self, name) -> date | None:
        """
        Add Maha Visuva Sankranti.

        Maha Visuva Sankranti is the solar (Mesha) new year.
        https://en.wikipedia.org/wiki/Maha_Bishuba_Sankranti
        """
        return self._add_holiday(name, date(self._year, APR, 13 if isleap(self._year) else 14))

    def _add_maharana_pratap_jayanti(self, name) -> date | None:
        """
        Add Maharana Pratap Jayanti.

        Maharana Pratap Jayanti celebrates the birth of the Rajput king Maharana Pratap.
        It falls on the third day of the Shukla Paksha of the month of Jyeshtha.
        https://en.wikipedia.org/wiki/Maharana_Pratap
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.maharana_pratap_jayanti_date(self._year)
        )

    def _add_maharshi_valmiki_jayanti(self, name) -> date | None:
        """
        Add Maharshi Valmiki Jayanti.

        Maharshi Valmiki Jayanti (Pargat Diwas), celebrating the birth of the author
        of the Ramayana and the Adi Kavi (first poet) of Sanskrit,
        occurs on the full moon day (Purnima) in the Hindu month of Ashwin.
        https://en.wikipedia.org/wiki/Pargat_Diwas
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.maharshi_valmiki_jayanti_date(self._year)
        )

    def _add_mahavir_jayanti(self, name) -> date | None:
        """
        Add Mahavir Jayanti.

        Mahavir Jayanti celebrates the birth of Lord Mahavira, the 24th
        Tirthankara of Jainism. It falls on the 13th day of Chaitra (March-April).
        https://en.wikipedia.org/wiki/Mahavir_Jayanti
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.mahavir_jayanti_date(self._year)
        )

    def _add_mahesh_navami(self, name) -> date | None:
        """
        Add Mahesh Navami.

        Mahesh Navami is a Hindu festival celebrated by the Maheshwari
        community in honor of Lord Shiva. It is observed on the ninth
        day (Navami) of the bright fortnight of the Hindu month of
        Jyeshtha (May/June).

        https://en.wikipedia.org/wiki/Maheshwari
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.mahesh_navami_date(self._year),
        )

    def _add_makar_sankranti(self, name) -> date | None:
        """
        Add Makar Sankranti.

        Makar Sankranti is a Hindu festival that marks the transition of the Sun
        into Capricorn (Makar). It is celebrated on January 14th or 15th every year.
        https://en.wikipedia.org/wiki/Makar_Sankranti
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.makar_sankranti_date(self._year)
        )

    def _add_matsya_jayanti(self, name) -> date | None:
        """
        Add Matsya Jayanti.

        Matsya Jayanti commemorates the birth of Lord Matsya, the
        first avatar of Lord Vishnu, who is believed to have saved
        the Vedas and humanity from the great deluge. It is observed
        on the third day (Tritiya) of the bright fortnight of the
        Hindu month of Chaitra (March/April).

        https://en.wikipedia.org/wiki/Matsya
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.matsya_jayanti_date(self._year),
        )

    def _add_naag_panchami(self, name) -> date | None:
        """
        Add Naag Panchami.

        Naag Panchami is a Hindu festival dedicated to the worship of
        serpent deities (Nāgas). It is observed on the fifth day
        (Panchami) of the bright fortnight of the Hindu month of
        Shravana (July/August).

        https://en.wikipedia.org/wiki/Nag_Panchami
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.naag_panchami_date(self._year),
        )

    def _add_naraka_chaturdashi(self, name) -> date | None:
        """
        Add Naraka Chaturdashi.

        Naraka Chaturdashi, also known as Choti Diwali, commemorates the
        victory of Lord Krishna over the demon Narakasura. It is observed
        on the fourteenth day (Chaturdasi) of the dark fortnight of the
        Hindu month of Kartika (October/November).

        https://en.wikipedia.org/wiki/Naraka_Chaturdashi
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.naraka_chaturdashi_date(self._year)
        )

    def _add_onam(self, name) -> date | None:
        """
        Add Onam.

        Onam is a major festival in Kerala, celebrating the homecoming of
        King Mahabali. It falls in the month of Chingam (August-September).
        https://en.wikipedia.org/wiki/Onam
        """
        return self._add_hindu_calendar_holiday(name, self._hindu_calendar.onam_date(self._year))

    def _add_papankusha_ekadashi(self, name) -> date | None:
        """
        Add Papankusha Ekadashi.

        Papankusha Ekadashi is a Hindu festival which occurs on eleventh day on month of
        Ashwin (September-October).
        https://en.wikipedia.org/wiki/Ekadashi
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.dussehra_date(self._year), days_delta=+1
        )

    def _add_papankusha_duwadashi(self, name) -> date | None:
        """
        Add Papankusha Duwadashi.

        Papankusha Duwadashi is a Hindu festival which occurs next day of Papankusha Ekadashi.
        https://en.wikipedia.org/wiki/Ekadashi
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.dussehra_date(self._year), days_delta=+2
        )

    def _add_parshuram_jayanti(self, name) -> date | None:
        """
        Add Parshuram Jayanti.

        Parshuram Jayanti commemorates the birth of Lord Parashurama,
        the sixth avatar of Lord Vishnu. It is observed on the third
        day (Tritiya) of the bright fortnight of the Hindu month of
        Vaisakha (April/May).

        https://en.wikipedia.org/wiki/Parashurama
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.parshuram_jayanti_date(self._year)
        )

    def _add_parivartini_ekadashi(self, name) -> date | None:
        """
        Add Parivartini Ekadashi.

        Parivartini Ekadashi, also known as Parsva Ekadashi, is a Hindu
        observance dedicated to Lord Vishnu. It is observed on the
        eleventh day (Ekadashi) of the bright fortnight of the Hindu
        month of Bhadrapada (August/September).

        https://en.wikipedia.org/wiki/Parivartini_Ekadashi
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.parivartini_ekadashi_date(self._year),
        )

    def _add_parivartini_ekadashi_day_two(self, name) -> date | None:
        """
        Add the day after Parivartini Ekadashi.

        The twelfth day (Dwadashi) of the bright fortnight of the Hindu month
        of Bhadrapada (August/September). In Jharkhand, the Karma festival is
        celebrated on Parivartini Ekadashi and ends the next day with Phulkhonsi.

        https://en.wikipedia.org/wiki/Karam_festival
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.parivartini_ekadashi_date(self._year),
            days_delta=+1,
        )

    def _add_gaan_ngai(self, name) -> set[date]:
        """
        Add Gaan-Ngai.

        Gaan-Ngai is a festival of the Rongmei of Assam, Manipur and Nagaland
        states in North Eastern India. It is observed on the thirteenth tithi
        of the bright fortnight of Pausha.

        https://en.wikipedia.org/wiki/Gaan-Ngai
        """
        return self._add_hindu_calendar_holiday_set(
            name, self._hindu_calendar.gaan_ngai_date(self._year)
        )

    def _add_pitra_moksh_amavasya(self, name) -> date | None:
        """
        Add Pitra Moksh Amavasya.

        Pitra Moksh Amavasya, also known as Sarva Pitru Amavasya or
        Mahalaya Amavasya, marks the final day of Pitru Paksha. It is
        dedicated to honoring ancestors through the offering of
        Shraddha and Tarpana. It is observed on the new moon day
        (Amavasya) of the Hindu month of Ashvina
        (September/October).

        https://en.wikipedia.org/wiki/Mahalaya
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.pitra_moksh_amavasya_date(self._year),
        )

    def _add_pohela_boishakh(self, name) -> date | None:
        """
        Add Pohela Boishakh.

        Pohela Boishakh, also known as Bengali New Year, marks the
        beginning of the Bengali calendar and is celebrated with
        cultural events, processions, and traditional festivities.

        https://en.wikipedia.org/wiki/Pohela_Boishakh
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.pohela_boishakh_date(self._year)
        )

    def _add_pongal(self, name) -> date | None:
        """
        Add Pongal.

        Pongal is a major harvest festival celebrated in Tamil Nadu, India, marking the
        beginning of the sun's northward journey (Uttarayana). It is usually observed
        on January 14th or 15th every year, coinciding with the Tamil month of Thai.
        The festival is dedicated to the Sun God and marks a season of prosperity and abundance.
        https://en.wikipedia.org/wiki/Pongal_(festival)
        """
        return self._add_hindu_calendar_holiday(name, self._hindu_calendar.pongal_date(self._year))

    def _add_puthandu(self, name) -> date | None:
        """
        Add Puthandu.

        Puthandu is the Tamil New Year, celebrated in Tamil Nadu, India. It is usually observed
        on April 14th or 15th every year, coinciding with the Tamil month of Chithirai.
        The festival is dedicated to the Sun God and marks a season of prosperity and abundance.
        https://en.wikipedia.org/wiki/Puthandu
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.puthandu_date(self._year)
        )

    def _add_rabindranath_birthday(self, name: str) -> None:
        """
        Add Rabindranath Tagore's Birthday.

        Rabindranath Tagore's Birthday commemorates the birth anniversary
        of Rabindranath Tagore, the Bengali poet, philosopher, and Nobel
        laureate. It is usually observed on May 9, but falls on May 8
        in leap years.
        """
        self._add_holiday(name, date(self._year, MAY, 8 if isleap(self._year) else 9))

    def _add_raksha_bandhan(self, name) -> date | None:
        """
        Add Raksha Bandhan.

        Raksha Bandhan is a Hindu festival that celebrates the bond between
        brothers and sisters. It falls on the full moon day of the Hindu month
        of Shravana (July/August).
        https://en.wikipedia.org/wiki/Raksha_Bandhan
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.raksha_bandhan_date(self._year)
        )

    def _add_ram_navami(self, name) -> date | None:
        """
        Add Ram Navami.

        Ram Navami is a Hindu festival celebrating the birth of Lord Rama.
        It is observed on the ninth day of the Hindu month of Chaitra (March/April).
        https://en.wikipedia.org/wiki/Rama_Navami
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.ram_navami_date(self._year)
        )

    def _add_rath_yatra(self, name) -> date | None:
        """
        Add Rath Yatra.

        Rath Yatra is a Hindu festival associated with Lord Jagannath.
        It is observed on the second day (Dwitiya) of the bright half
        of the Hindu month of Ashadha (June/July).
        https://en.wikipedia.org/wiki/Ratha_Yatra_(Puri)
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.rath_yatra_date(self._year)
        )

    def _add_samvatsari_parva(self, name) -> date | None:
        """
        Add Samvatsari Parva.

        Samvatsari Parva is the most important annual festival of the
        Jain religion. It marks the last day of Paryushana and is
        dedicated to repentance, forgiveness, and spiritual reflection.
        Jains observe the ritual of Kshamavani (asking and granting
        forgiveness) on this day.

        https://en.wikipedia.org/wiki/Samvatsari
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.samvatsari_parva_date(self._year)
        )

    def _add_sarhul(self, name) -> date | None:
        """
        Add Sarhul.

        Sarhul is the spring festival of the Oraon, Munda and Ho peoples of
        Jharkhand, celebrating the flowering of the sal tree. It is observed
        on the third day (Tritiya) of the bright half of the Hindu month of
        Chaitra (March/April).
        https://en.wikipedia.org/wiki/Sarhul
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.gudi_padwa_date(self._year), days_delta=+2
        )

    def _add_sarhul_day_two(self, name) -> date | None:
        """
        Add the day after Sarhul.

        Sarhul ends the next day with Phulkhonsi, when sal flowers are
        placed in homes and fields.
        https://en.wikipedia.org/wiki/Sarhul
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.gudi_padwa_date(self._year), days_delta=+3
        )

    def _add_sati_sadhani_divas(self, name: str) -> None:
        """
        Add Sati Sadhani Divas.

        Sati Sadhani Divas falls on the 7th day of the Assamese solar month
        of Bohag (Bohag 7). It is usually observed on April 21, but falls on
        April 20 in leap years.
        """
        self._add_holiday(name, date(self._year, APR, 20 if isleap(self._year) else 21))

    def _add_shakambhari_purnima(self, name) -> set[date]:
        """
        Add Shakambhari Purnima.

        Shakambhari Purnima is a Hindu festival dedicated to Goddess
        Shakambhari, an incarnation of Goddess Durga associated with
        nourishment and vegetation. It is observed on the full moon day
        (Purnima) of the Hindu month of Pausha (January).

        https://en.wikipedia.org/wiki/Shakambhari
        """
        return self._add_hindu_calendar_holiday_set(
            name, self._hindu_calendar.shakambhari_purnima_date(self._year)
        )

    def _add_sharad_navratri(self, name) -> date | None:
        """
        Add Navratri / Sharad Navratri.

        Navratri is a Hindu festival dedicated to the worship of Goddess Durga.
        It is celebrated over nine nights and occurs in the lunar month of Ashvin
        (September/October).
        https://en.wikipedia.org/wiki/Navratri
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.sharad_navratri_date(self._year)
        )

    def _add_shri_vallabhacharya_jayanti(self, name) -> date | None:
        """
        Add Shri Vallabhacharya Jayanti.

        Shri Vallabhacharya Jayanti commemorates the birth anniversary
        of Shri Vallabhacharya, the founder of the Pushtimarg tradition
        of Vaishnavism. It is observed on the eleventh day (Ekadashi)
        of the bright fortnight of the Hindu month of Vaisakha
        (April/May).

        https://en.wikipedia.org/wiki/Vallabha
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.shri_vallabhacharya_jayanti_date(self._year),
        )

    def _add_sonam_losar(self, name) -> date | None:
        """
        Add Sonam Losar.

        Sonam Losar is the New Year festival celebrated by the Tamang community
        in Nepal. It follows the Tibetan lunar calendar and usually falls in
        January or February.
        https://en.wikipedia.org/wiki/Sonam_Lhosar
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.sonam_losar_date(self._year)
        )

    def _add_swami_dayanand_saraswati_jayanti(self, name) -> date | None:
        """
        Add Swami Dayanand Saraswati Jayanti.

        Swami Dayanand Saraswati Jayanti or Maharshi Dayanand Saraswati Jayanti
        commemorates the birth anniversary of Swami Dayanand Saraswati, the founder
        of the Arya Samaj movement. It is observed on the tenth day
        (Dashami) of the Krishna Paksha in the Hindu month of Phalguna
        (February/March).

        https://en.wikipedia.org/wiki/Dayananda_Saraswati
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.swami_dayanand_saraswati_jayanti_date(self._year),
        )

    def _add_tamu_losar(self, name) -> date | None:
        """
        Add Tamu Losar.

        Tamu Losar marks the New Year festival of the Gurung community in Nepal.
        It is traditionally celebrated on December 30th each year.
        https://en.wikipedia.org/wiki/Tamu_Lhosar
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.tamu_losar_date(self._year)
        )

    def _add_thaipusam(self, name) -> date | None:
        """
        Add Thaipusam.

        Thaipusam is a Tamil Hindu festival celebrated on the full moon
        of the Tamil month of Thai (January/February).
        https://en.wikipedia.org/wiki/Thaipusam
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.thaipusam_date(self._year)
        )

    def _add_tulsidas_jayanti(self, name) -> date | None:
        """
        Add Tulsidas Jayanti.

        Tulsidas Jayanti commemorates the birth anniversary of Goswami
        Tulsidas, the revered Hindu saint and poet best known for
        composing the Ramcharitmanas. It is observed on the seventh day
        (Saptami) of the bright fortnight of the Hindu month of
        Shravana (July/August).

        https://en.wikipedia.org/wiki/Tulsidas
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.tulsidas_jayanti_date(self._year),
        )

    def _add_vaisakhi(self, name) -> date | None:
        """
        Add Vaisakhi.

        Vaisakhi is a major Sikh festival marking the Sikh New Year and the
        founding of the Khalsa. It falls on April 13 or 14.
        https://en.wikipedia.org/wiki/Vaisakhi
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.vaisakhi_date(self._year)
        )

    def _add_vaisakhadi_eve(self, name: str) -> None:
        """
        Add the day before Vaisakhadi.

        The day before Vaisakhadi falls on April 13 in leap years
        and April 14 otherwise.
        """
        self._add_holiday(name, date(self._year, APR, 13 if isleap(self._year) else 14))

    def _add_vaisakhadi(self, name: str) -> None:
        """
        Add Vaisakhadi.

        Vaisakhadi marks the beginning of the solar month of Vaisakha
        in the Punjabi solar calendar. It is usually observed on
        April 15, but falls on April 14 in leap years.
        """
        self._add_holiday(name, date(self._year, APR, 14 if isleap(self._year) else 15))

    def _add_vaisakhadi_day_two(self, name: str) -> None:
        """
        Add the day after Vaisakhadi.

        The day after Vaisakhadi falls on April 15 in leap years
        and April 16 otherwise.
        """
        self._add_holiday(name, date(self._year, APR, 15 if isleap(self._year) else 16))

    def _add_varalakshmi_vratam(self, name) -> date | None:
        """
        Add Varalakshmi Vratam.

        Varalakshmi Vratam is a Hindu festival dedicated to Goddess
        Lakshmi. It is observed on the Friday preceding the full moon
        day (Purnima) of the Hindu month of Shravana (July/August).

        https://en.wikipedia.org/wiki/Varalakshmi_Vratam
        """
        return self._add_hindu_calendar_holiday(
            name,
            self._hindu_calendar.varalakshmi_vratam_date(self._year),
        )

    def _add_vassi_uttarayan(self, name) -> date | None:
        """
        Add Vassi Uttarayan.

        Vasi Uttarayan is second day of the International Kite Festival in Gujarat - Uttarayan.
        https://en.wikipedia.org/wiki/Uttarayana
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.makar_sankranti_date(self._year), days_delta=+1
        )

    def _add_vikram_samvat_new_year(self, name) -> date | None:
        """
        Add Vikram Samvat New Year (Gujarati New Year).

        Vikram Samvat New Year marks the first day of the Hindu month of Kartik and is
        celebrated as the Gujarati New Year.
        https://en.wikipedia.org/wiki/Vikram_Samvat
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.vikram_samvat_new_year_date(self._year)
        )

    def _add_vishu(self, name) -> date | None:
        """
        Add Vishu.

        Vishu is a Hindu festival celebrated in Kerala that marks the
        Malayalam New Year. It is observed on April 14 or 15 and is
        associated with the Sun's transition into Mesha (Aries).

        https://en.wikipedia.org/wiki/Vishu
        """
        return self._add_hindu_calendar_holiday(name, self._hindu_calendar.vishu_date(self._year))

    def _add_vishwakarma_puja(self, name) -> date | None:
        """
        Add Vishwakarma Puja.

        Vishwakarma Puja is a Hindu festival dedicated to Lord
        Vishwakarma, the divine architect and craftsman. It is
        traditionally observed on Kanya Sankranti, marking the Sun's
        transition into the zodiac sign of Virgo (Kanya), usually in
        September.

        https://en.wikipedia.org/wiki/Vishwakarma_Puja
        """
        return self._add_hindu_calendar_holiday(
            name, self._hindu_calendar.vishwakarma_puja_date(self._year)
        )

    def _add_parsi_new_year(self, name: str) -> None:
        """
        Add Parsi New Year (Shahenshahi).

        The Parsi New Year (Shahenshahi) follows a fixed 365-day cycle and does not
        observe leap years, causing a 1-day backward drift every 4 years relative
        to the Gregorian calendar.
        In 1972 (Y.Z. 1341), the holiday fell on August 28.
        https://web.archive.org/web/20260109060525/https://www.zanc.org/zcal/zcal.html
        https://web.archive.org/web/20260416112034/https://www.calendarr.com/india/parsi-new-year-history-and-celebration/
        """
        leaps = (self._year - 1972) // 4
        dt = _timedelta(date(self._year, AUG, 28), -leaps)
        self._add_holiday(name, dt)
