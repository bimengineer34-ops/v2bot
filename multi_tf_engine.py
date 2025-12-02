from .binance_client import get_klines
from .signal_engine import add_indicators
from binance.client import Client

def get_multi_tf(symbol):
    tfs = [Client.KLINE_INTERVAL_15MINUTE,
           Client.KLINE_INTERVAL_1HOUR,
           Client.KLINE_INTERVAL_4HOUR]

    results = {}
    for tf in tfs:
        df = get_klines(symbol, interval=tf, limit=80)
        df = add_indicators(df)
        results[tf] = {
            "rsi": float(df["rsi"].iloc[-1]),
            "macd": float(df["macd"].iloc[-1]),
            "signal": float(df["macd_signal"].iloc[-1]),
        }

    return results
