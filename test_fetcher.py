"""
Basit test dosyası.
Çalıştırmak için: python test_fetcher.py
"""
from data.fetcher import DataFetcher

def main():
    print("=" * 50)
    print("Alpaca Bağlantı Testi Başlıyor...")
    print("=" * 50)

    fetcher = DataFetcher()

    print("\n1. Sembol listesi çekiliyor...")
    symbols = fetcher.get_all_tradable_symbols()
    print(f"   Toplam aktif sembol sayısı: {len(symbols)}")
    if symbols:
        print(f"   İlk 15 sembol: {symbols[:15]}")
    else:
        print("   HATA: Sembol listesi boş geldi. API anahtarlarını kontrol et.")
        return

    print("\n2. AAPL anlık fiyat deneniyor...")
    quotes = fetcher.get_latest_quotes(["AAPL", "TSLA", "NVDA"])
    if quotes:
        for symbol, q in quotes.items():
            print(f"   {symbol} → Bid: {q.bid_price:.2f} | Ask: {q.ask_price:.2f}")
    else:
        print("   Quote alınamadı.")

    print("\n3. AAPL 5 dakikalık barlar deneniyor...")
    df = fetcher.get_bars("AAPL", timeframe="5Min", limit=10)
    if not df.empty:
        print(f"   {len(df)} adet bar geldi.")
        print(df.tail(3)[["open", "high", "low", "close", "volume"]])
    else:
        print("   Bar verisi alınamadı.")

    print("\n" + "=" * 50)
    print("Test tamamlandı.")
    print("=" * 50)

if __name__ == "__main__":
    main()
