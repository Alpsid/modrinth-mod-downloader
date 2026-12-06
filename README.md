# 🧩 Modrinth Mod Downloader

[🇬🇧 English](#english) | [🇹🇷 Türkçe](#türkçe)

---

<a name="english"></a>
## 🇬🇧 English

A lightweight Python CLI tool that uses the **Modrinth v2 API** to search for Minecraft mods by name, game version, and mod loader (`fabric`, `forge`, `neoforge`), and automatically downloads the latest compatible `.jar` file.

### ✨ Features
- **Version & Loader Filtering:** Searches Modrinth specifically for your chosen Minecraft version and loader (`fabric`, `forge`, `neoforge`).
- **Interactive Selection:** Lists the top 5 matching mods with short descriptions so you can pick the exact one you want (or enter `0` to cancel).
- **Automatic Latest Build Fetch:** Queries `/project/{id}/version` and downloads the newest compatible `.jar` file automatically.
- **Auto-Organized Output:** Creates a `./test_mods` folder in the working directory and saves downloaded mod files there.
- **One-Click Windows Launcher:** Includes `çalıştır test_mod.bat` for launching directly on Windows.

### 📁 Project Structure
```text
.
├── test_mod.py               # Main Python CLI script
└── çalıştır test_mod.bat     # Windows batch launcher
```

### 📋 Requirements
- **Python 3**
- **`requests`** library

### 🚀 Installation & Usage

1. Download the project files or clone the repository:
   ```bash
   git clone https://github.com/Alpsid/modrinth-mod-downloader.git
   cd modrinth-mod-downloader
   ```
2. Install the required dependency:
   ```bash
   pip install requests
   ```
3. Run the tool:
   - **Windows (Quick Launch):** Double-click `çalıştır test_mod.bat`
   - **Terminal (All Platforms):**
     ```bash
     python test_mod.py
     ```

### 💻 Example Workflow
```text
--- Modrinth Test Mod İndiricisi ---
Aratmak istediğiniz mod adı (Örn: Sodium, JEI, Lithium): Sodium
Minecraft Sürümü (Örn: 1.20.1, 1.21): 1.21
Loader / Mod Yükleyici (fabric, forge, neoforge): fabric

[1/3] 'Sodium' Modrinth üzerinde aranıyor...

Bulunan Sonuçlar:
[1] Sodium (The fastest and most compatible rendering optimization mod...)
...

İndirmek istediğiniz modun numarasını girin (İptal için 0): 1
[2/3] Uyumlu sürüm dosyası sorgulanıyor...
[3/3] İndiriliyor: sodium-fabric-...jar...
```
Downloaded `.jar` files are saved under `./test_mods/`.

---

<a name="türkçe"></a>
## 🇹🇷 Türkçe

**Modrinth v2 API** kullanarak Minecraft modlarını mod adı, oyun sürümü ve mod yükleyici (`fabric`, `forge`, `neoforge`) kriterlerine göre arayan ve uyumlu en güncel `.jar` dosyasını otomatik indiren hafif bir Python komut satırı (CLI) aracıdır.

### ✨ Özellikler
- **Sürüm ve Loader Filtreleme:** Seçtiğiniz Minecraft sürümü ve mod yükleyicisi (`fabric`, `forge`, `neoforge`) ile tam uyumlu modları arar.
- **Etkileşimli Seçim:** En uygun ilk 5 sonucu kısa açıklamalarıyla listeler; numara girerek istediğinizi indirebilir veya `0` ile iptal edebilirsiniz.
- **Otomatik Güncel Dosya İndirme:** Seçilen modun uyumlu en son sürümünü API üzerinden sorgular ve `.jar` dosyasını indirir.
- **Otomatik Klasörleme:** İndirilen modları çalıştırıldığı dizindeki `./test_mods` klasörüne kaydeder.
- **Tek Tıkla Başlatma (Windows):** Windows kullanıcıları için `çalıştır test_mod.bat` kısayol başlatıcısını içerir.

### 📁 Proje Yapısı
```text
.
├── test_mod.py               # Ana Python betiği
└── çalıştır test_mod.bat     # Windows başlatıcı (.bat) dosyası
```

### 📋 Gereksinimler
- **Python 3**
- **`requests`** kütüphanesi

### 🚀 Kurulum ve Kullanım

1. Dosyaları indirin veya repoyu klonlayın:
   ```bash
   git clone https://github.com/Alpsid/modrinth-mod-downloader.git
   cd modrinth-mod-downloader
   ```
2. Gerekli kütüphaneyi yükleyin:
   ```bash
   pip install requests
   ```
3. Uygulamayı başlatın:
   - **Windows (Hızlı Başlatma):** `çalıştır test_mod.bat` dosyasına çift tıklayın.
   - **Terminal (Tüm Sistemler):**
     ```bash
     python test_mod.py
     ```

### 💻 Örnek Kullanım
```text
--- Modrinth Test Mod İndiricisi ---
Aratmak istediğiniz mod adı (Örn: Sodium, JEI, Lithium): Sodium
Minecraft Sürümü (Örn: 1.20.1, 1.21): 1.21
Loader / Mod Yükleyici (fabric, forge, neoforge): fabric

[1/3] 'Sodium' Modrinth üzerinde aranıyor...

Bulunan Sonuçlar:
[1] Sodium (The fastest and most compatible rendering optimization mod...)
...

İndirmek istediğiniz modun numarasını girin (İptal için 0): 1
[2/3] Uyumlu sürüm dosyası sorgulanıyor...
[3/3] İndiriliyor: sodium-fabric-...jar...
```
İndirilen `.jar` dosyaları `./test_mods/` klasörüne kaydedilir.

---

## 📄 License / Lisans
MIT License
