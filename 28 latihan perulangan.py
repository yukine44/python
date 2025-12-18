while buat_ketupat(ukuran):
    # Bagian atas ketupat
    for i in range(1, ukuran + 1, 2):
        spasi = (ukuran - i) // 2
        print(' ' * spasi + '*' * i)
    
    # Bagian bawah ketupat
    for i in range(ukuran - 2, 0, -2):
        spasi = (ukuran - i) // 2
        print(' ' * spasi + '*' * i)

# Contoh penggunaan dengan ukuran 7
ukuran = 15  # Harus bilangan ganjil
print("Bentuk ketupat dengan ukuran", ukuran)
buat_ketupat(ukuran)