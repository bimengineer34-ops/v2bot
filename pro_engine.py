import numpy as np
from typing import List, Dict
from .binance_client import get_klines
from .signal_engine import add_indicators


def analyze_symbol(symbol: str) -> Dict:
    """
    Her coin için:
    - RSI
    - MACD
    - ADX
    - Trend yönü
    - Pump tespiti
    hesaplar.
    """

    df = get_klines(symbol, limit=120)
    df = add_indicators(df)

    last = df.iloc[-1]

    rsi = last["rsi"]
    macd = last["macd"]
    macd_signal = last["macd_signal"]
    adx = last["adx"]

    # Trend belirleme
    trend = "bull" if macd > macd_signal else "bear"

    # Pump kontrol (son 5 mumda %6 üzeri yükseliş)
    recent = df.tail(5)
    p_start = recent["close"].iloc[0]
    p_end = recent["close"].iloc[-1]
    pump_pct = (p_end - p_start) / p_start * 100
    is_pump = pump_pct > 6

    return {
        "symbol": symbol,
        "rsi": float(rsi),
        "macd": float(macd),
        "macd_signal": float(macd_signal),
        "adx": float(adx),
        "trend": trend,
        "is_pump": is_pump,
        "pump_pct": float(pump_pct),
        "last_price": float(last["close"]),
    }


def scan_market(symbols: List[str]) -> Dict:
    """
    PRO tablo + Pump Radar + En güçlü sinyaller
    """

    results = [analyze_symbol(sym) for sym in symbols]

    strong_buys = [
        r for r in results
        if r["rsi"] < 30 and r["trend"] == "bull"
    ]

    pump_alerts = [
        r for r in results
        if r["is_pump"]
    ]

    return {
        "results": results,
        "strong_buys": strong_buys,
        "pump_alerts": pump_alerts,
    }
