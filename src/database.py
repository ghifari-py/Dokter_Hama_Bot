import json
import os
from datetime import datetime

DB_FILE = os.path.join(os.path.dirname(__file__), "data.json")

# Data awal jika file data.json belum ada
DEFAULT_DATA = {
    "layanan_hama": {
        "rayap": {
            "nama": "Pembasmian Rayap",
            "gejala": "Kayu rapuh, terdapat jalur tanah di dinding/lantai.",
            "solusi": "Injeksi anti-rayap dan pengumpanan (baiting).",
            "estimasi_harga": "Mulai Rp 350.000",
            "ketersediaan": "Tersedia"
        },
        "tikus": {
            "nama": "Pengendalian Tikus",
            "gejala": "Suara di plafon, kotoran tikus, kabel/bungkus rusak.",
            "solusi": "Pemasangan perangkap (trap) dan umpan khusus.",
            "estimasi_harga": "Mulai Rp 250.000",
            "ketersediaan": "Tersedia"
        },
        "kecoa": {
            "nama": "Pembasmian Kecoa",
            "gejala": "Muncul di area dapur/lembap dan meninggalkan bau khas.",
            "solusi": "Gel baiting dan penyemprotan (spraying).",
            "estimasi_harga": "Mulai Rp 200.000",
            "ketersediaan": "Tersedia"
        }
    },
    "laporan_pelanggan": []
}


def load_data():
    """Membaca seluruh data dari file JSON."""
    if not os.path.exists(DB_FILE):
        save_data(DEFAULT_DATA)
        return DEFAULT_DATA
    with open(DB_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_data(data):
    """Menyimpan seluruh data ke file JSON."""
    with open(DB_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def get_semua_hama():
    """Mengambil daftar semua jenis hama & layanan."""
    data = load_data()
    return data.get("layanan_hama", {})


def get_info_hama(kode_hama):
    """Mengambil detail info satu jenis hama berdasarkan kata kunci."""
    data = load_data()
    return data.get("layanan_hama", {}).get(kode_hama.lower())


def simpan_laporan(user_id, username, jenis_hama, keterangan=""):
    """Menyimpan laporan atau riwayat konsultasi pelanggan dari Telegram."""
    data = load_data()
    laporan_baru = {
        "id": len(data["laporan_pelanggan"]) + 1,
        "user_id": user_id,
        "username": username or "Tanpa Username",
        "jenis_hama": jenis_hama,
        "keterangan": keterangan,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    data["laporan_pelanggan"].append(laporan_baru)
    save_data(data)
    return laporan_baru


def get_semua_laporan():
    """Mengambil seluruh riwayat laporan pelanggan (untuk fitur Admin)."""
    data = load_data()
    return data.get("laporan_pelanggan", [])


# Uji coba langsung jika file ini dijalankan sendiri
if __name__ == "__main__":
    print("Tes database...")
    print("Daftar hama:", list(get_semua_hama().keys()))
    hasil = simpan_laporan(123456, "contoh_user", "rayap", "Kusen pintu rumah dimakan rayap")
    print("Laporan tersimpan:", hasil)