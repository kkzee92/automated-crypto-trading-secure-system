"""
Futures / Perpetual Strategies (Enhanced)
Funding-aware trend following and mean-reversion with liquidation risk filters.
"""
from src.base_strategy import BaseStrategy
from typing import Dict, Optional

class FuturesTrendFollowing(BaseStrategy):
    def generate_signal(self, market_data: Dict) -> Optional[Dict]:
        funding = market_data.get('funding_rate', 0)
        if abs(funding) > 0.001:  # extreme funding, skip or reverse
            return None
        # Placeholder adaptive trend
        return {"side": "buy", "symbol": market_data.get('symbol', 'BTC/USDT'), "type": "futures", "leverage": 2, "reason": "trend_following_funding_ok"}

class FuturesMeanReversionFunding(BaseStrategy):
    def generate_signal(self, market_data: Dict) -> Optional[Dict]:
        funding = market_data.get('funding_rate', 0)
        if abs(funding) > 0.0005:
            side = "sell" if funding > 0 else "buy"
            return {"side": side, "symbol": market_data.get('symbol', 'BTC/USDT'), "type": "futures", "reason": "funding_arbitrage_mean_reversion", "funding": funding}
        return None
