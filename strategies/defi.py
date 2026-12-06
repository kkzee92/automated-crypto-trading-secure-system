"""
DeFi / On-chain Asset Class Strategies (Enhanced)
Yield farming with IL and APY filters; arbitrage with spread and gas considerations.
"""
from src.base_strategy import BaseStrategy
from typing import Dict, Optional

class DeFiYieldFarming(BaseStrategy):
    def generate_signal(self, market_data: Dict) -> Optional[Dict]:
        apy = market_data.get('apy', 0)
        il_risk = market_data.get('impermanent_loss_estimate', 0)
        if apy > 0.15 and il_risk < 0.05:
            return {"side": "provide_liquidity", "pool": market_data.get('pool', 'unknown'), "type": "defi", "reason": "yield_opportunity_low_il", "apy": apy}
        return None

class DeFiArbitrage(BaseStrategy):
    def generate_signal(self, market_data: Dict) -> Optional[Dict]:
        price_diff = market_data.get('cross_dex_price_diff_pct', 0)
        gas_est = market_data.get('gas_cost_pct', 0)
        if abs(price_diff) > 0.5 and abs(price_diff) > gas_est * 2:
            return {"side": "arbitrage", "type": "defi", "reason": "dex_arbitrage_net_positive", "spread": price_diff}
        return None
