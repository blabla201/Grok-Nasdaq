# Grok NASDAQ Scanner

NASDAQ hisse tarama ve erken uyarı botu.  
ntfy ile iPhone bildirimi destekler.

> Sadece sinyal üretir. Otomatik alım-satım yapmaz.

Repo: https://github.com/blabla201/Grok-Nasdaq

---

## Telefondan Kurulum

### 1. Dosyaları Yükle

1. Aşağıdaki ZIP’i indir.
2. ZIP’i aç.
3. GitHub uygulamasında **Grok-Nasdaq** reposuna gir.
4. **Add file → Upload files** ile tüm dosya ve klasörleri yükle.

### 2. ntfy Ayarı

1. ntfy uygulamasını aç.
2. Yeni konu ekle → adı: **nasdaq-uyari**
3. Subscribe et.

### 3. Railway ile 7/24 Çalıştırma (Önerilen)

1. Telefondan [railway.app](https://railway.app) adresine git.
2. GitHub ile giriş yap.
3. **New Project → Deploy from GitHub repo** → `Grok-Nasdaq` seç.
4. **Variables** kısmına şunları ekle:

```
ALPACA_API_KEY=senin_api_key
ALPACA_SECRET_KEY=senin_secret_key
ALPACA_BASE_URL=https://paper-api.alpaca.markets
NTFY_TOPIC=nasdaq-uyari
```

### 4. Test

Railway deploy olduktan sonra logları kontrol et.  
Bildirim testi için `test_notify.py` dosyasını kullanabilirsin.

---

## Mevcut Özellikler

- Alpaca veri çekme
- ntfy bildirim sistemi
- Temel yapı hazır

## Sonraki Adımlar

- Teknik indikatörler (EMA, VWAP, Relative Volume...)
- Puanlama sistemi (0-100)
- WATCH / PRE-BREAKOUT / BREAKOUT sinyalleri
- Streamlit arayüzü

---

## Notlar

- Paper Trading hesabı yeterlidir.
- Botun sürekli çalışması için Railway (veya benzeri) servis gerekir.
- Gerçek zamanlı veri ücretsiz planda sınırlı olabilir.
