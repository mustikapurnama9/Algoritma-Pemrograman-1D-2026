
playlist = {}

while True:
    print("1. Membuat Playlist")
    print("2. Menambah Lagu")
    print("3. Menampilkan Semua Playlist")
    print("4. Mencari Lagu")
    print("5. Menghapus Lagu")
    print("6. Menghapus Playlist")
    print("7. Keluar")

    pilihan = input("Pilih menu (1-7): ")

    if pilihan == "1":
        nama_playlist = input("Masukkan nama playlist: ")

        if nama_playlist not in playlist:
            playlist[nama_playlist] = {}
            print("Playlist berhasil dibuat!")
        else:
            print("Playlist sudah tersedia!")

    elif pilihan == "2":
        nama_playlist = input("Masukkan nama playlist: ")

        if nama_playlist in playlist:
            judul = input("Masukkan judul lagu: ")
            penyanyi = input("Masukkan nama penyanyi: ")

            playlist[nama_playlist][judul] = penyanyi
            print("Lagu berhasil ditambahkan!")
        else:
            print("Playlist tidak ditemukan!")

    elif pilihan == "3":
        if len(playlist) == 0:
            print("Belum ada playlist.")
        else:
            for nama_playlist, lagu in playlist.items():
                print("\nPlaylist:", nama_playlist)

                if len(lagu) == 0:
                    print("Belum ada lagu.")
                else:
                    for judul, penyanyi in lagu.items():
                        print(judul, "-", penyanyi)

    elif pilihan == "4":
        cari = input("Masukkan judul lagu: ")
        ditemukan = False

        for nama_playlist, lagu in playlist.items():
            if cari in lagu:
                print("Lagu ditemukan!")
                print("Playlist:", nama_playlist)
                print("Judul:", cari)
                print("Penyanyi:", lagu[cari])
                ditemukan = True

        if ditemukan == False:
            print("Lagu tidak ditemukan!")

    elif pilihan == "5":
        nama_playlist = input("Masukkan nama playlist: ")

        if nama_playlist in playlist:
            judul = input("Masukkan judul lagu yang dihapus: ")

            try:
                del playlist[nama_playlist][judul]
                print("Lagu berhasil dihapus!")
            except:
                print("Lagu tidak ditemukan!")
        else:
            print("Playlist tidak ditemukan!")

    elif pilihan == "6":
        nama_playlist = input("Masukkan nama playlist yang dihapus: ")

        try:
            del playlist[nama_playlist]
            print("Playlist berhasil dihapus!")
        except:
            print("Playlist tidak ditemukan!")

    elif pilihan == "7":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak tersedia!")
