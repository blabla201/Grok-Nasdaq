import os
from dotenv import load_dotenv

load_dotenv()

# ======================
# Alpaca Ayarları
# ======================
ALPACA_API_KEY = os.getenv("ALPACA_API_KEY")
ALPACA_SECRET_KEY = os.getenv("ALPACA_SECRET_KEY")
ALPACA_BASE_URL = os.getenv("ALPACA_BASE_URL", "https://paper-api.alpaca.markets")

# ======================
# NTFY (iPhone Bildirim)
# ======================
NTFY_TOPIC = os.getenv("NTFY_TOPIC", "nasdaq-scanner")

# ======================
# Tarama Ayarları
# ======================
SCAN_INTERVAL_SECONDS = 60          # Kaç saniyede bir tarasın
MIN_PRICE = 1.0                     # 1$ altı hisseleri atla
MAX_PRICE = 500.0                   # Üst fiyat limiti
MIN_VOLUME = 100_000                # Minimum günlük hacim filtresi
MIN_RELATIVE_VOLUME = 1.5           # Relative Volume eşiği

# ======================
# Sinyal Seviyeleri (0-100)
# ======================
WATCH_SCORE = 55
PRE_BREAKOUT_SCORE = 70
BREAKOUT_SCORE = 85

# ======================
# Risk Yönetimi
# ======================
DEFAULT_STOP_LOSS_PCT = 0.04        # %4 stop-loss
TARGET1_RR = 1.5                    # 1. hedef Risk/Getiri
TARGET2_RR = 3.0                    # 2. hedef Risk/Getiri
