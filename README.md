# 🎓 BTK Akademi Otomatik Kurs Tamamlama

BTK Akademi kurslarını otomatik olarak tamamlayan Python scripti. E-Devlet girişi ile token alma sistemi.

## ✨ Özellikler

- ✅ Otomatik kurs tamamlama
- ✅ E-Devlet token otomasyonu (3 farklı yöntem)
- ✅ Çoklu thread desteği (hızlı işlem)
- ✅ Otomatik yeniden deneme mekanizması
- ✅ İlerleme takibi
- ✅ Token dosyası ile tek seferlik giriş

## 📋 Gereksinimler

```bash
Python 3.6+
requests
selenium (opsiyonel - otomatik token alma için)
```

## 🚀 Kurulum

### 1. Repository'yi Klonla
```bash
git clone https://github.com/KULLANICI_ADIN/btk-akademi-auto.git
cd btk-akademi-auto
```

### 2. Gerekli Paketleri Kur
```bash
pip3 install requests

# Otomatik token alma için (opsiyonel):
pip3 install selenium
```

### 3. ChromeDriver Kur (Selenium için - opsiyonel)
```bash
# macOS
brew install chromedriver

# Linux
sudo apt install chromium-chromedriver

# Windows
# https://chromedriver.chromium.org/ adresinden indir
```

## 💡 Kullanım

### Yöntem 1: Otomatik Token Alma (Tavsiye Edilen)

```bash
# 1. Token al
python3 btk_auto_login.py
# Seçenek 1'i seç, tarayıcı açılır, e-Devlet ile giriş yap

# 2. Kursları tamamla
python3 btk.py
```

### Yöntem 2: Manuel Token Girişi (Basit)

```bash
# 1. Token al
python3 btk_auto_login.py
# Seçenek 2'yi seç

# 2. BTK Akademi'ye giriş yap
# https://www.btkakademi.gov.tr/portal/my-courses

# 3. F12 → Network → authorization header'ı kopyala

# 4. Token'ı yapıştır

# 5. Kursları tamamla
python3 btk.py
```

### Yöntem 3: Direkt Çalıştır (Token Kayıtlıysa)

```bash
# Token zaten btk_token.txt'de varsa:
python3 btk.py
```

## 📂 Dosyalar

```
btk.py                 # Ana script (kurs tamamlama)
btk_auto_login.py      # Token alma aracı
btk_token.txt         # Kaydedilmiş token (otomatik oluşur)
README.md             # Bu dosya
README_BTK_TOKEN.md   # Token sistemi detaylı döküman
.gitignore            # Hassas dosyaları GitHub'dan gizle
```

## 🔒 Güvenlik

- ⚠️ `btk_token.txt` dosyanızı **KİMSEYLE PAYLAŞMAYIN**
- ⚠️ Token dosyası `.gitignore`'da, GitHub'a yüklenmez
- ⚠️ Token süresi genellikle 7-30 gün
- ✅ Token süresi dolunca `btk_auto_login.py` ile yeni token alın

## 🎯 Nasıl Çalışır?

1. **Token Alma**: E-Devlet ile giriş yaptıktan sonra API token'ı alınır
2. **Token Kaydetme**: Token `btk_token.txt` dosyasına kaydedilir
3. **Otomatik Yükleme**: `btk.py` her çalıştırıldığında token otomatik yüklenir
4. **Kurs Tamamlama**: Tüm kurslar sırayla işlenir
5. **İlerleme**: Her ders için durum gösterilir

## 📊 Örnek Çıktı

```
BTK Akademi Otomatik Tamamlama Scripti
==================================================
✅ Token 'btk_token.txt' dosyasından yüklendi!
token kontrol ediliyor...
token ok

kurslar getiriliyor...
45 kurs bulundu

==================================================
islem basliyor...
==================================================

[1/45] kurs isleniyor...
==================================================
Python Programlama
==================================================
12 ders bulundu

tur 1/3 - 12 ders isleniyor...

  [1/12] ok: Python'a Giriş...
  [2/12] ok: Değişkenler ve Veri Tipleri...
  [3/12] ok: Kontrol Yapıları...
  ...

12/12 ders tamamlandi (25.3s)
kurs tamamlandi

==================================================
tamamlandi!
==================================================
basarili: 45/45
sure: 18.5 dakika
==================================================
```

## ❓ SSS

**S: Token nasıl alınır?**  
A: `python3 btk_auto_login.py` çalıştırın, 3 yöntemden birini seçin.

**S: Token süresi ne kadar?**  
A: Genellikle 7-30 gün. Süresi dolunca yeni token alın.

**S: Selenium kurmak zorunda mıyım?**  
A: Hayır, manuel token girişi (Yöntem 2) daha basittir.

**S: Güvenli mi?**  
A: Evet, token sadece sizin bilgisayarınızda saklanır. GitHub'a yüklenmez.

**S: Her kursu tamamlayabilir mi?**  
A: Evet, kayıtlı olduğunuz tüm kursları tamamlar.

## ⚠️ Yasal Uyarı

Bu script eğitim amaçlıdır. BTK Akademi kullanım koşullarına uygun şekilde kullanın. Scriptin sorumluluğu kullanıcıya aittir.

## 🤝 Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/yeniOzellik`)
3. Commit yapın (`git commit -am 'Yeni özellik eklendi'`)
4. Branch'i push edin (`git push origin feature/yeniOzellik`)
5. Pull Request oluşturun

## 📝 Lisans

Bu proje MIT lisansı altındadır.

## 👨‍💻 Geliştirici

Made with ❤️ for BTK Akademi students

---

⭐ Beğendiyseniz yıldız atmayı unutmayın!
