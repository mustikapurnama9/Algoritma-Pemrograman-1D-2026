def cek_palindrom(kata):
    kata_terbalik = "" 
    for i in range(len(kata)-1, -1, -1):
        kata_terbalik += kata[i]
    if kata == kata_terbalik:
        return True
    else:
        return False
kata = input("masukkan kata: ")
print(f"hasil : {cek_palindrom(kata)}")