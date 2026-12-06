
import sqlite3
from flask import Flask, jsonify, request, send_from_directory

# Membuat aplikasi Flask
app = Flask(__name__)


# =====================================
# 1. MENYIAPKAN DATABASE DAN TABEL
# =====================================

def siapkan_database():
    koneksi = sqlite3.connect("database.db")
    cursor = koneksi.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS barang (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama_barang TEXT NOT NULL,
        kategori TEXT,
        stok INTEGER DEFAULT 0,
        harga_modal REAL DEFAULT 0,
        harga_jual REAL DEFAULT 0
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS supplier (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama_supplier TEXT NOT NULL,
        nomor_hp TEXT,
        alamat TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pembelian (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tanggal TEXT,
        nama_barang TEXT NOT NULL,
        jumlah INTEGER DEFAULT 0,
        harga_beli REAL DEFAULT 0,
        nama_supplier TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS penjualan (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tanggal TEXT,
        nama_barang TEXT NOT NULL,
        jumlah INTEGER DEFAULT 0,
        harga_jual REAL DEFAULT 0,
        total REAL DEFAULT 0
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pengeluaran (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        tanggal TEXT,
        keterangan TEXT NOT NULL,
        kategori TEXT,
        nominal REAL DEFAULT 0
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pelanggan (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama_pelanggan TEXT NOT NULL,
        nomor_hp TEXT,
        alamat TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reseller (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nama_reseller TEXT NOT NULL,
        alamat TEXT NOT NULL,
        nomor_hp TEXT NOT NULL,
        email TEXT NOT NULL,
        kode_unik TEXT NOT NULL UNIQUE
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pesanan_website (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        kategori TEXT NOT NULL,
        detail_pesanan TEXT NOT NULL
    )
    """)

    koneksi.commit()
    koneksi.close()


# =====================================
# 2. FUNGSI PENGELOLAAN BARANG
# =====================================

def tambah_barang(nama_barang, kategori, stok, harga_modal, harga_jual):
    koneksi = sqlite3.connect("database.db")
    cursor = koneksi.cursor()

    cursor.execute("""
    INSERT INTO barang
    (nama_barang, kategori, stok, harga_modal, harga_jual)
    VALUES (?, ?, ?, ?, ?)
    """, (nama_barang, kategori, stok, harga_modal, harga_jual))

    koneksi.commit()
    koneksi.close()


def tampilkan_barang():
    koneksi = sqlite3.connect("database.db")
    cursor = koneksi.cursor()

    cursor.execute("SELECT * FROM barang")
    data_barang = cursor.fetchall()

    koneksi.close()
    return data_barang


def ubah_barang(id_barang, nama_barang, kategori, stok, harga_modal, harga_jual):
    koneksi = sqlite3.connect("database.db")
    cursor = koneksi.cursor()

    cursor.execute("""
    UPDATE barang
    SET nama_barang = ?,
        kategori = ?,
        stok = ?,
        harga_modal = ?,
        harga_jual = ?
    WHERE id = ?
    """, (nama_barang, kategori, stok, harga_modal, harga_jual, id_barang))

    koneksi.commit()
    koneksi.close()


def hapus_barang(id_barang):
    koneksi = sqlite3.connect("database.db")
    cursor = koneksi.cursor()

    cursor.execute("""
    DELETE FROM barang
    WHERE id = ?
    """, (id_barang,))

    koneksi.commit()
    koneksi.close()


# =====================================
# 3. HALAMAN WEBSITE
# =====================================

@app.route("/")
def beranda():
    return send_from_directory(".", "index.html")


@app.route("/style.css")
def style():
    return send_from_directory(".", "style.css")


@app.route("/script.js")
def script():
    return send_from_directory(".", "script.js")


@app.route("/assets/<path:nama_file>")
def assets(nama_file):
    return send_from_directory("assets", nama_file)


# =====================================
# 4. API DATA BARANG
# =====================================

@app.route("/api/barang", methods=["GET"])
def api_barang():
    data = tampilkan_barang()
    return jsonify(data)


# =====================================
# 5. API PENDAFTARAN RESELLER
# =====================================

@app.route("/api/reseller", methods=["POST"])
def simpan_reseller():
    data = request.get_json()

    koneksi = sqlite3.connect("database.db")

    try:
        cursor = koneksi.cursor()

        cursor.execute("""
        INSERT INTO reseller
        (nama_reseller, alamat, nomor_hp, email, kode_unik)
        VALUES (?, ?, ?, ?, ?)
        """, (
            data["nama"],
            data["alamat"],
            data["nomorHP"],
            data["email"],
            data["kodeUnik"]
        ))

        koneksi.commit()

        return jsonify({
            "pesan": "Pendaftaran reseller berhasil disimpan."
        })

    except sqlite3.IntegrityError:
        return jsonify({
            "pesan": "Kode unik sudah digunakan."
        }), 409

    finally:
        koneksi.close()


# =====================================
# 6. API VERIFIKASI RESELLER
# =====================================

@app.route("/api/verifikasi-reseller", methods=["POST"])
def verifikasi_reseller():
    data = request.get_json()

    koneksi = sqlite3.connect("database.db")
    cursor = koneksi.cursor()

    cursor.execute("""
    SELECT id FROM reseller
    WHERE nama_reseller = ? AND kode_unik = ?
    """, (data["nama"], data["kode"]))

    hasil = cursor.fetchone()
    koneksi.close()

    if hasil:
        return jsonify({
            "pesan": "Reseller berhasil diverifikasi."
        })

    return jsonify({
        "pesan": "Data reseller tidak ditemukan."
    }), 404


# =====================================
# 7. API PEMESANAN PRODUK
# =====================================

@app.route("/api/pesanan", methods=["POST"])
def simpan_pesanan():
    data = request.get_json()

    koneksi = sqlite3.connect("database.db")
    cursor = koneksi.cursor()

    cursor.execute("""
    INSERT INTO pesanan_website (kategori, detail_pesanan)
    VALUES (?, ?)
    """, (
        ", ".join(data["kategori"]),
        data["detail"]
    ))

    koneksi.commit()
    koneksi.close()

    return jsonify({
        "pesan": "Pesanan berhasil disimpan."
    })


# =====================================
# 8. MENJALANKAN SERVER
# =====================================

if __name__ == "__main__":
    siapkan_database()
    app.run(debug=True)
