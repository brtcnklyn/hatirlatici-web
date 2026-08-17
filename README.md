# Hatırlatıcı — iPhone Web Uygulaması (PWA)

iPhone (ve her telefon) için sunucusuz hatırlatma uygulaması. Safari'den "Ana Ekrana Ekle" ile uygulama gibi çalışır.

- 🎤 **Sesli giriş:** not yazarken klavyedeki mikrofona bas, Türkçe konuş.
- 📅 Tarih + isteğe bağlı saat, gün gün liste, düzenleme, tamamlama.
- ⏰ **Saatli hatırlatma:** "Takvime ekle" → iPhone'un kendi Takvim'ine native alarm olarak eklenir, tam o saatte uyarır (uygulama kapalı olsa bile).
- 📴 Tamamen çevrimdışı; notlar sadece telefonda (localStorage), hiçbir yere gönderilmez.

## Kurulum (iPhone)
1. Safari'de uygulama adresini aç.
2. Paylaş (kare+ok) → **Ana Ekrana Ekle**.
3. Ana ekrandaki simgeden aç, uygulama gibi tam ekran çalışır.

## Dosyalar
- `index.html` — tüm uygulama (arayüz + mantık)
- `manifest.webmanifest`, `sw.js` — PWA (kurulabilirlik + çevrimdışı)
- `icon-*.png`, `apple-touch-icon.png` — simgeler (`make_icons.py` ile üretildi)

Barındırma: GitHub Pages.
