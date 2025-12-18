# continue dan pass

# pass -. dia befungsi sebagai dummy (pengisi sementara),tidak akan di eksekusi

# angka = 0

# while angka<5 :

#     angka += 1 
#     if angka == 3:
#         pass # ini tidak dieksekusi

#     print(angka)

# continue

angka = 0

print(f"angka sekarang -> {angka}")

while angka < 5:
    angka += 1
    print(f"angka sekarang{angka}")# aksi 1

    if angka == 3:
        print("nice")
        continue # akan membuat loop meluncat ke aksi selanjutnya

    print("halo")# aksi 2

print("finish")