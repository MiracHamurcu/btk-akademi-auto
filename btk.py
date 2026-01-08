#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import time
import os
from concurrent.futures import ThreadPoolExecutor, az_completed
from threading import Lock

# buraya cookie yapistir (F12 → Network → authorization: Bearer ...)
# VEYA btk_token.txt dosyasına kaydet, otomatik yüklenir
COOKIE = """
buraya_kendi_tokenini_yapistir
"""

print_lock = Lock()

def load_token_from_file(filename='btk_token.txt'):
    """Token'ı dosyadan yükle (varsa)"""
    if os.path.exists(filename):
        try:
            with open(filename, 'r') as f:
                token = f.read().strip()
            if token:
                print(f"✅ Token '{filename}' dosyasından yüklendi!")
                return token
        except:
            pass
    return None

def extract_token():
    # Önce dosyadan token yüklemeyi dene
    file_token = load_token_from_file()
    if file_token:
        return file_token
    
    # Yoksa COOKIE değişkeninden al
    token = COOKIE.strip()
    if 'Bearer' in token:
        return f"Bearer {token.split('Bearer')[1].strip().split()[0]}"
    print("❌ Cookie hatali! Token al:")
    print("1. python3 btk_auto_login.py çalıştır")
    print("2. Veya manuel token yapıştır")
    exit(1)

def req(method, url, headers, data=None, retries=5):
    for i in range(retries):
        try:
            r = requests.request(method, url, headers=headers, json=data, timeout=20)
            if r.status_code == 200: 
                return r.json()
        except: 
            pass
        time.sleep(1)
    return None

def get_courses(h):
    all_courses, first = [], 0
    while True:
        data = req('POST', 'https://www.btkakademi.gov.tr/api/service/v1/employee/course/current/search?language=tr', 
                   h, {"firstResult": first, "maxResults": 100, "filter": {}})
        if not data: break
        courses = data.get('resultSet', [])
        if not courses: break
        all_courses.extend(courses)
        if len(courses) < 100: break
        first += 100
    return all_courses

def get_structure(h, cid):
    data = req('GET', f'https://www.btkakademi.gov.tr/api/service/v1/public/51/course/details/program/syllabus/{cid}?language=tr', h)
    if not data: return []
    ids = []
    for folder in data:
        for c in folder.get('courses', []): ids.append(c['id'])
    return ids

def do_lesson(h, cid, pid, idx, total):
    for attempt in range(5):
        data = req('POST', f'https://www.btkakademi.gov.tr/api/service/v1/course/deliver/start/{cid}', h, {"programId": pid})
        if not data: 
            continue
        aid, title, dur = data.get('attendeeId'), data.get('title', 'N/A'), data.get('duration', 900)
        time.sleep(0.3)
        r = req('PUT', f'https://www.btkakademi.gov.tr/api/service/v1/course/status/{aid}', h, {"duration": dur, "lastPosition": dur})
        if r:
            with print_lock: 
                print(f"  [{idx}/{total}] ok: {title[:50]}...")
            return True
    return False

def complete_course(h, course):
    cid, title, prog = course['courseId'], course.get('courseTitle', 'N/A'), course.get('completionPercentage', 0)
    print(f"\n{'='*50}\n{title}\n{'='*50}")
    if prog >= 100:
        print("zaten tamamlanmis\n")
        return True
    
    ids = get_structure(h, cid)
    if not ids:
        print("bos kurs\n")
        return False
    
    print(f"{len(ids)} ders bulundu")
    
    for tur in range(3):
        print(f"\ntur {tur+1}/3 - {len(ids)} ders isleniyor...\n")
        start, failed = time.time(), []
        
        with ThreadPoolExecutor(max_workers=10) as ex:
            futures = [(ex.submit(do_lesson, h, cid_item, cid, i, len(ids)), cid_item, i) for i, cid_item in enumerate(ids, 1)]
            for f, cid_item, i in futures:
                if not f.result(): 
                    failed.append((cid_item, i))
        
        ok = len(ids) - len(failed)
        print(f"\n{ok}/{len(ids)} ders tamamlandi ({time.time()-start:.1f}s)")
        
        if not failed:
            print("kurs tamamlandi\n")
            return True
        
        print(f"{len(failed)} ders basarisiz, tekrar deneniyor...")
        ids = [c for c, _ in failed]
        time.sleep(2)
    
    print(f"{len(failed)} ders tamamlanamadi\n")
    return False

def main():
    print("\nBTK Akademi Otomatik Tamamlama Scripti")
    print("="*50)
    
    if "buraya_kendi_tokenini_yapistir" in COOKIE:
        print("\ncookie degistirilmemis!")
        print("dosyayi ac, COOKIE kismina kendi tokenini yapistir")
        exit(1)
    
    token = extract_token()
    h = {'accept': '*/*', 'authorization': token, 'content-type': 'application/json', 
         'user-agent': 'Mozilla/5.0'}
    
    print("token kontrol ediliyor...")
    if not req('POST', 'https://www.btkakademi.gov.tr/api/service/v1/employee/course/current/search?language=tr', 
               h, {"firstResult": 0, "maxResults": 1, "filter": {}}):
        print("token gecersiz, yeni cookie al")
        exit(1)
    print("token ok\n")
    
    print("kurslar getiriliyor...")
    courses = get_courses(h)
    if not courses:
        print("kayitli kurs bulunamadi")
        exit(1)
    
    print(f"{len(courses)} kurs bulundu\n")
    print("="*50)
    print("islem basliyor...")
    print("="*50)
    
    start_time, ok = time.time(), 0
    for i, c in enumerate(courses, 1):
        print(f"\n[{i}/{len(courses)}] kurs isleniyor...")
        if complete_course(h, c): 
            ok += 1
    
    print(f"\n{'='*50}")
    print("tamamlandi!")
    print(f"{'='*50}")
    print(f"basarili: {ok}/{len(courses)}")
    print(f"sure: {(time.time()-start_time)/60:.1f} dakika")
    print("="*50)

if __name__ == "__main__":
    try: 
        main()
    except KeyboardInterrupt: 
        print("\n\nislem durduruldu")
    except Exception as e: 
        print(f"\nhata: {e}")
