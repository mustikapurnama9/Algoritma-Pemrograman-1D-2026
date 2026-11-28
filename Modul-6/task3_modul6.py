def evaluasi_pc(status, ram):
    ram = int(ram)

    if status == "normal" and ram >= 8:
        return "layak"
    else:
        return "tidak Layak"

inventaris_pc = []

jumlah = int(input("Masukkan jumlah PC: "))

for i in range(jumlah):
    print("Data PC ke-", i + 1)

    nama = input("Nama PC: ")
    status = input("Status PC: ")
    ram = input("Kapasitas RAM: ")

    data = [nama, status, ram]
    inventaris_pc.append(data)

print("Hasil Evaluasi:")

for i in range(len(inventaris_pc)):
    nama = inventaris_pc[i][0]
    status = inventaris_pc[i][1]
    ram = inventaris_pc[i][2]

    try:
        hasil = evaluasi_pc(status, ram)
    except:
        hasil = "Format RAM Kacau"

    print("PC:", nama, "status:", hasil)
