from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from binance.client import Client
import pandas as pd
import os
from .wallet import get_demo_wallet
from .news_client import get_latest_news
from .pro_engine import scan_market, analyze_symbol
from .ai_engine import ai_signal, ai_comment, ai_analysis
from .multi_tf_engine import get_multi_tf
from .binance_client import get_klines 

app = FastAPI(title="V2BOT Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# NOT: Eski API_KEY ve client tanımları binance_client.py'ye taşınmıştır.

TRACKED_SYMBOLS = ["BTCUSDT","ETHUSDT","SOLUSDT","XRPUSDT","BNBUSDT"]


# 1. /api/summary (Dashboard)
@app.get("/api/summary")
def summary():

    wallet = get_demo_wallet()

    # --- Chart Data (BTC) ---
    df = get_klines("BTCUSDT")
    labels = [t.strftime("%d %b %H:%M") for t in df["open_time"]]
    prices = [float(x) for x in df["close"]]

    # --- Cards ---
    cards = []
    for sym in TRACKED_SYMBOLS:
        df2 = get_klines(sym, limit=10) 
        
        if df2.empty or len(df2) < 2:
            last = 0.0
            pct = 0.0
        else:
            last = float(df2["close"].iloc[-1])
            prev = float(df2["close"].iloc[-2])
            pct = (last - prev) / prev * 100
            
        cards.append({
            "symbol": sym,
            "name": sym.replace("USDT",""),
            "price": last,
            "change_pct": pct
        })
        
    market_scan = scan_market(TRACKED_SYMBOLS)
    news = get_latest_news()

    return {
        "equity": wallet["equity"],
        "equity_change_pct": wallet["equity_change_pct"],
        "main_symbol": "BTCUSDT",
        "main_symbol_label": "Bitcoin USD (BTCUSDT)",

        "chart": {
            "labels": labels,
            "prices": prices
        },

        "cards": cards,
        "strong_buys": [s["symbol"] for s in market_scan["strong_buys"]],
        "news": news
    }


# 2. /api/wallet (Wallet Page)
@app.get("/api/wallet")
def wallet_info():
    return get_demo_wallet()


# 3. /api/signals (Pump/Alarm Page)
@app.get("/api/signals")
def signals():
    market_scan = scan_market(TRACKED_SYMBOLS)
    
    pump_list = [
        {"symbol": p["symbol"], "change": p["pump_pct"]} 
        for p in market_scan["pump_alerts"]
    ]
    
    return {
        "pumps": pump_list,
        "strong_buys": market_scan["strong_buys"]
    }


# 4. /api/details/{symbol} (Coin Details Page)
@app.get("/api/details/{symbol}")
def details(symbol: str):
    
    if symbol not in TRACKED_SYMBOLS:
        raise HTTPException(status_code=404, detail="Sembol bulunamadı")
        
    df = get_klines(symbol, limit=100)
    
    if df.empty:
        raise HTTPException(status_code=503, detail="Veri çekilemiyor.")

    labels = [t.strftime("%d %b %H:%M") for t in df["open_time"]]
    prices = [float(x) for x in df["close"]]
    
    signal_data = ai_signal(symbol)
    multi_tf = get_multi_tf(symbol)
    analysis_data = analyze_symbol(symbol)
    
    indicators_for_analysis = {
        "rsi": analysis_data["rsi"],
        "macd": analysis_data["macd"],
        "macd_signal": analysis_data["macd_signal"],
        "adx": analysis_data["adx"],
    }
    
    detailed_ai_text = ai_analysis(symbol, indicators_for_analysis)

    return {
        "symbol": symbol,
        "chart": {
            "labels": labels,
            "prices": prices
        },
        "signal": signal_data,
        "multi_tf": multi_tf,
        "detailed_ai_text": detailed_ai_text
    }


# 5. /api/history (History Page)
@app.get("/api/history")
def history():
    return [
        {"time": "2025-12-01 08:30", "symbol": "BTCUSDT", "type": "LONG", "pnl": 42.50},
        {"time": "2025-11-28 15:45", "symbol": "ETHUSDT", "type": "SHORT", "pnl": -15.80},
        {"time": "2025-11-27 10:10", "symbol": "SOLUSDT", "type": "LONG", "pnl": 10.15},
    ]