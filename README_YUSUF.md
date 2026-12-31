# Bagian Yusuf — Alur Percakapan Utama DOKTER HAMA

File yang menjadi tanggung jawab Yusuf:
- `bot.py`: fungsi percakapan dan penghubung semua modul.
- `states.py`: daftar state/tahap percakapan.
- `config.py`: membaca BOT_TOKEN dari `.env`.

## Modul yang harus disediakan anggota lain

**Zufar — `keyboards.py`** harus menyediakan:
- `keyboard_hama()`
- `keyboard_rayap()`
- `keyboard_segmentasi()`
- `keyboard_jadwal()`

**Zufar — `service_logic.py`** harus menyediakan:
- `perlu_gejala(jenis_hama)`
- `perlu_nama_hama(jenis_hama)`
- `perlu_nama_segmentasi(segmentasi)`

**Ghifari — `database.py`** harus menyediakan:
- `init_db()`
- `save_order(data)` yang mengembalikan kode pesanan (contoh `DH-0001`).

`save_order(data)` harus menerima key:
`nama`, `nomor_kontak`, `alamat`, `jenis_hama`, `nama_hama_lainnya`,
`kondisi_rayap`, `jenis_gejala`, `segmentasi_lokasi`,
`segmentasi_lainnya`, `butuh_jadwal_survey`, `jadwal_survey`.

**Ghifari — `admin.py`** harus menyediakan fungsi asynchronous:
`async def kirim_notifikasi(context, kode_pesanan, data)`.
Fungsi ini mengirim detail pesanan ke ADMIN_CHAT_ID dan sebaiknya melempar exception
bila pengiriman gagal agar bot dapat mencatat kegagalan tersebut.

## Instalasi dan menjalankan

1. Buat `.venv` lalu aktifkan.
2. Install dependensi:
   `py -m pip install python-telegram-bot==22.8 python-dotenv`
3. Buat `.env` berisi:
   `BOT_TOKEN=TOKEN_DARI_BOTFATHER`
   `ADMIN_CHAT_ID=ID_TELEGRAM_ADMIN`
4. Pastikan semua modul anggota tim berada di folder yang sama.
5. Jalankan:
   `py bot.py`

Jangan unggah `.env`, token bot, database berisi data pelanggan, atau data pribadi ke GitHub.

## Uji jalur percakapan

- Jalur Rayap: `/start` → nama → kontak → alamat → Rayap → Pra/Pasca-konstruksi → segmentasi → jadwal.
  Pastikan bot **tidak** meminta gejala.
- Jalur hama umum: `/start` → nama → kontak → alamat → Tikus (atau hama lain) → gejala → segmentasi → jadwal.
- Jalur Lainnya: setelah memilih Lainnya, bot meminta nama hama, lalu gejala.
- Segmentasi Lainnya: bot meminta nama segmentasi secara manual.
- Jadwal YA: bot meminta tanggal/waktu lalu menyimpan.
- Jadwal TIDAK: bot menyimpan dengan `jadwal_survey = None`.
- `/cancel`: membatalkan percakapan.
- `/start` di tengah percakapan: mengulang dari awal.
