# Website SMA Muhammadiyah PK Kottabarat Surakarta

Tugas 2 Pemrograman Web berbasis Framework. **Bukan website resmi sekolah.**

## Anggota

| Nama | NIM |
|---|---|
| Mohammad Dawid Hafizal | L200240235 |
| Nayla Putri Anjani Mahardani | L200240236 |

## Kontribusi

| Anggota | Bagian yang dikerjakan |
|---|---|
| Mohammad Dawid Hafizal | backend dan sebagian frontend |
| Nayla Putri Anjani Mahardani | frontend |

## Objek

- Nama: SMA Muhammadiyah Program Khusus Kottabarat Surakarta
- Jenis: AUM pendidikan
- Wilayah: Surakarta
- Organisasi induk: [isi setelah dikonfirmasi]
- Pengurus pemberi izin: [nama dan jabatan] (izin sudah diberikan)

## Sumber data

| Data | Sumber | Tanggal diambil |
|---|---|---|
| Nama, kontak, program, kepala sekolah, akreditasi, peringkat | https://smamuhpksolo.sch.id/ | 22 Desember 2026 |
| Visi dan misi | https://smamuhpksolo.sch.id/about/ (salinan per 14 Oktober 2026) | 22 Desember 2026 |

Belum tersedia: sejarah, alamat, periode jabatan, berita, agenda, dan gambar.

## Kode dari Tugas 1

Tidak ada.

## Arsitektur (lokal)

```mermaid
flowchart LR
  B[Browser] --> F[Next.js :3000]
  F --> A[Django REST API :8000]
  B --> A
  A --> D[(SQLite)]
  A --> M[Folder media]
```

## Menjalankan di laptop

Butuh Python 3.12+, uv, dan Node.js LTS.

Backend (perintah untuk Command Prompt Windows):

```
cd backend
echo DEBUG=True> .env
uv run python manage.py migrate
uv run python manage.py seed_data
uv run python manage.py createsuperuser
uv run python manage.py runserver
```

Frontend, di jendela lain:

```
cd frontend
echo NEXT_PUBLIC_API_URL=http://localhost:8000> .env.local
npm install
npm run dev
```

- Website: http://localhost:3000
- Dashboard pengurus: http://localhost:3000/masuk
- Admin: http://localhost:8000/admin/
- Dokumentasi API: http://localhost:8000/api/docs/

Test: `uv run python manage.py test` (di folder `backend`).

## Environment variable

Lihat `backend/.env.example` dan `frontend/.env.example`.

## Penyimpanan token

Token JWT disimpan di `sessionStorage` dan hilang saat tab ditutup. Risikonya, token bisa dicuri jika ada celah XSS. Token kedaluwarsa setelah 5 menit; pada permintaan berikutnya pengguna diarahkan ke `/masuk`.

## Belum selesai

- Docker
- Deployment (URL produksi), domain, dan tabel record DNS
- PostgreSQL dan object storage untuk produksi

## Atribusi

Logo Muhammadiyah: K. H. Siradj Dahlan, vektor oleh Hibensis, via Wikimedia Commons, lisensi CC BY-SA 4.0.

Data sekolah: [smpmuhpksolo.sch.id](https://smpmuhpksolo.sch.id/)
