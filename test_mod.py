import os
import requests

# Modrinth API Base URL ve zorunlu User-Agent başlığı
BASE_URL = "https://api.modrinth.com/v2"
HEADERS = {
    "User-Agent": "AlpsidTestLauncher/1.0.0 (alpsidofficial@gmail.com)"
}

def mod_indir(mod_adi, mc_surumu, loader):
    print(f"\n[1/3] '{mod_adi}' Modrinth üzerinde aranıyor...")
    
    # Arama isteği
    search_url = f"{BASE_URL}/search"
    params = {
        "query": mod_adi,
        "limit": 5, # İlk 5 sonucu getir
        "facets": f'[["versions:{mc_surumu}"], ["categories:{loader}"]]'
    }
    
    response = requests.get(search_url, headers=HEADERS, params=params)
    if response.status_code != 200:
        print(f"Hata: API'ye bağlanılamadı! Kod: {response.status_code}")
        return
    
    data = response.json()
    hits = data.get("hits", [])
    
    if not hits:
        print(f"'{mc_surumu}' ve '{loader}' kriterlerine uygun mod bulunamadı: {mod_adi}")
        return
    
    # Bulunan sonuçları listele
    print("\nBulunan Sonuçlar:")
    for i, mod in enumerate(hits):
        print(f"[{i+1}] {mod['title']} ({mod['description'][:60]}...)")
    
    # Kullanıcıdan seçim yapmasını iste
    try:
        secim = int(input("\nİndirmek istediğiniz modun numarasını girin (İptal için 0): "))
        if secim == 0:
            print("İşlem iptal edildi.")
            return
        secilen_mod = hits[secim - 1]
    except (ValueError, IndexError):
        print("Geçersiz seçim yaptınız!")
        return
        
    project_id = secilen_mod["project_id"]
    print(f"\nSeçilen: {secilen_mod['title']} (ID: {project_id})")
    
    print("[2/3] Uyumlu sürüm dosyası sorgulanıyor...")
    
    # Sürüm ve indirme linki sorgulama
    versions_url = f"{BASE_URL}/project/{project_id}/version"
    version_params = {
        "game_versions": f'["{mc_surumu}"]',
        "loaders": f'["{loader}"]'
    }
    
    v_response = requests.get(versions_url, headers=HEADERS, params=version_params)
    if v_response.status_code != 200 or not v_response.json():
        print("Bu modun seçtiğiniz sürüm için uygun bir dosyası bulunamadı.")
        return
        
    en_son_surum = v_response.json()[0]
    dosya_bilgisi = en_son_surum["files"][0]
    
    dosya_adi = dosya_bilgisi["filename"]
    indirme_linki = dosya_bilgisi["url"]
    
    print(f"[3/3] İndiriliyor: {dosya_adi}...")
    
    # Masaüstünde veya scriptin yanında 'test_mods' klasörüne kaydet
    indirme_klasoru = "./test_mods"
    os.makedirs(indirme_klasoru, exist_ok=True)
    dosya_yolu = os.path.join(indirme_klasoru, dosya_adi)
    
    jar_response = requests.get(indirme_linki, headers=HEADERS)
    if jar_response.status_code == 200:
        with open(dosya_yolu, "wb") as f:
            f.write(jar_response.content)
        print(f"\nBaşarılı! Mod kaydedildi:\nKonum: {os.path.abspath(dosya_yolu)}")
    else:
        print("Mod dosyası indirilirken bir hata oluştu.")

if __name__ == "__main__":
    print("--- Modrinth Test Mod İndiricisi ---")
    aranacak_mod = input("Aratmak istediğiniz mod adı (Örn: Sodium, JEI, Lithium): ")
    oyun_surumu = input("Minecraft Sürümü (Örn: 1.20.1, 1.21): ")
    mod_yukleyici = input("Loader / Mod Yükleyici (fabric, forge, neoforge): ").lower()
    
    mod_indir(aranacak_mod, oyun_surumu, mod_yukleyici)