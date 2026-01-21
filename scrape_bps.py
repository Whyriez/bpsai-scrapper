import time
import pandas as pd
from bs4 import BeautifulSoup

# --- Impor library yang dibutuhkan untuk Selenium ---
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException, NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains


def wait_for_data_loaded(driver, timeout=20):
    """
    Fungsi untuk menunggu data berita muncul di halaman setelah pagination
    """
    print("⏳ Menunggu data berita dimuat...")
    
    try:
        # Tunggu hingga elemen berita muncul
        WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "a.p-5"))
        )
        
        # Tunggu tambahan untuk memastikan semua data dimuat
        time.sleep(2)
        
        berita_elements = driver.find_elements(By.CSS_SELECTOR, "a.p-5")
        print(f"✅ Data berhasil dimuat! Ditemukan {len(berita_elements)} item berita.")
        return True
        
    except TimeoutException:
        print("❌ Timeout: Data tidak dimuat dalam waktu yang ditentukan.")
        return False


def click_next_page(driver):
    """
    Fungsi untuk mengklik tombol Next pagination
    """
    try:
        print("🔍 Mencari tombol Next...")
        
        # Cari tombol next berdasarkan class dan kondisi aria-disabled
        next_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "li.rc-pagination-next[aria-disabled='false']"))
        )
        
        print("✅ Tombol Next ditemukan!")
        
        # Scroll ke tombol jika diperlukan
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", next_button)
        time.sleep(1)
        
        # Coba klik dengan JavaScript jika klik biasa gagal
        try:
            next_button.click()
            print("✅ Berhasil klik tombol Next!")
        except ElementClickInterceptedException:
            print("⚠️ Klik normal gagal, mencoba dengan JavaScript...")
            driver.execute_script("arguments[0].click();", next_button)
            print("✅ Berhasil klik tombol Next dengan JavaScript!")
        
        return True
        
    except TimeoutException:
        print("❌ Tombol Next tidak ditemukan atau tidak dapat diklik (mungkin halaman terakhir)")
        return False
    except Exception as e:
        print(f"❌ Error saat mengklik Next: {e}")
        return False


def scrape_current_page(driver):
    """
    Fungsi untuk scraping data dari halaman saat ini
    """
    page_source = driver.page_source
    soup = BeautifulSoup(page_source, 'html.parser')
    
    scraped_data = []
    
    # Logika pencarian data di halaman saat ini
    container = soup.find('div', class_='grid grid-cols-1 gap-4')
    if not container:
        print("❌ Struktur kontainer tidak ditemukan.")
        return scraped_data

    semua_berita = container.find_all('a', class_='p-5')
    
    if len(semua_berita) == 0:
        print("❌ Tidak ada item berita di halaman ini.")
        return scraped_data
        
    print(f"📰 Memproses {len(semua_berita)} item berita...")

    base_url = "https://gorontalo.bps.go.id"
    for i, berita in enumerate(semua_berita, 1):
        try:
            tanggal_element = berita.find('small', class_='text-black-body')
            judul_element = berita.find('p', class_='text-main-primary')
            abstrak_element = berita.find('div', class_='Abstract_abstract__J_Qgq')
            
            tanggal = tanggal_element.get_text(strip=True) if tanggal_element else "N/A"
            judul = judul_element.get_text(strip=True) if judul_element else "N/A"
            abstrak = abstrak_element.get_text(strip=True) if abstrak_element else "N/A"
            
            link_relatif = berita.get('href')
            link_lengkap = base_url + link_relatif if link_relatif and link_relatif.startswith('/') else link_relatif

            scraped_data.append({
                'Tanggal Rilis': tanggal,
                'Judul Berita': judul,
                'Ringkasan': abstrak,
                'Link': link_lengkap
            })
            
            # Tampilkan progress
            if i <= 3:  # Tampilkan 3 item pertama sebagai contoh
                print(f"  ✅ Item {i}: {judul[:60]}...")
            elif i == len(semua_berita):
                print(f"  ✅ ... dan {len(semua_berita)-3} item lainnya")
            
        except Exception as e:
            print(f"  ❌ Error memproses item {i}: {e}")
            continue
    
    return scraped_data


def main():
    # --- Konfigurasi Selenium ---
    print("🚀 Menyiapkan browser otomatis (Selenium)...")
    chrome_options = Options()
    
    # Pengaturan untuk menghindari deteksi sebagai bot
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("--disable-extensions")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--log-level=3")
    chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
    
    # Hapus komentar di bawah jika ingin headless mode
    # chrome_options.add_argument("--headless")
    
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)

    service = ChromeService(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    # Script untuk menghindari deteksi webdriver
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

    # URL awal
    base_url = "https://gorontalo.bps.go.id/id/pressrelease"
    
    # List untuk menampung semua data
    all_scraped_data = []
    current_page = 1
    max_pages = 100   # Batasan maksimal halaman untuk keamanan

    try:
        print(f"🌐 Membuka halaman: {base_url}")
        driver.get(base_url)
        
        # Tunggu halaman pertama dimuat
        print("⏳ Menunggu halaman pertama dimuat...")
        time.sleep(5)  # Tunggu loading awal
        
        while current_page <= max_pages:
            print(f"\n{'='*60}")
            print(f"📄 SCRAPING HALAMAN {current_page}")
            print(f"{'='*60}")
            
            # Tunggu data dimuat (untuk halaman pertama dan setelah klik next)
            if not wait_for_data_loaded(driver):
                print("❌ Gagal memuat data. Menghentikan scraping.")
                break
            
            # Scrape data dari halaman saat ini
            page_data = scrape_current_page(driver)
            
            if len(page_data) == 0:
                print("❌ Tidak ada data di halaman ini. Scraping selesai.")
                break
            
            # Tambahkan data ke list utama
            all_scraped_data.extend(page_data)
            print(f"✅ Berhasil scraping {len(page_data)} item dari halaman {current_page}")
            print(f"📊 Total data terkumpul: {len(all_scraped_data)} item")
            
            # Coba klik tombol Next untuk halaman berikutnya
            print(f"\n🔄 Mencoba berpindah ke halaman {current_page + 1}...")
            if not click_next_page(driver):
                print("✅ Tidak ada halaman berikutnya. Scraping selesai.")
                break
            
            # Tunggu setelah klik next
            print("⏳ Menunggu halaman baru dimuat...")
            time.sleep(3)
            
            current_page += 1

    except KeyboardInterrupt:
        print("\n🛑 Proses dihentikan oleh user (Ctrl+C)")
    
    except Exception as e:
        print(f"\n❌ Error tidak terduga: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Selalu tutup browser
        print("\n🔒 Menutup browser...")
        driver.quit()

    # --- BAGIAN OUTPUT ---
    if all_scraped_data:
        # Hapus duplikat berdasarkan judul (jika ada)
        df = pd.DataFrame(all_scraped_data)
        df_unique = df.drop_duplicates(subset=['Judul Berita'], keep='first')
        
        # Simpan ke CSV
        nama_file = f'hasil_scraping_bps_gorontalo_{int(time.time())}.csv'
        df_unique.to_csv(nama_file, index=False, encoding='utf-8-sig')
        
        print(f"\n🎉 SCRAPING SELESAI!")
        print(f"📁 Total {len(df_unique)} data unik berhasil disimpan ke: '{nama_file}'")
        if len(df) != len(df_unique):
            print(f"📋 Duplikat dihapus: {len(df) - len(df_unique)} item")
        
        # Tampilkan ringkasan
        print(f"\n📈 RINGKASAN:")
        print(f"   • Total halaman yang di-scrape: {current_page}")
        print(f"   • Total artikel: {len(df_unique)}")
        print(f"   • File output: {nama_file}")
        
        # Tampilkan beberapa contoh data
        print(f"\n📋 CONTOH DATA (3 item pertama):")
        for i, row in df_unique.head(3).iterrows():
            print(f"\n{i+1}. 📅 {row['Tanggal Rilis']}")
            print(f"   📰 {row['Judul Berita']}")
            print(f"   📄 {row['Ringkasan'][:80]}...")
    else:
        print("\n❌ Tidak ada data yang berhasil di-scrape.")

if __name__ == "__main__":
    main()