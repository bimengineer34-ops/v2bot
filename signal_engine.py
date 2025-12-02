import pandas as pd
import numpy as np


# =========================================================
# EMA
# =========================================================
def ema(series, period):
    return series.ewm(span=period, adjust=False).mean()


# =========================================================
# RSI
# =========================================================
def calc_rsi(series, period=14):
    delta = series.diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.ewm(alpha=1/period, min_periods=period).mean()
    avg_loss = loss.ewm(alpha=1/period, min_periods=period).mean()

    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))

    return rsi


# =========================================================
# MACD
# =========================================================
def calc_macd(series):
    ema12 = ema(series, 12)
    ema26 = ema(series, 26)

    macd = ema12 - ema26
    signal = ema(macd, 9)
    hist = macd - signal

    return macd, signal, hist


# =========================================================
# ADX
# =========================================================
def calc_adx(df, period=14):
    df = df.copy()

    df["+DM"] = df["high"].diff()
    df["-DM"] = df["low"].diff() * -1

    df["+DM"] = np.where((df["+DM"] > df["-DM"]) & (df["+DM"] > 0), df["+DM"], 0)
    df["-DM"] = np.where((df["-DM"] > df["+DM"]) & (df["-DM"] > 0), df["-DM"], 0)

    df["TR"] = np.maximum(df["high"] - df["low"],
                   np.maximum(abs(df["high"] - df["close"].shift()),
                              abs(df["low"] - df["close"].shift())))

    df["+DI"] = 100 * (df["+DM"].rolling(period).sum() / df["TR"].rolling(period).sum())
    df["-DI"] = 100 * (df["-DM"].rolling(period).sum() / df["TR"].rolling(period).sum())

    df["DX"] = (abs(df["+DI"] - df["-DI"]) / (df["+DI"] + df["-DI"])) * 100
    adx = df["DX"].rolling(period).mean()

    return adx


# =========================================================
# ANA FONKSİYON — pro_engine.py tarafından çağrılıyor
# =========================================================
def add_indicators(df):
    df = df.copy()

    # RSI
    df["rsi"] = calc_rsi(df["close"])

    # MACD
    macd, signal, hist = calc_macd(df["close"])
    df["macd"] = macd
    df["macd_signal"] = signal
    df["macd_hist"] = hist

    # EMA’lar
    df["ema20"] = ema(df["close"], 20)
    df["ema50"] = ema(df["close"], 50)
    df["ema200"] = ema(df["close"], 200)

    # ADX
    df["adx"] = calc_adx(df)

    return df
