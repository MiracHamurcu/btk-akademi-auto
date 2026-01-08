# 🎓 BTK Akademi Otomatik Token Alma Sistemi

## 📋 Sorun
Kullanıcılar e-Devlet ile giriş yaptıktan sonra auth token'ı **manuel olarak** kopyalayıp yapıştırmak zorunda kalıyor.

## ✅ Çözüm
3 farklı yöntemle otomatik token alma!

---

## 🚀 Kullanım Yöntemleri

### Yöntem 1: Otomatik Token Alma (Selenium) - **TAVSİYE EDİLEN**

#### Kurulum:
```bash
# Selenium kur
pip install selenium

# ChromeDriver indir (Mac için):
brew install chromedriver
```

#### Kullanım:
```bash
python3 btk_auto_login.py
```

**Ne yapar:**
1. Chrome tarayıcısı otomatik açılır
2. BTK Akademi'ye gider
3. Siz e-Devlet ile giriş yaparsınız
4. Script otomatik token'ı yakalar
5. Token `btk_token.txt` dosyasına kaydedilir
6. `btk.py` çalıştırıldığında otomatik yüklenir

---

### Yöntem 2: Manuel Token Girişi (Basit)

#### Kullanım:
```bash
python3 btk_auto_login.py
# Seçenek 2'yi seç
```

**Adımlar:**
1. Tarayıcıda https://www.btkakademi.gov.tr/portal/my-courses aç
2. E-Devlet ile giriş yap
3. F12 → Network → Herhangi bir isteği seç
4. Request Headers'da `authorization: Bearer ...` kısmını kopyala
5. Script'e yapıştır

---

### Yöntem 3: Kayıtlı Token Kullan

Daha önce kaydedilmiş token varsa:
```bash
python3 btk_auto_login.py
# Seçenek 3'ü seç
```

---

## 📂 Dosya Yapısı

```
btk.py                  # Ana script (kurs tamamlama)
btk_auto_login.py       # Token alma aracı
btk_token.txt          # Kaydedilmiş token (otomatik oluşur)
README_TOKEN.md        # Bu dosya
```

---

## 🔄 Akış Diyagramı

```
1. python3 btk_auto_login.py çalıştır
   ↓
2. Yöntem seç (1/2/3)
   ↓
3. Token al
   ↓
4. btk_token.txt'ye kaydet
   ↓
5. python3 btk.py çalıştır
   ↓
6. btk.py otomatik token'ı yükler
   ↓
7. Kurslar otomatik tamamlanır ✅
```

---

## 🛠️ btk.py Güncellemeleri

`btk.py` artık:
- ✅ `btk_token.txt` dosyasından token otomatik yükler
- ✅ Dosya yoksa COOKIE değişkenine bakar
- ✅ Her seferinde token kopyala/yapıştır gerekmez

---

## 💡 Kullanım Örneği

### İlk Kurulum:
```bash
# 1. Token al
python3 btk_auto_login.py
# Seçenek 1 (Selenium) veya 2 (Manuel)

# 2. Kursları tamamla
python3 btk.py
```

### Sonraki Kullanımlar:
```bash
# Token zaten kayıtlı, direkt çalıştır:
python3 btk.py
```

### Token Süresi Dolduğunda:
```bash
# Yeni token al:
python3 btk_auto_login.py
# Seçenek 2 (hızlı manuel giriş)

# Tekrar çalıştır:
python3 btk.py
```

---

## ⚙️ Selenium Kurulumu (Yöntem 1 için)

### macOS:
```bash
# Selenium kur
pip3 install selenium

# ChromeDriver kur
brew install chromedriver

# Güvenlik izni ver
xattr -d com.apple.quarantine /opt/homebrew/bin/chromedriver
```

### Windows:
```bash
pip install selenium
# ChromeDriver indir: https://chromedriver.chromium.org/
# chrome.exe ile aynı klasöre koy
```

### Linux:
```bash
sudo apt install chromium-chromedriver
pip3 install selenium
```

---

## 🔒 Güvenlik

- Token dosyası (`btk_token.txt`) hassas bilgi içerir
- `.gitignore`'a ekleyin
- Kimseyle paylaşmayın
- Token süresi genellikle 7-30 gün

---

## ❓ Sık Sorulan Sorular

**S: Token nasıl çalışır?**
A: E-Devlet girişinden sonra BTK API'si size özel bir anahtar (token) verir. Bu anahtar kimliğinizi doğrular.

**S: Token süresi ne kadar?**
A: Genellikle 7-30 gün. Süresi dolunca yeni token almanız gerekir.

**S: Selenium kurmak zorunda mıyım?**
A: Hayır. Yöntem 2 ile manuel token girebilirsiniz (daha basit).

**S: Her çalıştırmada token girmem gerekir mi?**
A: Hayır! Token bir kez `btk_token.txt`'ye kaydedilir, sonra otomatik yüklenir.

**S: Token güvenli mi?**
A: Token dosyanızı kimseyle paylaşmayın. Sadece BTK API'sine erişim sağlar.

---

## 🎯 Sonuç

Artık kullanıcılarınız:
1. **Bir kez** token alır (`python3 btk_auto_login.py`)
2. **Sürekli** kullanır (`python3 btk.py`)
3. Token süresi dolana kadar **tekrar girmez**

**Kolaylık**: ⭐⭐⭐⭐⭐  
**Güvenlik**: ⭐⭐⭐⭐⭐

---

**Made with ❤️ for BTK Akademi Users**
