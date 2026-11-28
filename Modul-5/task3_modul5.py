def proses_nilai_mahasiswa(nama, nilai_tugas, nilai_UTS, nilai_UAS):
    nilai_akhir = nilai_tugas * 0.30 + nilai_UTS * 0.30 + nilai_UAS * 0.40

    if nilai_akhir >= 85:
        grade = "A"
    elif nilai_akhir  >= 70:
        grade = "B"
    elif nilai_akhir >= 55:
        grade = "c" 
    else:
        grade = "D"

    if grade == "D":
        status = "tidak lulus"
    else:
        status = "lulus"

    print(f"nama : {nama}")
    print(f"nilai tugas : {nilai_tugas}")
    print(f"nilai uts : {nilai_UTS}")
    print(f"nilai UAS : {nilai_UAS}")
    print(f"nilai akhir : {nilai_akhir}")
    print(f"grade : {grade}")
    print(f"status : {status}")

nama = input("masukkan nama")
nilai_tugas = float(input("masukkan nilai tugas"))
nilai_UTS = float(input("masukkan nilai UTS"))
nilai_UAS = float(input("masukkan nilai UAS"))

proses_nilai_mahasiswa(nama, nilai_tugas, nilai_UTS, nilai_UAS)