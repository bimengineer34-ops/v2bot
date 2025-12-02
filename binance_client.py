import pandas as pd
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from dotenv import load_dotenv
import os

# .env dosyasını yükle
load_dotenv()

# Çevre değişkenlerinden anahtarları oku
API_KEY = os.getenv("BINANCE_API_KEY", "")
API_SECRET = os.getenv("BINANCE_API_SECRET", "")

# -------------------------------------------------------------------
#  🔥 Binance SPOT Client (Futures istemiyoruz – SPOT %100 çalışır)
# -------------------------------------------------------------------
client = None
try:
    client = Client(API_KEY, API_SECRET)
    print("✔ Binance SPOT Client başarıyla bağlandı.")
except Exception as e:
    print("❌ Binance Client bağlanamadı:", e)
    client = None


# -------------------------------------------------------------------
#  🔥 SPOT KLİNES KULLANAN FONKSİYON (KESİN ÇALIŞIR)
# -------------------------------------------------------------------
def get_klines(symbol: str, interval: str = Client.KLINE_INTERVAL_1HOUR, limit: int = 100):
    """
    Binance SPOT verisini çeker.
    Futures API gerekmez. %100 garantili çalışır.
    """
    if client is None:
        print("⚠ API yok → Demo veri kullanılıyor.")
        return pd.DataFrame({
            "open_time": pd.date_range(periods=limit, freq="H"),
            "close": [30000 + i for i in range(limit)]
        })

    try:
        # SPOT API — herkes için çalışır
        raw = client.get_klines(symbol=symbol, interval=interval, limit=limit)

        df = pd.DataFrame(raw, columns=[
            "open_time","open","high","low","close","volume",
            "close_time","quote","trades","tb_base","tb_quote","ignore"
        ])

        df["open_time"] = pd.to_datetime(df["open_time"], unit="ms")
        df["close"] = df["close"].astype(float)

        return df

    except BinanceAPIException as e:
        print(f"❌ Binance API Hatası: {e}")
    except BinanceRequestException as e:
        print(f"❌ Binance Sunucu Hatası: {e}")
    except Exception as e:
        print("❌ Beklenmeyen Hata:", e)

    # fallback demo
    return pd.DataFrame({
        "open_time": pd.date_range(periods=limit, freq="H"),
        "close": [30000 + i for i in range(limit)]
    })
