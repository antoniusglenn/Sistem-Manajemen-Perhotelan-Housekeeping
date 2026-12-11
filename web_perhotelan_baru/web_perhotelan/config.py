# config.py - pengaturan koneksi database (ubah di sini jika MySQL Anda berbeda)

# Bawaan Laragon: user "root" tanpa password.
DB_CONFIG = {
    "host": "localhost",             # MySQL berjalan di komputer sendiri
    "port": 3306,                    # nomor pintu MySQL
    "user": "root",
    "password": "",
    "database": "database_perhotelan",
}

# Kunci rahasia untuk mengamankan sesi login (boleh diganti teks acak lain).
SECRET_KEY = "ganti-dengan-teks-acak-milik-anda"
