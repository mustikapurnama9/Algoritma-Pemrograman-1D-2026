
daftar_tugas = {}

while True:
    print("1. Tambah Tugas")
    print("2. Tampilkan Semua Tugas")
    print("3. Tandai Tugas Selesai")
    print("4. Hapus Tugas")
    print("5. Jumlah Tugas Selesai dan Belum")
    print("6. Keluar")

    pilihan = input("Pilih menu (1-6): ")

    if pilihan == "1":
        nama = input("Masukkan nama tugas: ")
        daftar_tugas[nama] = "Belum Selesai"
        print("Tugas berhasil ditambahkan!")

    elif pilihan == "2":
        print("DAFTAR TUGAS")

        if len(daftar_tugas) == 0:
            print("Belum ada tugas.")
        else:
            for nama, status in daftar_tugas.items():
                print(nama, ":", status)

    elif pilihan == "3":
        nama = input("Masukkan nama tugas yang selesai: ")

        try:
            daftar_tugas[nama] = "Selesai"
            print("Tugas berhasil ditandai selesai!")
        except:
            print("Tugas tidak ditemukan!")

    elif pilihan == "4":
        nama = input("Masukkan nama tugas yang ingin dihapus: ")

        try:
            del daftar_tugas[nama]
            print("Tugas berhasil dihapus!")
        except:
            print("Tugas tidak ditemukan!")

    elif pilihan == "5":
        selesai = 0
        belum = 0

        for status in daftar_tugas.values():
            if status == "Selesai":
                selesai += 1
            else:
                belum += 1

        print("Jumlah tugas selesai:", selesai)
        print("Jumlah tugas belum selesai:", belum)

    elif pilihan == "6":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak tersedia!")
