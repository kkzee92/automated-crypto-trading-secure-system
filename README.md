# Automated Cryptocurrency Trading Information System (Enhanced)

Secure, modular, paper-only automated crypto trading information and strategy system with emphasis on cyber and data security architecture and adaptive strategies per asset class.

**Version**: Enhanced (multi-strategy CLI, anomaly integration, asset-class specific demos). Research and educational use only. No live order execution by default.

## Features

- Multi-asset class trading strategies (Spot, Futures/Perpetuals, DeFi/Yield) with multi-factor adaptive signals
- Refined indicators: Z-score mean reversion, momentum, RSI, Bollinger proxies, funding-aware, yield/IL filters
- Advanced risk management, position sizing, volatility targeting, regime awareness
- Strengthened zero-trust cyber/data security: encrypted vault, immutable audit logs, anomaly detection, least privilege, circuit breakers
- Data security: AES-256-GCM at rest, TLS in transit, input validation, rate limiting stubs
- Extensible strategy framework with mandatory pre-trade risk/security gates
- Paper trading / simulation mode by default; live mode requires explicit security review
- CLI support for multiple strategies with tailored demo market data
- Integrated anomaly detection on price series before signal generation

## Architecture Overview

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for full cyber and data security design, threat model, and asset-class considerations.

## Quick Start

```bash
pip install -r requirements.txt
python src/main.py --mode paper --strategy spot_mean_reversion
python src/main.py --mode paper --strategy futures_trend
python src/main.py --mode paper --strategy defi_yield
```

Available strategies: `spot_mean_reversion`, `spot_momentum`, `futures_trend`, `futures_funding`, `defi_yield`, `defi_arb`

**Warning**: Educational and research purposes only. Never use real API keys without proper security review and vault setup. Trading involves substantial risk of loss. This system does not place real orders.

## Security Principles

- Zero hard-coded secrets; environment + vault
- All sensitive data encrypted at rest and in transit
- Immutable signed audit logs
- Rate limiting, anomaly detection, circuit breakers
- Sandboxed strategy execution
- Principle of least privilege

## Contributing

PRs welcome for security hardening and additional adaptive strategies.

## License

MIT
