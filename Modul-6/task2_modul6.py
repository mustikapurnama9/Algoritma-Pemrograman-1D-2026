asisten_awal = []

while True:
    nama = input("Masukkan nama asisten (cukup untuk berhenti): ")

    if nama == "cukup":
        break

    asisten_awal.append(nama)

asisten_awal = tuple(asisten_awal)

tambahan = input("Masukkan nama asisten tambahan: ")

asisten_akhir = asisten_awal + (tambahan,)

hari_tugas = []

while True:
    hari = input("Masukkan hari tugas (cukup untuk berhenti): ")

    if hari == "cukup":
        break

    hari_tugas.append(hari)

hari_tugas = tuple(hari_tugas)

nama_izin = input("Masukkan nama asisten pengecualian: ")
hari_izin = input("Masukkan hari pengecualian: ")


print("Daftar Jadwal Shift:")

for nama in asisten_akhir:
    for hari in hari_tugas:

        if nama == nama_izin and hari == hari_izin:
            continue

        print(nama, "-", hari)

