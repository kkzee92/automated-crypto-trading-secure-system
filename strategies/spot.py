"""
Spot Asset Class Strategies (Enhanced)
Multi-factor adaptive: mean reversion (z-score + RSI), momentum with volatility filter.
"""
from src.base_strategy import BaseStrategy
from typing import Dict, Optional
import pandas as pd
import numpy as np

class SpotMeanReversion(BaseStrategy):
    def generate_signal(self, market_data: Dict) -> Optional[Dict]:
        df = pd.DataFrame(market_data.get('ohlcv', []))
        if len(df) < 20:
            return None
        close = df['close']
        ma = close.rolling(20).mean()
        std = close.rolling(20).std()
        zscore = (close.iloc[-1] - ma.iloc[-1]) / (std.iloc[-1] + 1e-8)
        # Simple RSI proxy
        delta = close.diff()
        gain = delta.where(delta > 0, 0).rolling(14).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(14).mean()
        rs = gain.iloc[-1] / (loss.iloc[-1] + 1e-8)
        rsi = 100 - (100 / (1 + rs))
        if zscore < -2.0 and rsi < 30:
            return {"side": "buy", "symbol": market_data.get('symbol', 'BTC/USDT'), "type": "spot", "reason": "mean_reversion_oversold_rsi", "zscore": float(zscore), "rsi": float(rsi)}
        elif zscore > 2.0 and rsi > 70:
            return {"side": "sell", "symbol": market_data.get('symbol', 'BTC/USDT'), "type": "spot", "reason": "mean_reversion_overbought_rsi", "zscore": float(zscore), "rsi": float(rsi)}
        return None

class SpotMomentum(BaseStrategy):
    def generate_signal(self, market_data: Dict) -> Optional[Dict]:
        df = pd.DataFrame(market_data.get('ohlcv', []))
        if len(df) < 50:
            return None
        returns = df['close'].pct_change().iloc[-10:].mean()
        vol = df['close'].pct_change().iloc[-20:].std()
        if returns > 0.01 and vol < 0.05:  # momentum with vol filter
            return {"side": "buy", "symbol": market_data.get('symbol', 'BTC/USDT'), "type": "spot", "reason": "momentum_breakout_lowvol", "returns": float(returns)}
        return None
