# Program kasir sederhana
print("=== Kasir Sederhana ===")
items = []

while True:
    name = input("Masukkan nama barang (atau 'selesai' untuk mengakhiri): ")
    if name.lower() == "selesai":
        break
    price = float(input(f"Masukkan harga untuk {name}: "))
    quantity = int(input(f"Masukkan jumlah untuk {name}: "))
    
    item = {"nama": name, "harga": price, "jumlah": quantity, "total": price * quantity}
    items.append(item)

print("\n=== Daftar Belanja ===")
grand_total = 0
for item in items:
    print(f"{item['nama']} - {item['jumlah']} x Rp{item['harga']} = Rp{item['total']}")
    grand_total += item["total"]

print(f"\nTotal Bayar: Rp{grand_total}")
uang_dibayar = float(input("Masukkan uang yang dibayar: "))
kembalian = uang_dibayar - grand_total

if kembalian < 0:
    print("Uang yang Anda bayar kurang!")
else:
    print(f"Kembalian: Rp{kembalian}")
    