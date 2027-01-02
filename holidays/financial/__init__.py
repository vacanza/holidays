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

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # Static analysis only. Runtime names are loaded lazily below.
    from holidays.financial.abu_dhabi_securities_exchange import (
        AbuDhabiSecuritiesExchange,
        XADS,
        ADX,
    )
    from holidays.financial.australian_securities_exchange import (
        AustralianSecuritiesExchange,
        XASX,
        ASX,
    )
    from holidays.financial.bahrain_bourse import BahrainBourse, XBAH, BHB
    from holidays.financial.bolsa_de_valores_de_colombia import (
        BolsaDeValoresDeColombia,
        XBOG,
        BVC,
    )
    from holidays.financial.bolsa_mexicana_de_valores import BolsaMexicanaDeValores, XMEX, BMV
    from holidays.financial.bolsas_y_mercados_argentinos import (
        BolsasYMercadosArgentinos,
        XBUE,
        BYMA,
    )
    from holidays.financial.bolsas_y_mercados_espanoles import BolsasYMercadosEspanoles, XMAD, BME
    from holidays.financial.bombay_stock_exchange import BombayStockExchange, XBOM, BSE
    from holidays.financial.borsa_istanbul import BorsaIstanbul, XIST, BIST
    from holidays.financial.brasil_bolsa_balcao import BrasilBolsaBalcao, BVMF, B3
    from holidays.financial.bratislava_stock_exchange import BratislavaStockExchange, XBRA, BSSE
    from holidays.financial.budapest_stock_exchange import BudapestStockExchange, XBUD, BET
    from holidays.financial.bursa_malaysia import BursaMalaysia, XKLS, MYX
    from holidays.financial.chicago_mercantile_exchange import ChicagoMercantileExchange, XCME, CME
    from holidays.financial.dubai_financial_market import DubaiFinancialMarket, XDFM, DFM
    from holidays.financial.euronext import (
        Euronext,
        ENX,
        XAMS,
        XATH,
        XBRU,
        XDUB,
        XLIS,
        XMIL,
        XOSL,
        XPAR,
    )
    from holidays.financial.european_central_bank import EuropeanCentralBank, XECB, ECB, TAR
    from holidays.financial.federal_reserve import FederalReserve, XFED, FED, USNY
    from holidays.financial.germany_exchange import GermanyStockExchange, XETR, XFRA
    from holidays.financial.ho_chi_minh_city_stock_exchange import (
        HoChiMinhCityStockExchange,
        XSTC,
        HOSE,
    )
    from holidays.financial.hong_kong_stock_exchange import HongKongStockExchange, XHKG, HKEX, SEHK
    from holidays.financial.ice_futures_europe import IceFuturesEurope, ICEFuturesEurope, IFEU
    from holidays.financial.indonesia_stock_exchange import IndonesiaStockExchange, XIDX, IDX
    from holidays.financial.japan_exchange import JapanExchange, XJPX, JPX, TSE, OSE
    from holidays.financial.johannesburg_stock_exchange import JohannesburgStockExchange, JSE, XJSE
    from holidays.financial.korea_exchange import KoreaExchange, KRX, XKRX
    from holidays.financial.ljubljana_stock_exchange import LjubljanaStockExchange, XLJU, LJSE
    from holidays.financial.london_stock_exchange import LondonStockExchange, XLON, LSE
    from holidays.financial.luxembourg_stock_exchange import LuxembourgStockExchange, XLUX, LuxSE
    from holidays.financial.multi_commodity_exchange_of_india import (
        MultiCommodityExchangeOfIndia,
        XIMC,
        MCX,
    )
    from holidays.financial.muscat_stock_exchange import MuscatStockExchange, XMUS, MSX
    from holidays.financial.nasdaq import NASDAQ, XNAS
    from holidays.financial.nasdaq_copenhagen import NasdaqCopenhagen, XCSE
    from holidays.financial.nasdaq_helsinki import NasdaqHelsinki, XHEL
    from holidays.financial.nasdaq_iceland import NasdaqIceland, XICE
    from holidays.financial.nasdaq_stockholm import NasdaqStockholm, XSTO
    from holidays.financial.nasdaq_tallinn import NasdaqTallinn, XTAL
    from holidays.financial.nasdaq_vilnius import NasdaqVilnius, XLIT
    from holidays.financial.national_stock_exchange_of_india import (
        NationalStockExchangeOfIndia,
        XNSE,
        NSE,
    )
    from holidays.financial.new_zealand_exchange import NewZealandExchange, XNZE, NZX
    from holidays.financial.ny_stock_exchange import NewYorkStockExchange, XNYS, NYSE
    from holidays.financial.pakistan_stock_exchange import PakistanStockExchange, XKAR, PSX
    from holidays.financial.philippine_stock_exchange import PhilippineStockExchange, XPHS
    from holidays.financial.prague_stock_exchange import PragueStockExchange, XPRA, BCPP
    from holidays.financial.qatar_stock_exchange import QatarStockExchange, DSMD, QSE
    from holidays.financial.saudi_exchange import SaudiExchange, XSAU
    from holidays.financial.shanghai_futures_exchange import (
        ShanghaiFuturesExchange,
        XSGE,
        SHFE,
    )
    from holidays.financial.shanghai_stock_exchange import ShanghaiStockExchange, XSHG, SSE
    from holidays.financial.shenzhen_stock_exchange import ShenzhenStockExchange, XSHE, SZSE
    from holidays.financial.sifma import SIFMA, XSIF, USGS
    from holidays.financial.singapore_exchange import SingaporeExchange, XSES, SGX
    from holidays.financial.six_swiss_exchange import SIXSwissExchange, XSWX, SIX
    from holidays.financial.stock_exchange_of_mauritius import StockExchangeOfMauritius, XMAU, SEM
    from holidays.financial.stock_exchange_of_thailand import StockExchangeOfThailand, XBKK, SET
    from holidays.financial.taiwan_stock_exchange import TaiwanStockExchange, TWSE, XTAI
    from holidays.financial.toronto_stock_exchange import TorontoStockExchange, XTSE, TSX
    from holidays.financial.vienna_stock_exchange import ViennaStockExchange, XWBO, WBAG
    from holidays.financial.warsaw_stock_exchange import WarsawStockExchange, XWAR, GPW
    from holidays.financial.zagreb_stock_exchange import ZagrebStockExchange, XZAG, ZSE
else:
    from holidays.registry import EntityLoader

    EntityLoader.load_package("financial", globals())
    del EntityLoader, TYPE_CHECKING
