# 🚀 GitHub'a Yükleme Adımları

## ✅ Tamamlanan Adımlar:
- ✅ Git repository oluşturuldu
- ✅ .gitignore eklendi (hassas dosyalar korunuyor)
- ✅ README.md oluşturuldu
- ✅ İlk commit yapıldı

## 📝 Şimdi Yapılacaklar:

### 1. GitHub'da Repository Oluştur

1. **GitHub'a git**: https://github.com
2. **Sign in** (Giriş yap)
3. **Sağ üstte (+)** simgesine tıkla
4. **"New repository"** seç

**Repository ayarları:**
- **Repository name**: `btk-akademi-auto` (veya istediğin isim)
- **Description**: `BTK Akademi kurslarını otomatik tamamlayan Python scripti`
- **Public** veya **Private** seç
- ❌ **Initialize this repository with a README** (TIKLA YAPMA!)
- **Create repository** tıkla

### 2. Terminalden GitHub'a Yükle

GitHub'da yeni oluşturduğun repository'nin URL'sini kopyala, örnek:
```
https://github.com/KULLANICI_ADIN/btk-akademi-auto.git
```

Sonra şu komutları çalıştır:

```bash
# GitHub repository'sini bağla (URL'yi kendininkiyle değiştir!)
git remote add origin https://github.com/KULLANICI_ADIN/btk-akademi-auto.git

# Ana branch ismini main yap (zaten main)
git branch -M main

# GitHub'a yükle
git push -u origin main
```

### 3. GitHub Kimlik Doğrulama

İlk yükleme sırasında GitHub kullanıcı adı ve şifre isteyebilir.

**Yeni GitHub için (2021+):**
- Şifre yerine **Personal Access Token** gerekir
- Token oluşturmak için: https://github.com/settings/tokens
  - **Generate new token (classic)**
  - **Note**: "BTK Upload"
  - **Expiration**: 90 days
  - **Scopes**: `repo` (tüm checkboxları seç)
  - **Generate token**
  - Token'ı kopyala (bir daha göremezsin!)
  - Şifre yerine bu token'ı kullan

### 4. Alternatif: SSH Key Kullan (Tavsiye Edilen)

```bash
# SSH key oluştur
ssh-keygen -t ed25519 -C "your.email@example.com"
# Enter 3 kez bas (şifre yok)

# Public key'i kopyala
cat ~/.ssh/id_ed25519.pub
# Çıktıyı kopyala

# GitHub'a ekle:
# Settings → SSH and GPG keys → New SSH key
# Başlık: "Mac" 
# Key: kopyaladığın metni yapıştır
# Add SSH key

# Repository URL'sini SSH'ye çevir:
git remote set-url origin git@github.com:KULLANICI_ADIN/btk-akademi-auto.git

# Tekrar push et
git push -u origin main
```

---

## 🎯 Özet Komutlar

```bash
# GitHub'da repository oluştur (web üzerinden)

# Sonra terminal'de:
git remote add origin https://github.com/KULLANICI_ADIN/btk-akademi-auto.git
git push -u origin main

# Kullanıcı adı ve token gir
```

---

## 📦 Sonraki Güncellemeler İçin

Dosyalarda değişiklik yaptığında:

```bash
# Değişiklikleri ekle
git add .

# Commit yap
git commit -m "Açıklama mesajı"

# GitHub'a yükle
git push
```

---

## ⚠️ Önemli Notlar

1. **btk_token.txt** GitHub'a YÜKLENMEYECEKTİR (.gitignore'da)
2. **cards.txt, dead.txt** gibi hassas dosyalar YÜKLENMEYECEKTİR
3. Sadece **kod dosyaları** yüklenecek
4. **README.md** repository ana sayfasında görünecek

---

## 🎉 Tamamlandığında

Repository URL'si:
```
https://github.com/KULLANICI_ADIN/btk-akademi-auto
```

Buradan:
- Kod görülebilir
- Clone edilebilir
- Star alabilir
- Fork yapılabilir

---

**Başarılar! 🚀**
