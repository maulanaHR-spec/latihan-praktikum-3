def input_barang():
    nama = input("Nama barang: ")
    harga = int(input("Harga barang: "))
    jumlah = int(input("Jumlah barang: "))
    return nama, harga, jumlah
def hitung_total(harga, jumlah):
    return harga * jumlah
def cetak_struk(nama, harga, jumlah, total):
    print("=== STRUK BELANJA ===")
    print("Nama Barang:", nama)
    print("Harga:", harga)
    print("Jumlah:", jumlah)
    print("Total Bayar:", total)
nama, harga, jumlah = input_barang()
total = hitung_total(harga, jumlah)
cetak_struk(nama, harga, jumlah, total)
