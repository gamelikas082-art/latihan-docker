# Latihan Docker

Proyek ini menjalankan aplikasi web Python Flask, PostgreSQL 16, dan Mailpit menggunakan Docker Compose.

## Cara Menjalankan Proyek

1. **Pastikan Docker dan Docker Compose sudah terpasang** di komputer.
2. **Salin konfigurasi lingkungan:**
   ```bash
   cp .env.example .env
   ```
3. **Buka file `.env`** dan sesuaikan password database:
   ```bash
   nano .env
   ```
4. **Jalankan seluruh layanan:**
   ```bash
   docker compose up -d --build
   ```
5. **Periksa layanan dan akses aplikasi:**
   ```bash
   docker compose ps
   curl http://localhost:5000/health
   curl http://localhost:5000/
   ```

## Mengakses Layanan

- Aplikasi web: `http://localhost:5000`
- Mailpit: `http://localhost:8025`
- PostgreSQL: hanya dapat diakses melalui jaringan internal Docker.

## Menghentikan Proyek

```bash
docker compose down
```
