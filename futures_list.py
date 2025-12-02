import requests


def get_futures_symbols():
    """
    Binance Futures USDT-M perpetual markette işlem gören coin listesini döner.
    API anahtarı gerekmez.
    """
    try:
        url = "https://fapi.binance.com/fapi/v1/exchangeInfo"
        data = requests.get(url, timeout=5).json()

        symbols = []
        for s in data.get("symbols", []):
            if s.get("contractType") == "PERPETUAL" and s.get("quoteAsset") == "USDT":
                symbols.append(s["symbol"])

        return symbols

    except Exception:
        # İnternet yokken fallback kısa liste
        return ["BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT", "BNBUSDT"]
