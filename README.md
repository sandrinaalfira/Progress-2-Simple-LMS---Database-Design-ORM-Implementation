# Simple LMS - Django Docker

Tugas inisialisasi project Django menggunakan Docker dan PostgreSQL.

## Cara Menjalankan Project
1. Pastikan Docker Desktop sudah aktif.
2. Clone repository ini (https://github.com/sandrinaalfira/rogress-1-Simple-LMS.git).
3. Salin `.env.example` menjadi `.env` dan sesuaikan kredensialnya.
4. Jalankan perintah: `docker-compose up --build`
5. Jalankan migrasi database: `docker-compose exec web python manage.py migrate`
6. Load data awal (fixtures) untuk melihat optimasi query: `docker-compose exec web python manage.py loaddata initial_data.json`


## Environment Variables
- `DB_NAME`: Nama database PostgreSQL
- `DB_USER`: Username database
- `DB_PASSWORD`: Password database
- `DB_HOST`: Nama host database 
- `DB_PORT`: Port PostgreSQL (default: 5432).
- `DEBUG`: Mode pengembangan (set `True` untuk melihat error log)
- `SECRET_KEY`: Django Secret Key

## Screenshot Django Welcome Page
Aplikasi dapat diakses melalui browser di alamat [http://localhost:8000](http://localhost:8000).

![Django Welcome Page](Django-welcome-page.png)


## 📊 Query Optimization Analysis
![Query Optimization Demo](Query-Optimization-Demo.png)

## 🛠️ Lms Django Admin 
![List Display, Search & Filter](/lms-admin.png)