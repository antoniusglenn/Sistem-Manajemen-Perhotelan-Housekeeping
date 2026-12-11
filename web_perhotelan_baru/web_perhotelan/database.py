"""database.py - semua urusan koneksi dan query ke MySQL ada di file ini."""
import pymysql
from pymysql.cursors import DictCursor

from config import DB_CONFIG


def get_connection():
    # **DB_CONFIG = kirim host, port, user, dst. sekaligus.
    # DictCursor = hasil query berupa dictionary: baris["nama_tamu"].
    return pymysql.connect(**DB_CONFIG, charset="utf8mb4", cursorclass=DictCursor)


def query(sql, params=()):
    """Untuk SELECT (membaca): mengembalikan daftar baris."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, params)   # %s di SQL diisi dari params (aman dari SQL injection)
            return cur.fetchall()
    finally:
        conn.close()                   # sambungan selalu ditutup, walau terjadi error


def execute(sql, params=()):
    """Untuk INSERT, UPDATE, DELETE (mengubah): perubahan disimpan dengan commit."""
    conn = get_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(sql, params)
        conn.commit()                  # tanpa commit, perubahan tidak tersimpan
    finally:
        conn.close()
