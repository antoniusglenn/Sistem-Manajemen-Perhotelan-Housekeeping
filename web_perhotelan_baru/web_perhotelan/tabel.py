"""
tabel.py - "peta" seluruh tabel database.
Halaman daftar, tambah, edit, dan hapus dibuat otomatis dari data di sini,
jadi satu set halaman cukup untuk semua tabel.

Isi tiap tabel:
  judul       nama di menu          ikon        gambar kecil di menu
  pk          primary key           nama_baris  kolom yang tampil di dropdown
  kolom       daftar kolom: (nama_kolom, label, tipe, tambahan)

Tipe kolom menentukan bentuk input di form:
  teks / angka / tanggal / waktu / password -> tambahan = None
  pilihan -> tambahan = daftar pilihan tetap
  relasi  -> tambahan = nama tabel tujuan (foreign key, tampil sebagai dropdown)
"""

TABEL = {
    "kamar": {
        "judul": "Kamar", "ikon": "🛏️",
        "pk": "id_kamar", "nama_baris": "no_kamar",
        "kolom": [
            ("no_kamar", "No. Kamar", "teks", None),
            ("tipe_kamar", "Tipe Kamar", "pilihan", ["standard", "deluxe", "suite"]),
            ("harga", "Harga (Rp)", "angka", None),
            ("id_status", "Status", "relasi", "status_kamar"),   # FK -> status_kamar
        ],
    },
    "status_kamar": {
        "judul": "Status Kamar", "ikon": "🚦",
        "pk": "id_status", "nama_baris": "keterangan",
        "kolom": [("keterangan", "Keterangan", "teks", None)],
    },
    "tamu": {
        "judul": "Tamu", "ikon": "👤",
        "pk": "id_tamu", "nama_baris": "nama_tamu",
        "kolom": [
            ("no_identitas", "No. Identitas", "teks", None),
            ("nama_tamu", "Nama Tamu", "teks", None),
            ("no_hp", "No. HP", "teks", None),
        ],
    },
    "reservasi": {
        "judul": "Reservasi", "ikon": "📅",
        "pk": "id_reservasi", "nama_baris": "id_reservasi",
        "kolom": [
            ("id_tamu", "Tamu", "relasi", "tamu"),
            ("id_kamar", "Kamar", "relasi", "kamar"),
            ("tanggal_check_in", "Check-in", "waktu", None),
            ("tanggal_check_out", "Check-out", "waktu", None),
            ("status_reservasi", "Status", "pilihan",
             ["sudah booking", "check-in", "check-out", "batal"]),
        ],
    },
    "permintaan_tamu": {
        "judul": "Permintaan Tamu", "ikon": "🛎️",
        "pk": "id_permintaan", "nama_baris": "jenis_permintaan",
        "kolom": [
            ("id_tamu", "Tamu", "relasi", "tamu"),
            ("id_kamar", "Kamar", "relasi", "kamar"),
            ("id_petugas", "Petugas", "relasi", "petugas_housekeeping"),
            ("tanggal_permintaan", "Waktu Permintaan", "waktu", None),
            ("jenis_permintaan", "Permintaan", "teks", None),
            ("status_permintaan", "Status", "pilihan", ["menunggu", "diproses", "selesai"]),
        ],
    },
    "petugas_housekeeping": {
        "judul": "Petugas Housekeeping", "ikon": "🧹",
        "pk": "id_petugas", "nama_baris": "nama_petugas",
        "kolom": [
            ("nama_petugas", "Nama Petugas", "teks", None),
            ("no_hp", "No. HP", "teks", None),
            ("shift", "Shift", "pilihan", ["pagi", "siang", "malam"]),
        ],
    },
    "jadwal_pembersihan": {
        "judul": "Jadwal Pembersihan", "ikon": "🗓️",
        "pk": "id_jadwal", "nama_baris": "id_jadwal",
        "kolom": [
            ("id_petugas", "Petugas", "relasi", "petugas_housekeeping"),
            ("id_kamar", "Kamar", "relasi", "kamar"),
            ("tanggal", "Tanggal", "tanggal", None),
            ("status_pembersihan", "Status", "pilihan",
             ["belum dibersihkan", "sedang dibersihkan", "bersih"]),
        ],
    },
    "iventaris_kamar": {  # ejaan "iventaris" mengikuti nama tabel di database
        "judul": "Inventaris Kamar", "ikon": "📦",
        "pk": "id_iventaris", "nama_baris": "nama_barang",
        "kolom": [
            ("id_kamar", "Kamar", "relasi", "kamar"),
            ("nama_barang", "Nama Barang", "teks", None),
            ("jumlah", "Jumlah", "angka", None),
            ("kondisi", "Kondisi", "pilihan", ["baik", "rusak", "hilang"]),
        ],
    },
    "laporan_kerusakan": {
        "judul": "Laporan Kerusakan", "ikon": "🔧",
        "pk": "id_laporan", "nama_baris": "jenis_kerusakan",
        "kolom": [
            ("id_petugas", "Petugas", "relasi", "petugas_housekeeping"),
            ("id_kamar", "Kamar", "relasi", "kamar"),
            ("id_iventaris", "Barang", "relasi", "iventaris_kamar"),
            ("tanggal_lapor", "Tanggal Lapor", "tanggal", None),
            ("jenis_kerusakan", "Jenis Kerusakan", "teks", None),
            ("status_perbaikan", "Status", "pilihan",
             ["belum diperbaiki", "sedang diperbaiki", "sudah diperbaiki"]),
        ],
    },
    "akses_petugas": {
        "judul": "Akun Petugas", "ikon": "🔑",
        "pk": "id_akses", "nama_baris": "username",
        "kolom": [
            ("id_petugas", "Petugas", "relasi", "petugas_housekeeping"),
            ("username", "Username", "teks", None),
            ("password", "Password", "password", None),
            ("email", "Email", "teks", None),
        ],
    },
}
