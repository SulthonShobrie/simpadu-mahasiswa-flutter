"""Mock API Simpadu - biar aplikasi bisa didemokan tanpa server kampus.

Jalankan:  python mock_api.py            (port 8874, sesuai baseUrl default aplikasi)
Lalu di app: flutter run -d chrome  atau  flutter run -d <emulator>

Endpoint:
  GET  /api/mahasiswa/profile
  GET  /api/mahasiswa/kelas
  POST /api/mahasiswa/presensi
  POST /api/auth/login
  GET  /api/mahasiswa
  GET  /api/prodi
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8874

PROFILE = {"nama": "Sulthon Shobrie", "nim": "030324045", "prodi": "Teknik Informatika"}

KELAS = [
    {
        "kode": "TIF-301",
        "nama_mata_kuliah": "Pemrograman Mobile",
        "sks": 3,
        "dosen_pengampu": "Dr. Ahmad Fauzi",
        "sesi_list": [
            {
                "pertemuan_ke": 1,
                "tanggal": "2026-09-04",
                "topik": "Pengenalan Flutter",
                "is_hadir": True,
                "daftar_materi": [
                    {"judul": "Slide 01 - Pengenalan", "tipe_file": "PDF", "ukuran": "1.2 MB"}
                ],
            },
            {
                "pertemuan_ke": 2,
                "tanggal": "2026-09-11",
                "topik": "Widget & Layout",
                "is_hadir": True,
                "daftar_materi": [
                    {"judul": "Slide 02 - Widget", "tipe_file": "PDF", "ukuran": "980 KB"}
                ],
            },
            {
                "pertemuan_ke": 3,
                "tanggal": "2026-09-18",
                "topik": "State Management",
                "is_hadir": False,
                "daftar_materi": [],
            },
        ],
        "teman_sekelas": ["Ayu Lestari", "Bagas Prakoso", "Citra Dewi"],
    },
    {
        "kode": "TIF-302",
        "nama_mata_kuliah": "Basis Data Lanjut",
        "sks": 2,
        "dosen_pengampu": "Rina Kartika, M.Kom",
        "sesi_list": [
            {
                "pertemuan_ke": 1,
                "tanggal": "2026-09-05",
                "topik": "Normalisasi",
                "is_hadir": True,
                "daftar_materi": [
                    {"judul": "Latihan Normalisasi", "tipe_file": "DOCX", "ukuran": "340 KB"}
                ],
            }
        ],
        "teman_sekelas": ["Ayu Lestari", "Dimas Saputra"],
    },
    {
        "kode": "TIF-303",
        "nama_mata_kuliah": "Struktur Data",
        "sks": 3,
        "dosen_pengampu": "Ir. Budi Santoso",
        "sesi_list": [],
        "teman_sekelas": ["Citra Dewi", "Dimas Saputra"],
    },
]

MAHASISWA = [
    {
        "id_mahasiswa": "1",
        "nim": "030324045",
        "nama_mahasiswa": "Sulthon Shobrie",
        "prodi_id": "1",
        "tahunakademik_id": "2024",
        "status": "Aktif",
        "biodata": {
            "jenis_kelamin": "Laki-laki",
            "tempat_lahir": "Banjarmasin",
            "tanggal_lahir": "2005-04-12",
            "agama": "Islam",
            "no_hp": "0812xxxxxxx",
            "email_pribadi": "sulthon@example.com",
        },
        "alamat": {
            "alamat_domisili": "Jl. Contoh No. 1",
            "rt_domisili": "001",
            "rw_domisili": "002",
            "kelurahan_domisili": "Sekumpul",
            "kode_pos_domisili": "70611",
        },
        "orang_tua_wali": [
            {
                "jenis_peran": "Ayah",
                "nama_lengkap": "Bapak Contoh",
                "pekerjaan": "Wiraswasta",
                "no_telepon": "0813xxxxxxx",
            }
        ],
    },
    {
        "id_mahasiswa": "2",
        "nim": "030324046",
        "nama_mahasiswa": "Ayu Lestari",
        "prodi_id": "1",
        "tahunakademik_id": "2024",
        "status": "Aktif",
        "orang_tua_wali": [],
    },
]

PRODI = [
    {"prodi_id": "1", "nama_prodi": "Teknik Informatika"},
    {"prodi_id": "2", "nama_prodi": "Sistem Informasi"},
]


class Handler(BaseHTTPRequestHandler):
    def _send(self, payload, code=200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        # App dijalankan di web/emulator -> perlu CORS
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Access-Control-Allow-Methods", "GET,POST,OPTIONS")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self._send({})

    def do_GET(self):
        path = self.path.split("?")[0]
        routes = {
            "/api/mahasiswa/profile": PROFILE,
            "/api/mahasiswa/kelas": KELAS,
            "/api/mahasiswa": MAHASISWA,
            "/api/prodi": PRODI,
        }
        if path in routes:
            return self._send(routes[path])
        self._send({"message": "not found", "path": path}, 404)

    def do_POST(self):
        path = self.path.split("?")[0]
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length).decode("utf-8") if length else "{}"
        try:
            data = json.loads(raw or "{}")
        except json.JSONDecodeError:
            data = {}

        if path == "/api/mahasiswa/presensi":
            ok = bool(data.get("qr_code_token"))
            return self._send({"status": ok, "message": "Presensi diterima" if ok else "QR tidak valid"})
        if path == "/api/auth/login":
            return self._send(
                {
                    "token": "mock-token-123",
                    "id": "1",
                    "nama": "Admin Simpadu",
                    "email": data.get("email", "admin@example.com"),
                }
            )
        self._send({"message": "not found", "path": path}, 404)

    def log_message(self, fmt, *args):
        print("[mock] " + fmt % args)


if __name__ == "__main__":
    print(f"Mock API jalan di http://127.0.0.1:{PORT}")
    HTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
