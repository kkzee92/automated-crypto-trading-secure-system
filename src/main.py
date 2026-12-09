"""
Main entrypoint for the automated crypto trading information system.
Supports paper mode by default. Enhanced with multi-strategy support, asset-class specific demo data, and anomaly integration.
"""
import argparse
import logging
from strategies.spot import SpotMeanReversion, SpotMomentum
from strategies.futures import FuturesTrendFollowing, FuturesMeanReversionFunding
from strategies.defi import DeFiYieldFarming, DeFiArbitrage
from security.vault import AuditLogger, SecureVault
from security.anomaly import AnomalyDetector

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_demo_data(strategy_type: str):
    base = {
        "symbol": "BTC/USDT",
        "ohlcv": [{"close": 60000 + i * 10, "volume": 100 + i} for i in range(50)]
    }
    if strategy_type == "futures":
        base["funding_rate"] = 0.0003
    elif strategy_type == "defi":
        base["apy"] = 0.18
        base["impermanent_loss_estimate"] = 0.03
        base["cross_dex_price_diff_pct"] = 0.7
        base["gas_cost_pct"] = 0.2
        base["pool"] = "ETH-USDC"
    return base

def main():
    parser = argparse.ArgumentParser(description="Automated crypto trading info system (paper mode)")
    parser.add_argument("--mode", default="paper", choices=["paper", "live"])
    parser.add_argument("--strategy", default="spot_mean_reversion",
                        choices=["spot_mean_reversion", "spot_momentum", "futures_trend", "futures_funding", "defi_yield", "defi_arb"])
    args = parser.parse_args()

    if args.mode == "live":
        logger.warning("Live mode requires full security review and real keys via vault. Aborting for safety.")
        return

    audit = AuditLogger()
    vault = SecureVault()
    anomaly = AnomalyDetector()
    audit.log_event("system_start", {"mode": args.mode, "strategy": args.strategy})

    strategy_map = {
        "spot_mean_reversion": (SpotMeanReversion, "spot"),
        "spot_momentum": (SpotMomentum, "spot"),
        "futures_trend": (FuturesTrendFollowing, "futures"),
        "futures_funding": (FuturesMeanReversionFunding, "futures"),
        "defi_yield": (DeFiYieldFarming, "defi"),
        "defi_arb": (DeFiArbitrage, "defi"),
    }

    StratClass, stype = strategy_map[args.strategy]
    demo_data = get_demo_data(stype)

    # Anomaly check on prices
    prices = [c["close"] for c in demo_data["ohlcv"]]
    anomaly_result = anomaly.detect_price_anomaly(prices)
    if anomaly_result.get("anomaly"):
        logger.warning(f"Anomaly detected: {anomaly_result}")
        audit.log_event("anomaly_detected", anomaly_result)

    dummy_rm = type("RM", (), {"check_position_size": lambda s: True, "check_drawdown": lambda: True})()
    strat = StratClass({}, risk_manager=dummy_rm)
    signal = strat.execute(demo_data)
    if signal:
        logger.info(f"Paper signal: {signal}")
        audit.log_event("paper_signal", signal)
    else:
        logger.info("No signal generated")

    logger.info("System cycle complete (paper mode)")

if __name__ == "__main__":
    main()
