
from telegram import ReplyKeyboardMarkup


def buat_keyboard(pilihan):
    return ReplyKeyboardMarkup(
        [[item] for item in pilihan],
        resize_keyboard=True,
        one_time_keyboard=True
    )


# Pilihan jenis hama
def keyboard_hama():
    return buat_keyboard([
        "Rayap",
        "Nyamuk",
        "Tikus",
        "Kecoa",
        "Ular",
        "Lainnya"
    ])


# Pilihan kondisi rayap
def keyboard_rayap():
    return buat_keyboard([
        "Pra-konstruksi",
        "Pasca-konstruksi"
    ])


# Pilihan segmentasi lokasi
def keyboard_segmentasi():
    return buat_keyboard([
        "Rumah",
        "Restoran",
        "Rumah Sakit",
        "Hotel",
        "Pabrik",
        "Lainnya"
    ])


# Pilihan jadwal survei
def keyboard_jadwal():
    return buat_keyboard([
        "YA",
        "TIDAK"
    ])
