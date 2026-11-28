daftar_nama = []

while True:
    nama = input("Masukkan nama calon anggota (selesai untuk berhenti): ")
   
    if nama == "selesai":
        break

    daftar_nama.append(nama)


print("Pemeriksaan nama anggota:")

for nama in daftar_nama:
    if nama == "admin" or len(nama) < 4:
        print(nama, "tidak valid")
        continue

    print(nama, "valid")

penyusup = input("Masukkan nama penyusup yang ingin dihapus: ")

if penyusup in daftar_nama:
    daftar_nama.remove(penyusup)
    print("Nama penyusup berhasil dihapus.")
else:
    print("Nama penyusup tidak ditemukan.")

print("Daftar anggota akhir:", daftar_nama)
