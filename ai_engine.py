from typing import Dict


# ============================================================
# AI ANALYSIS – Ana analiz motoru (Dashboard detay ekranı için)
# ============================================================
def ai_analysis(symbol: str, indicators: Dict) -> str:
    """
    Ana AI analiz motoru.
    RSI, MACD, ADX'e göre akıllı yorum üretir.
    """

    rsi = indicators.get("rsi", 50)
    macd = indicators.get("macd", 0)
    macd_signal = indicators.get("macd_signal", 0)
    adx = indicators.get("adx", 20)

    trend = "boğa" if macd > macd_signal else "ayı"

    text = f"{symbol} analizi:\n\n"

    # ---------------------------
    # RSI
    # ---------------------------
    if rsi < 30:
        text += f"• RSI {rsi:.1f}: Aşırı satım → Yukarı tepki beklenebilir.\n"
    elif rsi > 70:
        text += f"• RSI {rsi:.1f}: Aşırı alım → Düşüş riski yüksek.\n"
    else:
        text += f"• RSI {rsi:.1f}: Dengeli.\n"

    # ---------------------------
    # MACD
    # ---------------------------
    if macd > macd_signal:
        text += f"• MACD pozitif → Alıcı baskısı var.\n"
    else:
        text += f"• MACD negatif → Satıcı baskısı.\n"

    # ---------------------------
    # ADX
    # ---------------------------
    if adx < 20:
        text += f"• ADX {adx:.1f}: Trend zayıf.\n"
    elif adx < 30:
        text += f"• ADX {adx:.1f}: Orta güçte trend.\n"
    else:
        text += f"• ADX {adx:.1f}: Güçlü trend.\n"

    text += f"\nGenel trend → {trend.upper()} yönlü."

    return text


# ============================================================
# AI COMMENT – Basit yorum motoru (Dashboard için)
# ============================================================
def ai_comment(symbol: str) -> Dict:
    """
    Kullanıcıya kısa ve sade AI yorumu döner.
    """
    return {
        "symbol": symbol,
        "comment": f"{symbol} için teknik göstergeler inceleniyor. "
                   f"Yakında daha detaylı bir AI yorum paneli aktif edilecek."
    }


# ============================================================
# AI SIGNAL – SinyaI motoru (buy/sell/strong buy/strong sell)
# ============================================================
def ai_signal(symbol: str) -> Dict:
    """
    RSI, MACD, ADX'e göre otomatik sinyal üretir.
    """

    from .signal_engine import add_indicators
    from .binance_client import get_klines
    from binance.client import Client

    # En güncel 120 mum alınır
    df = get_klines(symbol, interval=Client.KLINE_INTERVAL_1HOUR, limit=120)
    df = add_indicators(df)

    last = df.iloc[-1]

    rsi = float(last["rsi"])
    macd = float(last["macd"])
    macd_signal = float(last["macd_signal"])
    adx = float(last["adx"])

    # -----------------------------
    # KARAR ALGORİTMASI
    # -----------------------------
    signal = "NEUTRAL"
    reason = ""

    # STRONG BUY
    if rsi < 30 and macd > macd_signal and adx > 20:
        signal = "STRONG BUY"
        reason = "Aşırı satım + MACD pozitif kesişim + güçlü trend."

    # STRONG SELL
    elif rsi > 70 and macd < macd_signal and adx > 20:
        signal = "STRONG SELL"
        reason = "Aşırı alım + MACD negatif kesişim + güçlü trend."

    # BUY
    elif rsi < 45 and macd > macd_signal:
        signal = "BUY"
        reason = "RSI düşük bölgede ve MACD pozitif sinyal veriyor."

    # SELL
    elif rsi > 60 and macd < macd_signal:
        signal = "SELL"
        reason = "RSI yüksek bölgede ve MACD negatif kesişti."

    return {
        "symbol": symbol,
        "signal": signal,
        "rsi": rsi,
        "macd": macd,
        "macd_signal": macd_signal,
        "adx": adx,
        "reason": reason
    }
