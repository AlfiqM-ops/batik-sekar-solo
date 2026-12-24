# Batik Sekar Solo - Kelompok B7

## Anggota dan tugas
- A1:
- A2:
- A3:
- A4:

## Cara menjalankan (terminal VS Code, Windows)
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

Buka http://127.0.0.1:8000/ . Kategori awal dibuat otomatis oleh migrate.

## Struktur
config (pengaturan), core (Landing, About), berita (CRUD), accounts (auth)

## Alur aplikasi (MVT)
URL -> View -> Model -> Template

## Penggunaan AI
Kode awal dibuat dengan bantuan AI. Perubahan oleh kelompok:
