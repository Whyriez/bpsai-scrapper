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
├── scraper_bps.py
├── requirements.txt
├── README.md
└── venv/              # (tidak di-commit ke git)
