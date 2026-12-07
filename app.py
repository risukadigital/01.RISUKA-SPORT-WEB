
import sqlite3
import secrets
import hashlib

from pathlib import Path
from datetime import datetime, timedelta, timezone

from flask import (
    Flask,
    jsonify,
    request,
    send_from_directory,
    session,
    render_template_string,
    url_for
)


# =====================================
# 1. PENGATURAN APLIKASI
# =====================================

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "database.db"

ADMIN_EMAIL = "risukasport@gmail.com"

app.secret_key = "RISUKA-SPORT-LOCAL-SECRET-2026"

LOCAL_BASE_URL = "http://127.0.0.1:5000"


# =====================================
# 2. KONEKSI DATABASE
# =====================================

def koneksi_database():
    koneksi = sqlite3.connect(DATABASE)
    koneksi.row_factory = sqlite3.Row
    return koneksi


def siapkan_database():
    koneksi = koneksi_database()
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

    # Migrasi kolom persetujuan reseller.
    kolom = [
        baris["name"]
        for baris in cursor.execute(
            "PRAGMA table_info(reseller)"
        ).fetchall()
    ]

    if "status" not in kolom:
        cursor.execute("""
            ALTER TABLE reseller
            ADD COLUMN status TEXT NOT NULL DEFAULT 'PENDING'
        """)

    if "approval_token_hash" not in kolom:
        cursor.execute("""
            ALTER TABLE reseller
            ADD COLUMN approval_token_hash TEXT
        """)

    if "approval_token_expires_at" not in kolom:
        cursor.execute("""
            ALTER TABLE reseller
            ADD COLUMN approval_token_expires_at TEXT
        """)

    if "approved_at" not in kolom:
        cursor.execute("""
            ALTER TABLE reseller
            ADD COLUMN approved_at TEXT
        """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pesanan_website (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kategori TEXT NOT NULL,
            detail_pesanan TEXT NOT NULL
        )
    """)

    kolom_pesanan = [
        baris["name"]
        for baris in cursor.execute(
            "PRAGMA table_info(pesanan_website)"
        ).fetchall()
    ]

    if "reseller_id" not in kolom_pesanan:
        cursor.execute("""
            ALTER TABLE pesanan_website
            ADD COLUMN reseller_id INTEGER
        """)

    koneksi.commit()
    koneksi.close()


# =====================================
# 3. FUNGSI PEMBANTU
# =====================================

def tambah_barang(
    nama_barang,
    kategori,
    stok,
    harga_modal,
    harga_jual
):
    koneksi = koneksi_database()

    koneksi.execute("""
        INSERT INTO barang
        (nama_barang, kategori, stok, harga_modal, harga_jual)
        VALUES (?, ?, ?, ?, ?)
    """, (
        nama_barang,
        kategori,
        stok,
        harga_modal,
        harga_jual
    ))

    koneksi.commit()
    koneksi.close()


def tampilkan_barang():
    koneksi = koneksi_database()

    data = koneksi.execute(
        "SELECT * FROM barang"
    ).fetchall()

    koneksi.close()

    return [dict(baris) for baris in data]


def ubah_barang(
    id_barang,
    nama_barang,
    kategori,
    stok,
    harga_modal,
    harga_jual
):
    koneksi = koneksi_database()

    koneksi.execute("""
        UPDATE barang
        SET nama_barang = ?,
            kategori = ?,
            stok = ?,
            harga_modal = ?,
            harga_jual = ?
        WHERE id = ?
    """, (
        nama_barang,
        kategori,
        stok,
        harga_modal,
        harga_jual,
        id_barang
    ))

    koneksi.commit()
    koneksi.close()


def hapus_barang(id_barang):
    koneksi = koneksi_database()

    koneksi.execute(
        "DELETE FROM barang WHERE id = ?",
        (id_barang,)
    )

    koneksi.commit()
    koneksi.close()


def respons_error(pesan, status=400):
    return jsonify({"pesan": pesan}), status


def buat_token():
    return secrets.token_urlsafe(32)


def hash_token(token):
    return hashlib.sha256(
        token.encode("utf-8")
    ).hexdigest()


# =====================================
# 4. SIMULASI NOTIFIKASI PERSETUJUAN
# =====================================

def kirim_email_pendaftaran(nama, email_reseller, token):

    link_keputusan = (
        LOCAL_BASE_URL.rstrip("/")
        + url_for("keputusan_reseller")
        + "?token="
        + token
    )

    print("\n" + "=" * 55, flush=True)
    print("RISUKA SPORT - PERSETUJUAN RESELLER", flush=True)
    print("=" * 55, flush=True)

    print(f"Nama reseller : {nama}", flush=True)
    print(f"Email reseller: {email_reseller}", flush=True)
    print(f"Email admin   : {ADMIN_EMAIL}", flush=True)

    print("\nLINK PERSETUJUAN ADMIN:", flush=True)
    print(link_keputusan, flush=True)

    print("\nTautan berlaku selama 48 jam.", flush=True)
    print("=" * 55 + "\n", flush=True)


# =====================================
# 5. HALAMAN WEBSITE
# =====================================

@app.route("/")
def beranda():
    return send_from_directory(BASE_DIR, "index.html")


@app.route("/style.css")
def style():
    return send_from_directory(BASE_DIR, "style.css")


@app.route("/script.js")
def script():
    return send_from_directory(BASE_DIR, "script.js")


@app.route("/assets/<path:nama_file>")
def assets(nama_file):
    return send_from_directory(
        BASE_DIR / "assets",
        nama_file
    )


# =====================================
# 6. API DATA BARANG
# =====================================

@app.route("/api/barang", methods=["GET"])
def api_barang():
    return jsonify(tampilkan_barang())


# =====================================
# 7. PENDAFTARAN RESELLER
# =====================================

@app.route("/api/reseller", methods=["POST"])
def simpan_reseller():

    data = request.get_json(silent=True) or {}

    nama = str(data.get("nama", "")).strip()
    alamat = str(data.get("alamat", "")).strip()
    nomor_hp = str(data.get("nomorHP", "")).strip()
    email = str(data.get("email", "")).strip()
    kode_unik = str(data.get("kodeUnik", "")).strip()

    if not all([nama, alamat, nomor_hp, email, kode_unik]):
        return respons_error(
            "Semua kolom wajib diisi."
        )

    token = buat_token()
    token_hash = hash_token(token)

    waktu_kedaluwarsa = (
        datetime.now(timezone.utc)
        + timedelta(hours=48)
    ).isoformat()

    koneksi = koneksi_database()

    try:
        cursor = koneksi.cursor()

        cursor.execute("""
            INSERT INTO reseller (
                nama_reseller,
                alamat,
                nomor_hp,
                email,
                kode_unik,
                status,
                approval_token_hash,
                approval_token_expires_at
            )
            VALUES (?, ?, ?, ?, ?, 'PENDING', ?, ?)
        """, (
            nama,
            alamat,
            nomor_hp,
            email,
            kode_unik,
            token_hash,
            waktu_kedaluwarsa
        ))

        koneksi.commit()

        # Menampilkan tautan persetujuan di Command Prompt.
        kirim_email_pendaftaran(
            nama,
            email,
            token
        )

        return jsonify({
            "pesan": (
                "Registration submitted successfully. "
                "Please wait for administrator approval."
            ),
            "status": "PENDING"
        }), 201

    except sqlite3.IntegrityError:
        return respons_error(
            "Kode unik sudah digunakan.",
            409
        )

    except sqlite3.Error:
        koneksi.rollback()

        app.logger.exception(
            "Terjadi kesalahan database saat pendaftaran."
        )

        return respons_error(
            "Database error. Please try again.",
            500
        )

    finally:
        koneksi.close()


# =====================================
# 8. PERSETUJUAN ADMIN RESELLER
# =====================================

@app.route(
    "/admin/reseller/decision",
    methods=["GET", "POST"]
)
def keputusan_reseller():

    token = request.values.get(
        "token",
        ""
    ).strip()

    if not token:
        return "Invalid approval link.", 400

    token_hash = hash_token(token)

    koneksi = koneksi_database()

    try:
        reseller = koneksi.execute("""
            SELECT
                id,
                nama_reseller,
                email,
                status,
                approval_token_expires_at
            FROM reseller
            WHERE approval_token_hash = ?
        """, (token_hash,)).fetchone()

        if reseller is None:
            return (
                "Approval link is invalid or has already been used.",
                404
            )

        if reseller["status"] != "PENDING":
            return (
                "This registration has already been processed.",
                409
            )

        waktu_expired = datetime.fromisoformat(
            reseller["approval_token_expires_at"]
        )

        if datetime.now(timezone.utc) > waktu_expired:
            return "This approval link has expired.", 410

        # Halaman konfirmasi admin.
        if request.method == "GET":

            return render_template_string("""
                <!DOCTYPE html>
                <html>
                <head>
                    <meta charset="UTF-8">
                    <meta name="viewport"
                          content="width=device-width, initial-scale=1">

                    <title>Reseller Approval - RISUKA SPORT</title>

                    <style>
                        body {
                            font-family: Arial, sans-serif;
                            max-width: 520px;
                            margin: 60px auto;
                            padding: 24px;
                            background: #f4f4f4;
                        }

                        .panel {
                            background: white;
                            padding: 28px;
                            border-radius: 12px;
                        }

                        button {
                            width: 100%;
                            padding: 13px;
                            margin-top: 12px;
                            border: 0;
                            border-radius: 7px;
                            cursor: pointer;
                            color: white;
                            font-weight: bold;
                        }

                        .approve {
                            background: #168447;
                        }

                        .reject {
                            background: #b52b2b;
                        }
                    </style>
                </head>

                <body>
                    <div class="panel">

                        <h2>RISUKA SPORT</h2>
                        <h3>Reseller Approval</h3>

                        <p>
                            <b>Name:</b> {{ nama }}
                        </p>

                        <p>
                            <b>Email:</b> {{ email }}
                        </p>

                        <p>
                            <b>Current status:</b> PENDING
                        </p>

                        <p>
                            Choose an administrator decision:
                        </p>

                        <form method="POST">
                            <input
                                type="hidden"
                                name="token"
                                value="{{ token }}"
                            >

                            <input
                                type="hidden"
                                name="action"
                                value="approve"
                            >

                            <button
                                class="approve"
                                type="submit"
                            >
                                APPROVE RESELLER
                            </button>
                        </form>

                        <form method="POST">
                            <input
                                type="hidden"
                                name="token"
                                value="{{ token }}"
                            >

                            <input
                                type="hidden"
                                name="action"
                                value="reject"
                            >

                            <button
                                class="reject"
                                type="submit"
                            >
                                REJECT RESELLER
                            </button>
                        </form>

                    </div>
                </body>
                </html>
            """,
                nama=reseller["nama_reseller"],
                email=reseller["email"],
                token=token
            )

        # Memproses keputusan admin.
        action = request.form.get(
            "action",
            ""
        ).lower()

        if action not in ["approve", "reject"]:
            return "Invalid administrator action.", 400

        if action == "approve":
            status_baru = "APPROVED"
            pesan = (
                "Reseller registration has been approved."
            )
        else:
            status_baru = "REJECTED"
            pesan = (
                "Reseller registration has been rejected."
            )

        cursor = koneksi.execute("""
            UPDATE reseller
            SET status = ?,
                approved_at = ?,
                approval_token_hash = NULL,
                approval_token_expires_at = NULL
            WHERE id = ?
              AND status = 'PENDING'
        """, (
            status_baru,
            datetime.now(timezone.utc).isoformat(),
            reseller["id"]
        ))

        if cursor.rowcount != 1:
            koneksi.rollback()

            return (
                "Registration has already been processed.",
                409
            )

        koneksi.commit()

        return render_template_string("""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="UTF-8">
                <title>Approval Result</title>
            </head>

            <body style="
                font-family: Arial;
                max-width: 500px;
                margin: 60px auto;
                padding: 20px;
            ">

                <h2>RISUKA SPORT</h2>
                <h3>{{ status }}</h3>
                <p>{{ pesan }}</p>

            </body>
            </html>
        """,
            status=status_baru,
            pesan=pesan
        )

    finally:
        koneksi.close()


# =====================================
# 9. VERIFIKASI RESELLER
# =====================================

@app.route(
    "/api/verifikasi-reseller",
    methods=["POST"]
)
def verifikasi_reseller():

    data = request.get_json(silent=True) or {}

    nama = str(data.get("nama", "")).strip()
    kode = str(data.get("kode", "")).strip()

    if not nama or not kode:
        session.pop("verified_reseller_id", None)

        return respons_error(
            "Nama reseller dan kode unik wajib diisi."
        )

    koneksi = koneksi_database()

    try:
        reseller = koneksi.execute("""
            SELECT
                id,
                nama_reseller,
                status
            FROM reseller
            WHERE LOWER(nama_reseller) = LOWER(?)
              AND kode_unik = ?
        """, (nama, kode)).fetchone()

        if reseller is None:
            session.pop("verified_reseller_id", None)

            return respons_error(
                "Data reseller tidak ditemukan.",
                404
            )

        if reseller["status"] != "APPROVED":

            session.pop(
                "verified_reseller_id",
                None
            )

            if reseller["status"] == "PENDING":
                return respons_error(
                    "Your registration is still waiting "
                    "for administrator approval.",
                    403
                )

            return respons_error(
                "Your reseller registration has not been approved.",
                403
            )

        session["verified_reseller_id"] = reseller["id"]

        return jsonify({
            "pesan": (
                "Reseller successfully verified. "
                "You may now place an order."
            ),
            "status": "APPROVED"
        })

    finally:
        koneksi.close()


# =====================================
# 10. PEMESANAN PRODUK
# =====================================

@app.route(
    "/api/pesanan",
    methods=["POST"]
)
def simpan_pesanan():

    reseller_id = session.get(
        "verified_reseller_id"
    )

    if not reseller_id:
        return respons_error(
            "Please verify your approved reseller account before ordering.",
            403
        )

    data = request.get_json(silent=True) or {}

    kategori = data.get("kategori")
    detail = str(
        data.get("detail", "")
    ).strip()

    if (
        not isinstance(kategori, list)
        or not kategori
        or not detail
    ):
        return respons_error(
            "Silakan pilih kategori dan isi detail pesanan."
        )

    koneksi = koneksi_database()

    try:
        reseller = koneksi.execute("""
            SELECT id
            FROM reseller
            WHERE id = ?
              AND status = 'APPROVED'
        """, (reseller_id,)).fetchone()

        if reseller is None:
            session.pop(
                "verified_reseller_id",
                None
            )

            return respons_error(
                "Reseller approval is no longer valid. "
                "Please verify again.",
                403
            )

        koneksi.execute("""
            INSERT INTO pesanan_website
            (
                kategori,
                detail_pesanan,
                reseller_id
            )
            VALUES (?, ?, ?)
        """, (
            ", ".join(
                str(item) for item in kategori
            ),
            detail,
            reseller_id
        ))

        koneksi.commit()

        return jsonify({
            "pesan": "Pesanan berhasil disimpan."
        })

    finally:
        koneksi.close()


# =====================================
# 11. MENJALANKAN SERVER
# =====================================

if __name__ == "__main__":

    siapkan_database()

    app.run(
        debug=True,
        port=5000
    )
