# Simpadu — Portal Akademik Mahasiswa (Flutter)

Aplikasi mobile portal akademik untuk mahasiswa: lihat jadwal & kelas, KRS, KHS,
presensi lewat scan QR, dan profil. Dibuat dengan Flutter, terhubung ke REST API
akademik (backend terpisah).

> Proyek akademik (Project Based Learning) — aplikasi mobile + admin panel.
> Aplikasi admin-nya ada di repo [pbl-admin-kelompok-3](../pbl-admin-kelompok-3).

![Flutter](https://img.shields.io/badge/Flutter-3.x-02569B?logo=flutter&logoColor=white)
![Dart](https://img.shields.io/badge/Dart-3.x-0175C2?logo=dart&logoColor=white)
![Platform](https://img.shields.io/badge/platform-Android%20%7C%20iOS%20%7C%20Web-lightgrey)

## Fitur

| Fitur | Keterangan |
|---|---|
| Beranda | Ringkasan jadwal hari ini dan status presensi |
| Kelas & Materi | Daftar mata kuliah, sesi pertemuan, materi (PDF/DOCX) |
| Presensi QR | Scan QR dari dosen untuk mencatat kehadiran |
| Jadwal | Jadwal kuliah per hari |
| KRS | Kartu rencana studi |
| KHS | Kartu hasil studi |
| Notifikasi | Pengumuman akademik |
| Profil | Data mahasiswa + edit profil, sesi login tersimpan |

## Stack

- **Flutter / Dart** — UI deklaratif, Material 3
- **Provider** — state management (`lib/providers/student_provider.dart`)
- **http** — konsumsi REST API (`lib/services/api_services.dart`)
- **flutter_dotenv** — konfigurasi base URL per environment
- **shared_preferences** — cache sesi & data lokal
- **mobile_scanner** — pembacaan QR untuk presensi

## Struktur

```
lib/
├── main.dart                  # entry point, theme, provider
├── models/                    # StudentProfile, KelasKuliah, SesiKuliah, Materi
├── providers/                 # state + cache
├── services/                  # lapisan HTTP ke API akademik
└── screens/                   # 10 layar (home, kelas, krs, khs, presensi, dst)
```

## Menjalankan

```bash
flutter pub get
cp .env.example .env        # opsional, lihat catatan di bawah
flutter run
```

Tanpa `.env`, aplikasi memakai base URL default di
`lib/services/api_services.dart`. Isi `.env` kalau mau menunjuk server lain:

```
API_KELOMPOK_3=http://127.0.0.1:8874
```

### Demo tanpa server kampus

Backend proyek ini milik kelas dan tidak publik. Untuk demo lokal, jalankan mock
API dari folder [`tools/`](../../tools):

```bash
python ..\..\tools\mock_api.py   # http://127.0.0.1:8874
flutter run -d chrome
```

Lalu set `API_KELOMPOK_3=http://127.0.0.1:8874` di `.env`.

## Catatan teknis

- Semua request melewati satu `ApiService`, jadi endpoint bisa diganti tanpa
  menyentuh UI.
- Error jaringan ditangani per-endpoint dengan pesan yang bisa dibaca pengguna.
- `flutter analyze` bersih dari error (hanya info deprecation bawaan SDK).

## Lisensi

Proyek akademik, dipublikasikan sebagai portofolio. Bebas dibaca dan dipelajari.
