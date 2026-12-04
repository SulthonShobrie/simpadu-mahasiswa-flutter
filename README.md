# Simpadu — Portal Akademik Mahasiswa (Flutter)

Aplikasi mobile portal akademik untuk mahasiswa: lihat jadwal & kelas, KRS, KHS,
presensi lewat scan QR, dan profil. Dibuat dengan Flutter dan REST API — data
demonya dilayani mock lokal karena server aslinya sudah tidak aktif.

> Proyek akademik (Project Based Learning) — aplikasi mobile + admin panel.
> Aplikasi admin-nya ada di repo [simpadu-admin-flutter](https://github.com/SulthonShobrie/simpadu-admin-flutter).

![Flutter](https://img.shields.io/badge/Flutter-3.x-02569B?logo=flutter&logoColor=white)
![Dart](https://img.shields.io/badge/Dart-3.x-0175C2?logo=dart&logoColor=white)
![Platform](https://img.shields.io/badge/platform-Android%20%7C%20iOS%20%7C%20Web-lightgrey)

<p align="center">
  <img src="docs/screenshots/01-beranda.png" width="215">
  <img src="docs/screenshots/02-jadwal.png" width="215">
  <img src="docs/screenshots/03-kelas.png" width="215">
  <img src="docs/screenshots/04-akun.png" width="215">
</p>

**[Download APK v0.1.0](https://github.com/SulthonShobrie/simpadu-mahasiswa-flutter/releases/download/v0.1.0/simpadu-v0.1.0.apk)** ·
tanpa server pun aplikasi tetap jalan memakai data contoh bawaan.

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

Aplikasi default mengarah ke mock API `http://127.0.0.1:8874`, jadi jalankan
mock-nya dulu:

```bash
python tools\mock_api.py   # terminal 1
flutter pub get && flutter run -d chrome   # terminal 2
```

Mock-nya ada di `tools/mock_api.py` — data contoh untuk semua endpoint: profil,
kelas, presensi QR.

Kalau mau menunjuk server lain, salin `.env.example` jadi `.env` lalu isi
`API_KELOMPOK_3`.

## Catatan teknis

- Semua request melewati satu `ApiService`, jadi endpoint bisa diganti tanpa
  menyentuh UI.
- Kalau API tidak bisa dihubungi, aplikasi jatuh ke **mode demo**: data contoh
  dari `assets/demo/*.json` (`StudentProvider.isDemo`). Ini yang membuat APK
  tetap bisa dicoba di HP tanpa server.
- Error jaringan ditangani per-endpoint dengan pesan yang bisa dibaca pengguna.
- `flutter analyze` bersih dari error (hanya info deprecation bawaan SDK).

## Lisensi

MIT — lihat [LICENSE](LICENSE). Proyek akademik, dipublikasikan sebagai portofolio.
