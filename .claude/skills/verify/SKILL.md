---
name: verify
description: canxansa.com sitesinde yapılan her değişikliği yayına göndermeden önce uçtan uca doğrular. HTML, CSS, JS, dil, form, sitemap ya da görsel değişince, "kontrol et", "çalışıyor mu", "yayınla" denince kullan.
---

# Site doğrulama

`main` dalına giden her şey canlıya çıkar. Aşağıdakiler geçmeden push önerme.

1. Depo kökünde dört kontrolü çalıştır:
   ```
   python3 tools/site-check.py
   python3 tools/home-check.py
   node tools/language-test.mjs
   NODE_PATH=$(npm root -g) node tools/browser-check.mjs --shots <geçici klasör>
   ```
   Tarayıcı kontrolü Playwright ister. Yoksa kurmadan önce sor; kontrol yapılmadıysa "yapılmadı" de.
2. Değişen sayfaları tarayıcı kontrolüne yol olarak ekle: `node tools/browser-check.mjs --shots <klasör> /poland-freight/ /pl/`
3. Ekran görüntülerini aç ve bak: taşan yazı, üst üste binen öğe, eksik görsel, yanlış dil. Arapça sayfa sağdan sola olmalı.
4. Hata varsa düzelt ve baştan çalıştır. Kontrolü geçirmek için kontrolün kendisini gevşetme.

`site-check.py` yalnız kırık linkte hata kodu verir; canonical, title ve sitemap satırlarını raporda ayrıca oku.

## Sınırlar
- Gerçek teklif formunu gönderme, test talebi bile olsa. Tarayıcı kontrolü dışarı istekleri keser; bu yüzden Formspree teslimi ve Analytics doğrulanmış sayılmaz.
- Repo herkese açık: müşteri, fiyat, tedarikçi ve güvenlik notu yazma.
- Rapor: ne çalıştı, ne bulundu, ne kontrol edilemedi. Yayın Anıl onayıyla.
