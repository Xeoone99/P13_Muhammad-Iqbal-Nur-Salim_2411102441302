# P13: SIMULASI SISTEM KASIR (Point-of-Sale)

## Tugas Praktikum Pemrograman Berorientasi Objek (PBO)

---

### 👤 Data Diri Mahasiswa

| Kategori | Detail |
| :--- | :--- |
| **Nama** | Muhammad Iqbal Nur Salim |
| **NIM** | 2411102441302 |
| **Kelas** | P13 |
| **URL Repo** | https://github.com/Xeone99/P13_Muhammad-Iqbal-Nur-Salim-2411102441302 |

### 🎯 Tujuan Proyek dan Challenge

Tujuan utama proyek ini adalah mengimplementasikan dan mendemonstrasikan prinsip-prinsip **SOLID**, khususnya **Dependency Inversion Principle (DIP)** dan **Open-Closed Principle (OCP)** dalam simulasi aplikasi kasir.

**Challenge OCP/DIP:**
* Menambahkan metode pembayaran baru, yaitu `DebitCardPayment`, yang mengimplementasikan interface `IPaymentProcessor`.
* Pembuktian bahwa kode pada kelas inti `PosApp` **tidak diubah** sama sekali meskipun fungsionalitas pembayaran diperluas.

### 🧱 Struktur Proyek dan Prinsip PBO

Proyek ini disusun dalam empat lapisan utama sesuai dengan prinsip **Single Responsibility Principle (SRP)**:

| File | Tanggung Jawab Utama | Konsep PBO |
| :--- | :--- | :--- |
| `models.py` | Definisi struktur data (`Product`, `CartItem`). | **Encapsulation** (menggunakan dataclass) |
| `repositories.py` | Mengelola akses data produk (simulasi database). | Lapisan Abstraksi Data |
| `services.py` | Logika bisnis utama (keranjang belanja) dan abstraksi pembayaran (`IPaymentProcessor`, `DebitCardPayment`). | **Interface/Abstraction** |
| `main_app.py` | Mengoordinasikan *flow* aplikasi (Orchestrator) dan menerapkan **Dependency Injection (DI)**. | **DIP & OCP** |

### 🛠️ Cara Menjalankan Aplikasi

Aplikasi ini dijalankan melalui Terminal atau Command Prompt (CLI).

1.  **Navigasi:** Buka Terminal/CMD dan arahkan ke folder proyek ini.
2.  **Jalankan Program:** Gunakan interpreter Python untuk menjalankan file utama:
    ```bash
    python main_app.py
    ```
3.  **Interaksi:** Ikuti instruksi menu:
    * **1. Tampilkan Produk:** Melihat daftar produk yang tersedia.
    * **2. Tambah ke keranjang:** Menambahkan produk ke keranjang.
    * **3. Checkout:** Memproses pembayaran menggunakan metode **`DebitCardPayment`** yang di-*inject*.

### 🔑 Pembuktian Challenge (DIP & OCP)

Implementasi `DebitCardPayment` membuktikan keberhasilan DI:

1.  **DIP:** Kelas `PosApp` menerima *dependency* `payment_processor` yang bertipe `IPaymentProcessor` di *constructor*nya. Ini berarti `PosApp` bergantung pada abstraksi.
2.  **OCP:** Fungsionalitas pembayaran berhasil diperluas dengan menambahkan `DebitCardPayment` **tanpa melakukan modifikasi sedikit pun** pada kode kelas `PosApp`.

---
