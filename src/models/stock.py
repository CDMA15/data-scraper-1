from dataclasses import dataclass, asdict
from typing import Optional

@dataclass
class StockTrending:
    """Model for the top trending stocks table."""
    symbol: str = ""
    name: str = ""
    price: str = ""
    change: str = ""
    change_percent: str = ""
    volume: str = ""
    avg_vol_3m: str = ""
    market_cap: str = ""
    pe_ratio_ttm: str = ""
    fifty_two_wk_change_percent: str = ""

    def to_dict(self):
        return asdict(self)

@dataclass
class StockDetail:
    """Model for the stock detail page."""
    symbol: str = ""
    previous_close: str = ""
    open_price: str = ""
    bid: str = ""
    ask: str = ""
    days_range: str = ""
    fifty_two_week_range: str = ""
    volume: str = ""
    avg_volume: str = ""
    market_cap: str = ""
    beta_5y: str = ""
    pe_ratio_ttm: str = ""
    eps_ttm: str = ""
    earnings_date: str = ""
    forward_dividend_yield: str = ""
    ex_dividend_date: str = ""
    one_year_target_est: str = ""

    def to_dict(self):
        return asdict(self)
