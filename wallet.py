def get_demo_wallet():
    return {
        "equity": 12540,
        "equity_change_pct": 2.45,
        "positions": [
            {
                "symbol": "BTCUSDT",
                "side": "LONG",
                "size": 0.015,
                "pnl": 42
            },
            {
                "symbol": "ETHUSDT",
                "side": "SHORT",
                "size": 0.40,
                "pnl": -15
            }
        ]
    }
