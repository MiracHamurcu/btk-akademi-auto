#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
BTK Akademi - Otomatik E-Devlet Girişi ve Token Alma
Kullanıcı e-Devlet'e giriş yapar, script otomatik token'ı alır
"""

import time
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

def get_btk_token_with_selenium():
    """
    Selenium ile BTK Akademi'ye giriş yapar ve auth token'ı döndürür
    """
    print("\n🚀 BTK Akademi Token Alma Başlatılıyor...")
    print("="*60)
    
    # Chrome ayarları
    chrome_options = Options()
    # chrome_options.add_argument('--headless')  # Arka planda çalış (görmek için kapat)
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--disable-blink-features=AutomationControlled')
    
    # WebDriver başlat
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    
    try:
        print("\n📱 BTK Akademi'ye gidiliyor...")
        driver.get("https://www.btkakademi.gov.tr/portal/my-courses")
        
        print("\n⏳ E-Devlet giriş sayfası bekleniyor...")
        print("👉 Lütfen tarayıcıda E-DEVLET ile giriş yapın!")
        print("   (TC Kimlik No, Şifre girin ve giriş yapın)")
        print("="*60)
        
        # Kullanıcının giriş yapmasını bekle (max 5 dakika)
        wait = WebDriverWait(driver, 300)
        
        # Giriş yapıldığında authorization header'ı bekle
        token = None
        max_attempts = 100
        
        for i in range(max_attempts):
            # Network isteklerini kontrol et
            logs = driver.get_log('performance')
            
            for log in logs:
                try:
                    message = json.loads(log['message'])
                    method = message.get('message', {}).get('method', '')
                    
                    # Request header'larını kontrol et
                    if method == 'Network.requestWillBeSent':
                        params = message.get('message', {}).get('params', {})
                        headers = params.get('request', {}).get('headers', {})
                        
                        # Authorization header'ı bul
                        if 'authorization' in headers or 'Authorization' in headers:
                            auth = headers.get('authorization') or headers.get('Authorization')
                            if auth and 'Bearer' in auth:
                                token = auth
                                print(f"\n✅ Token bulundu! (Deneme {i+1}/{max_attempts})")
                                break
                except:
                    pass
            
            if token:
                break
            
            # Cookie'den token almayı dene
            try:
                # Local storage'dan token al
                local_token = driver.execute_script(
                    "return localStorage.getItem('authToken') || localStorage.getItem('token') || null;"
                )
                if local_token:
                    token = f"Bearer {local_token}"
                    print(f"\n✅ Token localStorage'dan alındı!")
                    break
            except:
                pass
            
            time.sleep(2)
            
            if i % 10 == 0:
                print(f"⏳ Giriş bekleniyor... ({i*2} saniye)")
        
        if not token:
            # Manuel olarak token almayı dene
            print("\n⚠️  Otomatik token alınamadı.")
            print("\n📋 Manuel token alma talimatları:")
            print("1. Tarayıcıda F12 tuşuna bas")
            print("2. Network sekmesine git")
            print("3. Herhangi bir sayfaya tıkla")
            print("4. Request Headers'da 'authorization' başlığını bul")
            print("5. Bearer ... kısmını kopyala")
            print("\nToken'ı buraya yapıştır (Enter'a bas):")
            token = input().strip()
            
            if not token.startswith('Bearer'):
                token = f"Bearer {token}"
        
        print("\n" + "="*60)
        print("✅ TOKEN BAŞARIYLA ALINDI!")
        print("="*60)
        print(f"\n🔑 Token:\n{token[:80]}...")
        
        return token
        
    except Exception as e:
        print(f"\n❌ Hata: {e}")
        return None
        
    finally:
        print("\n🔄 Tarayıcı kapatılıyor...")
        time.sleep(2)
        driver.quit()


def get_btk_token_simple():
    """
    Basit yöntem: Kullanıcı manuel giriş yapar, script sadece bekler
    """
    print("\n🌐 BTK Akademi'ye giriş yapın...")
    print("="*60)
    print("\n1. Tarayıcıda şu adresi açın:")
    print("   👉 https://www.btkakademi.gov.tr/portal/my-courses")
    print("\n2. E-Devlet ile giriş yapın")
    print("\n3. Giriş yaptıktan sonra F12 tuşuna basın")
    print("4. Network sekmesine gidin")
    print("5. Herhangi bir sayfaya tıklayın (Kurslarım vb.)")
    print("6. İsteklerden birini seçin")
    print("7. Request Headers kısmında 'authorization:' başlığını bulun")
    print("8. 'Bearer eyJh...' kısmını kopyalayın")
    print("\n" + "="*60)
    
    token = input("\n🔑 Token'ı buraya yapıştırın: ").strip()
    
    if not token:
        print("❌ Token boş olamaz!")
        return None
    
    if not token.startswith('Bearer'):
        token = f"Bearer {token}"
    
    print("\n✅ Token alındı!")
    return token


def save_token_to_file(token, filename='btk_token.txt'):
    """Token'ı dosyaya kaydet"""
    with open(filename, 'w') as f:
        f.write(token)
    print(f"\n💾 Token '{filename}' dosyasına kaydedildi!")


def load_token_from_file(filename='btk_token.txt'):
    """Token'ı dosyadan oku"""
    try:
        with open(filename, 'r') as f:
            token = f.read().strip()
        if token:
            print(f"\n✅ Token '{filename}' dosyasından yüklendi!")
            return token
    except FileNotFoundError:
        print(f"\n⚠️  '{filename}' dosyası bulunamadı.")
    return None


if __name__ == "__main__":
    print("\n🎓 BTK Akademi Token Alma Aracı")
    print("="*60)
    print("\nSeçenekler:")
    print("1. Selenium ile otomatik token al (tarayıcı açılır)")
    print("2. Manuel token gir (basit yöntem)")
    print("3. Kayıtlı token'ı kullan")
    
    choice = input("\nSeçiminiz (1/2/3): ").strip()
    
    token = None
    
    if choice == '1':
        print("\n⚠️  Selenium kurulu olmalı: pip install selenium")
        print("⚠️  ChromeDriver gerekli!")
        token = get_btk_token_with_selenium()
    elif choice == '2':
        token = get_btk_token_simple()
    elif choice == '3':
        token = load_token_from_file()
    else:
        print("❌ Geçersiz seçim!")
        exit(1)
    
    if token:
        save_token_to_file(token)
        print("\n🎉 İşlem tamamlandı!")
        print(f"\n💡 Token'ı btk.py dosyasında kullanabilirsiniz:")
        print(f'   COOKIE = """\n   authorization: {token}\n   """')
    else:
        print("\n❌ Token alınamadı!")
