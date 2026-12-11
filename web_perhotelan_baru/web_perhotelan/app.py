"""
app.py - otak aplikasi (Flask). Isi file, dari atas ke bawah:
  1. Persiapan        4. Login dan logout
  2. Keamanan         5. Dashboard
  3. Fungsi bantu     6. CRUD: daftar, tambah/edit, hapus
"""
import secrets
from datetime import date, datetime
from functools import wraps

import pymysql
from flask import Flask, abort, flash, redirect, render_template, request, session, url_for

from config import SECRET_KEY
from database import execute, query
from tabel import TABEL

# ---------- 1. Persiapan ----------
app = Flask(__name__)          # membuat aplikasi web
app.secret_key = SECRET_KEY    # dipakai untuk menandatangani cookie sesi

BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
         "Agustus", "September", "Oktober", "November", "Desember"]

# Kata status -> warna lencana (badge) di tabel dan kartu kamar.
WARNA_STATUS = {
    "hijau":  ["tersedia", "bersih", "selesai", "sudah diperbaiki", "baik", "sudah booking", "check-out"],
    "kuning": ["menunggu", "belum dibersihkan", "belum diperbaiki", "pagi"],
    "oranye": ["terisi", "sedang dibersihkan", "sedang diperbaiki", "diproses", "siang"],
    "merah":  ["rusak", "hilang", "batal"],
    "biru":   ["check-in", "standard"],
    "ungu":   ["malam", "deluxe", "suite"],
}


# ---------- 2. Keamanan ----------
def wajib_login(fungsi):
    """Dekorator: halaman di bawahnya hanya bisa dibuka setelah login."""
    @wraps(fungsi)
    def pembungkus(*args, **kwargs):
        if "id_akses" not in session:             # belum login?
            return redirect(url_for("login"))
        return fungsi(*args, **kwargs)
    return pembungkus


@app.before_request
def cek_csrf():
    # Berjalan otomatis sebelum setiap permintaan.
    # Setiap form POST harus membawa token milik sesi ini (anti-CSRF).
    if request.method == "POST":
        token = session.get("csrf")
        if not token or request.form.get("csrf") != token:
            abort(400, "Sesi form tidak valid. Muat ulang halaman.")


def csrf_token():
    # Membuat token acak sekali per sesi, lalu disisipkan ke setiap form.
    if "csrf" not in session:
        session["csrf"] = secrets.token_hex(16)
    return session["csrf"]


# Daftarkan agar bisa dipakai di semua template: {{ csrf_token() }}, {{ TABEL }}
app.jinja_env.globals.update(csrf_token=csrf_token, TABEL=TABEL)


# ---------- 3. Fungsi bantu ----------
@app.template_filter("rupiah")
def rupiah(nilai):
    # 180000 -> "Rp 180.000"  (dipakai di template: {{ harga|rupiah }})
    return "Rp " + f"{int(nilai):,}".replace(",", ".")


@app.template_filter("warna")
def warna(teks):
    # Mencari warna lencana untuk sebuah status, misalnya "bersih" -> "hijau".
    teks = str(teks).strip().lower()
    for nama_warna, kata in WARNA_STATUS.items():
        if teks in kata:
            return nama_warna
    return "abu"                                   # status tak dikenal: abu-abu


def info_tabel(nama):
    # Nama tabel di URL hanya boleh yang terdaftar di TABEL (mencegah nama palsu).
    if nama not in TABEL:
        abort(404)
    return TABEL[nama]


def pilihan_relasi(nama):
    """Isi dropdown untuk foreign key, berupa {id: label}. Contoh: {401: "ishak"}."""
    if nama == "iventaris_kamar":
        # Nama barang bisa sama di banyak kamar, jadi tambahkan nomor kamarnya.
        baris = query(
            "SELECT i.id_iventaris, i.nama_barang, k.no_kamar FROM iventaris_kamar i "
            "JOIN kamar k ON k.id_kamar = i.id_kamar ORDER BY k.no_kamar, i.nama_barang"
        )
        return {b["id_iventaris"]: f"{b['nama_barang']} (kamar {b['no_kamar']})" for b in baris}
    info = TABEL[nama]
    pk, label = info["pk"], info["nama_baris"]
    baris = query(f"SELECT * FROM {nama} ORDER BY {label}")
    return {b[pk]: b[label] for b in baris}


def baca_form(info, data_lama):
    """Ambil isian form lalu periksa. Mengembalikan (data, daftar_error)."""
    data, error = {}, []
    for kolom, label, tipe, _ in info["kolom"]:
        nilai = request.form.get(kolom, "")
        if tipe != "password":
            nilai = nilai.strip()                   # buang spasi di awal/akhir
        # Saat edit, password kosong berarti password lama dipertahankan.
        if tipe == "password" and not nilai and data_lama:
            nilai = data_lama[kolom]
        data[kolom] = nilai

        if not nilai:
            error.append(f"{label} wajib diisi.")
            continue
        try:
            if tipe in ("angka", "relasi") and int(nilai) < 0:
                error.append(f"{label} tidak boleh negatif.")
            elif tipe == "tanggal":
                date.fromisoformat(nilai)           # salah format -> ValueError
            elif tipe == "waktu":
                data[kolom] = datetime.fromisoformat(nilai).strftime("%Y-%m-%d %H:%M:%S")
        except ValueError:
            error.append(f"{label} tidak valid.")
    return data, error


def cek_aturan(nama, data, id_baris):
    """Aturan khusus agar data tetap masuk akal. Mengembalikan daftar error."""
    error = []
    if nama == "reservasi":
        if data["tanggal_check_out"] <= data["tanggal_check_in"]:
            error.append("Check-out harus setelah check-in.")
        elif data["status_reservasi"] != "batal":
            # Dua rentang waktu bentrok jika: awal A < akhir B  DAN  akhir A > awal B.
            bentrok = query(
                "SELECT id_reservasi FROM reservasi WHERE id_kamar = %s "
                "AND status_reservasi <> 'batal' AND id_reservasi <> %s "
                "AND tanggal_check_in < %s AND tanggal_check_out > %s",
                (data["id_kamar"], id_baris or 0,
                 data["tanggal_check_out"], data["tanggal_check_in"]),
            )
            if bentrok:
                error.append("Kamar sudah dipesan pada rentang waktu tersebut.")
    if nama == "laporan_kerusakan":
        # Barang yang dilaporkan harus benar-benar ada di kamar yang dipilih.
        barang = query("SELECT id_kamar FROM iventaris_kamar WHERE id_iventaris = %s",
                       (data["id_iventaris"],))
        if not barang or str(barang[0]["id_kamar"]) != data["id_kamar"]:
            error.append("Barang yang dipilih tidak ada di kamar tersebut.")
    if nama == "akses_petugas":
        sama = query("SELECT id_akses FROM akses_petugas WHERE username = %s AND id_akses <> %s",
                     (data["username"], id_baris or 0))
        if sama:
            error.append("Username sudah dipakai.")
    return error


# ---------- 4. Login dan logout ----------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":                    # form login dikirim
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        hasil = query(
            "SELECT a.id_akses, a.id_petugas, a.password, p.nama_petugas "
            "FROM akses_petugas a JOIN petugas_housekeeping p ON p.id_petugas = a.id_petugas "
            "WHERE a.username = %s", (username,))
        # compare_digest = perbandingan aman (waktu tetap)
        if hasil and secrets.compare_digest(hasil[0]["password"].encode(), password.encode()):
            session.clear()                         # buang sesi lama
            session["id_akses"] = hasil[0]["id_akses"]     # tanda "sudah login"
            session["id_petugas"] = hasil[0]["id_petugas"]
            session["nama"] = hasil[0]["nama_petugas"]
            return redirect(url_for("dashboard"))
        flash("Username atau password salah.", "error")
    return render_template("login.html")            # GET: tampilkan form


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()                                 # hapus tanda login
    return redirect(url_for("login"))


# ---------- 5. Dashboard ----------
@app.route("/")
@wajib_login
def dashboard():
    def hitung(sql):
        return query(sql)[0]["n"]                   # ambil satu angka hasil COUNT(*)

    ringkasan = [
        ("Total kamar", hitung("SELECT COUNT(*) AS n FROM kamar")),
        ("Kamar tersedia", hitung(
            "SELECT COUNT(*) AS n FROM kamar k JOIN status_kamar s "
            "ON s.id_status = k.id_status WHERE s.keterangan = 'tersedia'")),
        ("Total tamu", hitung("SELECT COUNT(*) AS n FROM tamu")),
        ("Permintaan belum selesai", hitung(
            "SELECT COUNT(*) AS n FROM permintaan_tamu WHERE status_permintaan <> 'selesai'")),
        ("Kerusakan belum diperbaiki", hitung(
            "SELECT COUNT(*) AS n FROM laporan_kerusakan "
            "WHERE status_perbaikan <> 'sudah diperbaiki'")),
    ]
    kamar = query(
        "SELECT k.no_kamar, k.tipe_kamar, k.harga, s.keterangan FROM kamar k "
        "JOIN status_kamar s ON s.id_status = k.id_status ORDER BY k.no_kamar")

    # Sapaan sesuai jam dan tanggal hari ini untuk banner di dashboard.
    jam, hari_ini = datetime.now().hour, date.today()
    sapa = "pagi" if jam < 11 else "siang" if jam < 15 else "sore" if jam < 18 else "malam"
    tanggal = f"{hari_ini.day} {BULAN[hari_ini.month - 1]} {hari_ini.year}"
    return render_template("dashboard.html", ringkasan=ringkasan, kamar=kamar,
                           sapa=sapa, tanggal=tanggal)


# ---------- 6. CRUD: satu set fungsi untuk semua tabel ----------
@app.route("/data/<nama>")
@wajib_login
def daftar(nama):
    # READ: tampilkan semua baris tabel (data terbaru di atas).
    info = info_tabel(nama)
    baris = query(f"SELECT * FROM {nama} ORDER BY {info['pk']} DESC")
    relasi = {k: pilihan_relasi(extra)              # kamus ID -> nama untuk kolom FK
              for k, _, tipe, extra in info["kolom"] if tipe == "relasi"}
    return render_template("daftar.html", nama=nama, info=info, baris=baris, relasi=relasi)


@app.route("/data/<nama>/tambah", methods=["GET", "POST"])
@app.route("/data/<nama>/edit/<int:id_baris>", methods=["GET", "POST"])
@wajib_login
def form(nama, id_baris=None):
    # CREATE (tambah) dan UPDATE (edit): tanpa id_baris = tambah, ada id_baris = edit.
    info = info_tabel(nama)
    pk = info["pk"]
    data = {}
    if id_baris is not None:                        # mode edit: ambil data lama
        hasil = query(f"SELECT * FROM {nama} WHERE {pk} = %s", (id_baris,))
        if not hasil:
            abort(404)
        data = hasil[0]

    if request.method == "POST":                    # tombol Simpan ditekan
        data, error = baca_form(info, data)         # 1) periksa isian
        if not error:
            error = cek_aturan(nama, data, id_baris)    # 2) periksa aturan khusus
        if not error:
            kolom = [k[0] for k in info["kolom"]]
            nilai = [data[k] for k in kolom]
            try:
                if id_baris is None:                # 3a) tambah: INSERT
                    # Primary key belum AUTO_INCREMENT, jadi ID baru = ID terbesar + 1.
                    id_baru = query(f"SELECT COALESCE(MAX({pk}), 0) + 1 AS n FROM {nama}")[0]["n"]
                    tanda = ", ".join(["%s"] * (len(kolom) + 1))
                    execute(f"INSERT INTO {nama} ({pk}, {', '.join(kolom)}) VALUES ({tanda})",
                            [id_baru] + nilai)
                else:                               # 3b) edit: UPDATE
                    atur = ", ".join(f"{k} = %s" for k in kolom)
                    execute(f"UPDATE {nama} SET {atur} WHERE {pk} = %s", nilai + [id_baris])
                flash("Data berhasil disimpan.", "sukses")
                return redirect(url_for("daftar", nama=nama))
            except pymysql.MySQLError as e:
                error = [f"Gagal menyimpan ke database: {e}"]
        for pesan in error:
            flash(pesan, "error")

    relasi = {k: pilihan_relasi(extra)
              for k, _, tipe, extra in info["kolom"] if tipe == "relasi"}
    return render_template("form.html", nama=nama, info=info, data=data,
                           relasi=relasi, id_baris=id_baris)


@app.route("/data/<nama>/hapus/<int:id_baris>", methods=["POST"])
@wajib_login
def hapus(nama, id_baris):
    # DELETE: hanya lewat POST. Data turunan ikut terhapus (ON DELETE CASCADE).
    info = info_tabel(nama)
    if ((nama == "akses_petugas" and id_baris == session["id_akses"]) or
            (nama == "petugas_housekeeping" and id_baris == session["id_petugas"])):
        flash("Anda tidak bisa menghapus akun yang sedang dipakai.", "error")
    else:
        try:
            execute(f"DELETE FROM {nama} WHERE {info['pk']} = %s", (id_baris,))
            flash("Data berhasil dihapus.", "sukses")
        except pymysql.MySQLError as e:
            flash(f"Gagal menghapus: {e}", "error")
    return redirect(url_for("daftar", nama=nama))


@app.errorhandler(pymysql.err.OperationalError)
def database_mati(e):
    # Tampil jika MySQL tidak bisa dihubungi (misalnya Laragon belum Start All).
    return render_template("error.html", pesan=str(e)), 500


if __name__ == "__main__":
    app.run(debug=True)   # jalankan server; debug=True hanya untuk belajar/lokal
