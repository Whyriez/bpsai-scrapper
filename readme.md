# 📰 BPS Gorontalo Press Release Scraper

Script Python untuk melakukan **web scraping berita Press Release BPS Gorontalo** secara otomatis menggunakan **Selenium + BeautifulSoup**, kemudian menyimpan hasilnya ke dalam file **CSV**.

Project ini dirancang untuk menangani:
- Pagination otomatis
- Website dengan konten dinamis (JavaScript)
- Penghindaran duplikasi data
- Output data yang siap diolah lebih lanjut atau diimpor ke database

---

## 🚀 Fitur Utama

- 🔄 Scraping multi-halaman (pagination otomatis)
- 🤖 Selenium dengan anti-detection dasar
- 🧹 Pembersihan & deduplikasi data
- 📁 Output CSV dengan encoding UTF-8
- 📊 Log progress scraping yang jelas
- 🛑 Safe stop (Ctrl + C)

---

## 🛠️ Teknologi yang Digunakan

- **Python 3.9+**
- **Selenium**
- **BeautifulSoup (bs4)**
- **Pandas**
- **WebDriver Manager (ChromeDriver)**

---

## 📁 Struktur Project

```text
.
├── scrape_bps.py
├── requirements.txt
├── README.md
└── venv/              # (tidak di-commit ke git)

```

## ▶️ Cara Menjalankan (Running)

Ikuti langkah-langkah berikut untuk menjalankan script scraping:

### 1️⃣ Pastikan Python Terpasang
Cek versi Python:

```text
python --version
```

### 1️⃣ Pastikan Python Terpasang
Di root project:

```text
python -m venv venv
```

Aktifkan virtual environment:
## Windows
```text
venv\Scripts\activate
```

3️⃣ Install Dependency

Setelah venv aktif:
```text
pip install -r requirements.txt
```

4️⃣ Jalankan Script

Masih di dalam virtual environment:
```text
python scrape_bps.py
```

5️⃣ Hasil Output

Setelah proses selesai, file CSV akan otomatis dibuat dengan format:
hasil_scraping_bps_gorontalo_<timestamp>.csv

File ini berisi kolom:
- Tanggal Rilis
- Judul Berita
- Ringkasan
- Link