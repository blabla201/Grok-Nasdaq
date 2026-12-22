"""
Bildirim testi.
Çalıştırmadan önce:
1. ntfy uygulamasında "nasdaq-uyari" konusuna abone ol
2. .env dosyasında NTFY_TOPIC=nasdaq-uyari olduğundan emin ol
"""

from notify.ntfy import send_notification, send_signal_alert

print("Test bildirimi gönderiliyor...")

# Basit test
send_notification(
    title="Test Bildirimi",
    message="NASDAQ Scanner botu başarıyla bağlandı!",
    priority=4,
    tags="white_check_mark"
)

# Sinyal örneği
send_signal_alert(
    symbol="AAPL",
    signal_type="PRE-BREAKOUT",
    price=178.45,
    score=74,
    change_pct=2.35
)

print("Bildirimler gönderildi. Telefonunu kontrol et.")
