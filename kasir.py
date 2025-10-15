# Program Kasir Sederhana
print("=== Program Kasir Sederhana ===")

# Input data barang
nama_barang = input("Masukkan nama barang: ")
harga = float(input("Masukkan harga barang: Rp "))
jumlah = int(input("Masukkan jumlah barang: "))

total = harga * jumlah

# Cek diskon 10% kalau total > 500000
if total > 500000:
    diskon = total * 0.1
    total_bayar = total - diskon
    print("\nSelamat! Anda mendapatkan diskon 10%")
else:
    diskon = 0
    total_bayar = total

#Tampilkan struk belanja
print("\n===== STRUK BELANJA =====")
print(f"Nama Barang : {nama_barang}")
print(f"Harga Satuan: Rp{harga:,.0f}")
print(f"Jumlah      : {jumlah}")
print(f"Subtotal    : Rp{total:,.0f}")
print(f"Diskon      : Rp{diskon:,.0f}")
print(f"Total Bayar : Rp{total_bayar:,.0f}")
print("==========================")