# Final Project - UI Automation Test (Automation Exercise)

> **Author / Pembuat:** Kholifah Dwi Annurrahma (`krhmaa`)  
> **Repository:** `final_project_ui`  
> **Target Website:** [https://www.automationexercise.com/](https://www.automationexercise.com/)

UI Automation Testing untuk website **Automation Exercise** menggunakan **Pytest**, **Playwright**, dan **Allure Report** dengan implementasi design pattern **Page Object Model (POM)** dan **Pytest Fixtures**.

---

## 📋 Fitur & Skenario Pengujian

### 1. Fitur Login (`tests/test_login.py`)
| Tipe | Skenario | Deskripsi |
| :--- | :--- | :--- |
| **Positive** | `test_login_successful_with_valid_credentials` | Login dengan email dan password valid, validasi teks *"Logged in as &lt;username&gt;"*. |
| **Negative** | `test_login_failed_with_invalid_password` | Login dengan email valid dan password salah, validasi pesan error *"Your email or password is incorrect!"*. |
| **Negative** | `test_login_failed_with_unregistered_email` | Login dengan email yang belum pernah terdaftar. |
| **Negative** | `test_login_failed_with_empty_fields` | Klik login tanpa mengisi email dan password. |

### 2. Fitur Search (`tests/test_search.py`)
| Tipe | Skenario | Deskripsi |
| :--- | :--- | :--- |
| **Positive** | `test_search_existing_product_positive` | Mencari produk dengan kata kunci valid (*"Dress"*), validasi judul *"Searched Products"* dan daftar produk yang sesuai. |
| **Negative** | `test_search_non_existent_product_negative` | Mencari produk dengan kata kunci tidak ada (*"NonExistentProductKeywordXYZ999"*), validasi 0 produk ditemukan. |

### 3. Fitur Logout (`tests/test_logout.py`)
| Tipe | Skenario | Deskripsi |
| :--- | :--- | :--- |
| **Positive** | `test_logout_successful_positive` | Pengguna yang sedang login menekan tombol Logout, validasi diarahkan kembali ke `/login` dan form login muncul. |
| **Negative** | `test_unauthenticated_user_logout_button_not_visible_negative` | Memastikan tombol logout tidak tersedia bagi pengguna guest/belum login. |

---

## 📁 Struktur Proyek (Page Object Model)

```text
final_project_ui/
├── config/
│   └── config.py             # URL dasar & timeout
├── data/
│   └── user_data.py          # Test data (kredensial valid, invalid, search keyword)
├── locators/
│   ├── home_locators.py      # Selector elemen Home & Navbar
│   ├── login_locators.py     # Selector elemen Form Login & Signup
│   └── products_locators.py  # Selector elemen Pencarian & Daftar Produk
├── pages/
│   ├── base_page.py          # Class induk halaman
│   ├── home_page.py          # Page Object Halaman Utama
│   ├── login_page.py         # Page Object Halaman Login
│   └── products_page.py      # Page Object Halaman Produk
├── tests/
│   ├── test_login.py         # Test suite Login (Positive & Negative)
│   ├── test_search.py        # Test suite Search (Positive & Negative)
│   └── test_logout.py        # Test suite Logout (Positive & Negative)
├── conftest.py               # Fixture browser Playwright & hook screenshot Allure
├── pytest.ini                # Konfigurasi runner Pytest & Allure
├── requirements.txt          # Dependensi Python
└── README.md                 # Dokumentasi proyek
```

---

## 🚀 Panduan Menjalankan

### 1. Instalasi Dependensi
```bash
pip install -r requirements.txt
playwright install chromium
```

### 2. Menjalankan Pengujian
```bash
# Menjalankan seluruh pengujian UI
pytest

# Menjalankan hanya fitur login
pytest tests/test_login.py

# Menjalankan hanya fitur search
pytest tests/test_search.py

# Menjalankan hanya fitur logout
pytest tests/test_logout.py

# Menjalankan dengan browser terbuka (Headed mode)
# PowerShell:
$env:HEADLESS="false"; pytest -v
```

### 3. Menampilkan Allure Report
```bash
allure serve allure-results
```
Atau generate laporan HTML statis:
```bash
allure generate allure-results --clean -o allure-report
allure open allure-report
```
