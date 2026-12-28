# Batik Sekar Solo — Kelompok B7

Website informasi Batik Sekar Solo berbasis Django dan SQLite. Pengunjung dapat
membaca berita, mencari judul, dan memfilter kategori. Pengguna yang sudah masuk
dapat menulis berita, sedangkan penulis atau staff dapat mengubah dan menghapusnya.

## Anggota dan pembagian tugas

| Anggota | Tugas |
| --- | --- |
| Alfiq Moreno (ketua) | Kerangka Django, akun, repository, dan penggabungan pull request |
| Arvin Hendy Prakosa (Teman 1) | Navbar, beranda, tentang, tampilan batik, dan notifikasi |
| Diaz Rivandy Putra Ardiansyah (Teman 2) | Model, admin, daftar/detail berita, pencarian, filter, dan berita terbaru |
| Aska Hanif Prasetya (Teman 3) | Tambah, ubah, hapus berita, hak akses, README, dan pengujian CRUD |

## Cara menjalankan proyek

Pastikan Python 3.10 atau lebih baru dan Git terpasang. Pada terminal PowerShell:

```powershell
git clone https://github.com/AlfiqM-ops/batik-sekar-solo.git
cd batik-sekar-solo
python -m venv venv
venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Jika PowerShell memblokir aktivasi, jalankan
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` sebelum aktivasi.
Di macOS/Linux gunakan `source venv/bin/activate`.

Buka http://127.0.0.1:8000/. Kategori awal tersedia setelah migrasi.
Untuk membuat akun admin, jalankan `python manage.py createsuperuser`.

## Halaman dan akses

| URL | Fungsi | Hak akses |
| --- | --- | --- |
| `/` | Beranda | Semua pengunjung |
| `/about/` | Tentang | Semua pengunjung |
| `/akun/daftar/` | Registrasi | Pengunjung |
| `/akun/login/` | Login | Pengunjung |
| `/berita/` | Daftar, pencarian, dan filter berita | Semua pengunjung |
| `/berita/<id>/` | Detail berita | Semua pengunjung |
| `/berita/tambah/` | Menambahkan berita | Pengguna yang login |
| `/berita/<id>/ubah/` | Mengubah berita | Penulis atau staff |
| `/berita/<id>/hapus/` | Konfirmasi dan hapus berita | Penulis atau staff |
| `/admin/` | Admin Django | Staff berizin |

Pengunjung yang mengakses CRUD tanpa login diarahkan ke halaman login.
Pengguna biasa yang bukan penulis akan menerima respons 403 jika mencoba
mengakses URL ubah/hapus, termasuk melalui permintaan POST. Penulis berita
ditetapkan otomatis dari akun yang login dan tidak dapat dipilih melalui form.

## Alur URL – View – Model – Template

1. URL pada `berita/urls.py` memetakan permintaan ke class-based view.
2. View pada `berita/views.py` memeriksa hak akses dan menjalankan operasi CRUD.
3. Model `Berita` dan `Kategori` di `berita/models.py` mengelola data dari SQLite.
4. `BeritaForm` memvalidasi input judul, kategori, dan isi. Template di
   `templates/berita/` menampilkan daftar, detail, form, atau konfirmasi hapus.
5. Setelah berhasil, view kembali ke daftar berita dan menampilkan notifikasi.

## Pengujian

```powershell
python manage.py check
python manage.py test
```

Uji manual: daftar dua akun, tambah berita dengan akun pertama, ubah berita,
lalu coba mengubah/menghapus berita tersebut dengan akun kedua melalui URL
langsung. Pastikan akses ditolak. Login kembali sebagai penulis dan hapus
berita melalui halaman konfirmasi. Staff juga dapat mengelola berita.

## Penggunaan AI

AI digunakan sebagai pendamping Teman 3 untuk menyusun kode CRUD, mengecek
hak akses, menyusun pengujian otomatis, dan merapikan dokumentasi README.
Kode perlu dipahami oleh anggota kelompok sebelum presentasi.

## Catatan

Konfigurasi saat ini ditujukan untuk pengembangan lokal. Sebelum deployment,
atur SECRET_KEY melalui environment variable, nonaktifkan DEBUG, dan
konfigurasi ALLOWED_HOSTS dengan benar.
