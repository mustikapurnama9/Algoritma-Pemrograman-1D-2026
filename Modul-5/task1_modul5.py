def fibonacci(n):
    if n <= 0:
        print("angka tidak boleh dibawah nol")
    elif n == 1 or n == 2:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)


hari = int(input("masukkan hari ke-n    :"))
jumlah_pelanggan = fibonacci(hari)

print(f"jumlah pelanggan hari ke-{hari} adalah {jumlah_pelanggan} orang")

