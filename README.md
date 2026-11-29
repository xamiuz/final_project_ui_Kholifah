# Final Project - UI Automation Test (Automation Exercise)

> **Penulis:** Kholifah Dwi Annurrahma  
> **Repository:** `final_project_ui_Kholifah`  
> **Target Website:** [https://www.automationexercise.com/](https://www.automationexercise.com/)

Proyek automation testing untuk website **Automation Exercise** menggunakan **Pytest**, **Playwright**, dan **Allure Report**. Pengujian dibangun dengan konsep **Page Object Model (POM)** dan **Pytest Fixtures** agar struktur kode rapi, mudah dibaca, serta gampang dikembangkan ke depannya.

---

## Fitur dan Skenario Pengujian

### 1. Fitur Login (`tests/test_login.py`)
| Tipe | Skenario | Keterangan |
| :--- | :--- | :--- |
| **Positive** | `test_login_successful_with_valid_credentials` | Login dengan email dan password valid, lalu memverifikasi teks *"Logged in as &lt;username&gt;"*. |
| **Negative** | `test_login_failed_with_invalid_password` | Login memakai email valid tapi password keliru, lalu mengecek pesan error *"Your email or password is incorrect!"*. |
| **Negative** | `test_login_failed_with_unregistered_email` | Mencoba login memakai email yang belum terdaftar di sistem. |
| **Negative** | `test_login_failed_with_empty_fields` | Menekan tombol login saat kolom email dan password masih kosong. |

### 2. Fitur Pencarian Produk (`tests/test_search.py`)
| Tipe | Skenario | Keterangan |
| :--- | :--- | :--- |
| **Positive** | `test_search_existing_product_positive` | Mencari produk dengan kata kunci yang ada (*"Dress"*), lalu memvalidasi judul *"Searched Products"* dan daftar produk yang muncul. |
| **Negative** | `test_search_non_existent_product_negative` | Mencari produk dengan kata kunci acak yang tidak tersedia, lalu memastikan tidak ada produk yang tampil (0 item). |

### 3. Fitur Logout (`tests/test_logout.py`)
| Tipe | Skenario | Keterangan |
| :--- | :--- | :--- |
| **Positive** | `test_logout_successful_positive` | Pengguna yang sudah login menekan tombol Logout, lalu diverifikasi bahwa halaman berpindah ke `/login` dan form login kembali terlihat. |
| **Negative** | `test_unauthenticated_user_logout_button_not_visible_negative` | Memastikan tombol logout tidak muncul sama sekali untuk pengunjung yang belum melakukan login. |

---

## Struktur Folder Proyek

```text
final_project_ui/
├── config/
│   └── config.py             # Pengaturan URL dasar dan timeout
├── data/
│   └── user_data.py          # Data uji (kredensial login, keyword pencarian)
├── locators/
│   ├── home_locators.py      # Selector elemen navigasi dan header
│   ├── login_locators.py     # Selector form login dan registrasi
│   └── products_locators.py  # Selector input pencarian dan daftar produk
├── pages/
│   ├── base_page.py          # Class dasar berisi fungsi umum Playwright
│   ├── home_page.py          # Interaksi halaman utama
│   ├── login_page.py         # Interaksi halaman login
│   └── products_page.py      # Interaksi halaman pencarian produk
├── tests/
│   ├── test_login.py         # Test suite login (skenario positif dan negatif)
│   ├── test_search.py        # Test suite pencarian (skenario positif dan negatif)
│   └── test_logout.py        # Test suite logout (skenario positif dan negatif)
├── conftest.py               # Fixture browser Playwright dan tangkapan layar otomatis jika gagal
├── pytest.ini                # Konfigurasi eksekusi Pytest dan path Allure
├── requirements.txt          # Daftar package Python yang dibutuhkan
└── README.md                 # Dokumentasi pengujian
```

---

## Cara Menjalankan Pengujian

### 1. Persiapan dan Instalasi Dependensi
Pastikan Python 3.10 atau versi di atasnya sudah terpasang di komputer. Buka terminal pada folder proyek ini, lalu pasang dependensi:
```bash
pip install -r requirements.txt
playwright install chromium
```

### 2. Menjalankan Test
Jalankan perintah berikut di terminal:

```bash
# Menjalankan seluruh pengujian (mode headless)
pytest

# Menjalankan pengujian per fitur
pytest tests/test_login.py
pytest tests/test_search.py
pytest tests/test_logout.py

# Menjalankan dengan tampilan browser (headed mode)
# PowerShell:
$env:HEADLESS="false"; pytest -v
```

### 3. Menampilkan Laporan Allure
Setelah pengujian selesai, buka laporan interaktif Allure dengan perintah:
```bash
allure serve allure-results
```
Atau cukup klik dua kali file `serve_report.bat` jika menggunakan Windows.
