def cek_ganjil_genap(angka):
    if angka % 2 == 0:
        return "Genap"
    else:
        return "Ganjil"

# Contoh pemanggilan
print(cek_ganjil_genap(10))
print(cek_ganjil_genap(7))
