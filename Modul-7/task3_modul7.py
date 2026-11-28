
undangan = set()
webinar_A = set()
webinar_B = set()

nama = input("Masukkan nama undangan (pisahkan dengan koma): ")
undangan = set(nama.split(","))

nama = input("Masukkan peserta Webinar A (pisahkan dengan koma): ")
webinar_A = set(nama.split(","))

nama = input("Masukkan peserta Webinar B (pisahkan dengan koma): ")
webinar_B = set(nama.split(","))

semua_peserta = webinar_A.union(webinar_B)

kedua_webinar = webinar_A.intersection(webinar_B)

satu_webinar = webinar_A.symmetric_difference(webinar_B)

tidak_hadir = undangan.difference(semua_peserta)

print("Semua peserta:", semua_peserta)
print("Hadir di kedua webinar:", kedua_webinar)
print("Hadir di salah satu webinar:", satu_webinar)
print("Undangan tidak hadir:", tidak_hadir)
