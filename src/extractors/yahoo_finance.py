import requests
from bs4 import BeautifulSoup
from typing import List
from src.extractors.base import BaseExtractor
from src.models.stock import StockTrending, StockDetail
from src.core.config import setup_logger

logger = setup_logger(__name__)

class YahooFinanceExtractor(BaseExtractor):
    """Extractor for Yahoo Finance stocks data."""
    
    BASE_URL = "https://finance.yahoo.com"
    TRENDING_URL = f"{BASE_URL}/markets/stocks/trending/"
    
    HEADERS = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36'
    }

    def __init__(self):
        super().__init__("top-empresas")
        self.session = requests.Session()
        self.session.headers.update(self.HEADERS)

    def extract_trending(self) -> List[StockTrending]:
        """Extracts the top trending stocks from the trending page."""
        logger.info(f"Fetching trending stocks from {self.TRENDING_URL}")
        response = self.session.get(self.TRENDING_URL)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        return self.parse_trending_html(soup)

    def parse_trending_html(self, soup: BeautifulSoup) -> List[StockTrending]:
        """Parses the HTML of the trending page."""
        data = []
        rows = soup.select('table tbody tr')
        for row in rows:
            try:
                symbol = row.select_one('td[data-testid-cell="ticker"] .symbol').text.strip()
                name = row.select_one('td[data-testid-cell="companyshortname.raw"]').text.strip()
                price = row.select_one('td[data-testid-cell="intradayprice"] span[data-testid="change"]').text.strip()
                change = row.select_one('td[data-testid-cell="intradaypricechange"] span[data-testid="colorChange"]').text.strip()
                change_percent = row.select_one('td[data-testid-cell="percentchange"] span[data-testid="colorChange"]').text.strip()
                volume = row.select_one('td[data-testid-cell="dayvolume"] span[data-testid="change"]').text.strip()
                
                avg_vol_3m_td = row.select_one('td[data-testid-cell="avgdailyvol3m"]')
                avg_vol_3m = avg_vol_3m_td.text.strip() if avg_vol_3m_td else ""
                
                market_cap = row.select_one('td[data-testid-cell="intradaymarketcap"] span[data-testid="change"]').text.strip()
                
                pe_ratio_td = row.select_one('td[data-testid-cell="peratio.lasttwelvemonths"]')
                pe_ratio_ttm = pe_ratio_td.text.strip() if pe_ratio_td else ""
                
                fifty_two_wk_change_percent = row.select_one('td[data-testid-cell="fiftytwowkpercentchange"] span[data-testid="colorChange"]').text.strip()

                stock = StockTrending(
                    symbol=symbol,
                    name=name,
                    price=price,
                    change=change,
                    change_percent=change_percent,
                    volume=volume,
                    avg_vol_3m=avg_vol_3m,
                    market_cap=market_cap,
                    pe_ratio_ttm=pe_ratio_ttm,
                    fifty_two_wk_change_percent=fifty_two_wk_change_percent
                )
                data.append(stock)
            except AttributeError as e:
                logger.debug(f"Row parsing error, possibly missing fields: {e}")
                continue
                
        logger.info(f"Extracted {len(data)} trending stocks.")
        return data

    def extract_details(self, symbol: str) -> StockDetail:
        """Extracts detailed information for a specific stock symbol."""
        url = f"{self.BASE_URL}/quote/{symbol}/"
        logger.info(f"Fetching details for {symbol} from {url}")
        
        response = self.session.get(url)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        return self.parse_details_html(soup, symbol)

    def parse_details_html(self, soup: BeautifulSoup, symbol: str) -> StockDetail:
        """Parses the detail page HTML for a specific stock."""
        detail = StockDetail(symbol=symbol)
        
        list_items = soup.select('ul.yf-6myrf1 li')
        for li in list_items:
            label_element = li.select_one('span.label')
            value_element = li.select_one('span.value')
            
            if not label_element or not value_element:
                continue
                
            label = label_element.get('title', '').strip() or label_element.text.strip()
            val = value_element.text.strip()

            if "Previous Close" in label:
                detail.previous_close = val
            elif "Open" in label:
                detail.open_price = val
            elif "Bid" in label:
                detail.bid = val
            elif "Ask" in label:
                detail.ask = val
            elif "Day's Range" in label:
                detail.days_range = val
            elif "52 Week Range" in label:
                detail.fifty_two_week_range = val
            elif "Volume" in label and not "Avg" in label:
                detail.volume = val
            elif "Avg. Volume" in label:
                detail.avg_volume = val
            elif "Market Cap" in label:
                detail.market_cap = val
            elif "Beta" in label:
                detail.beta_5y = val
            elif "PE Ratio" in label:
                detail.pe_ratio_ttm = val
            elif "EPS" in label:
                detail.eps_ttm = val
            elif "Earnings Date" in label:
                detail.earnings_date = val
            elif "Forward Dividend" in label:
                detail.forward_dividend_yield = val
            elif "Ex-Dividend Date" in label:
                detail.ex_dividend_date = val
            elif "1y Target Est" in label:
                detail.one_year_target_est = val
                
        return detail

    def extract(self, *args, **kwargs) -> List[any]:
        """Implement base extract method."""
        return self.extract_trending()
