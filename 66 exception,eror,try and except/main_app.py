# exception akan terjadi saat program 
# mengalami eror saat runtime

# contoh sederhana untuk menangkap exception

from math import nan

# input_user = int(input("Masukkan angka: "))
# hasil = nan  # inisialisasi dengan NaN

# try:
#     hasil = 10 / input_user
# except:
#     print("Terjadi kesalahan, pastikan input adalah angka yang valid dan tidak nol.")

# print(f"hasil = {hasil}")

# contoh di aplikasi

while True:
    angka = int(input("Masukkan angkapembagi: "))
    try:
        hasil = 10 / angka
        print(f"hasil {angka} di bagi 10 adalah = {hasil}")
        is_done = input("Apakah Anda ingin mencoba lagi? (y/n): ")
        if is_done == 'n':
            break
    except:
        print("pembagi nol, silakan masukkan angka yang valid.")

print("akhir dari program")

# contoh aplikasi untuk membuat file.txt
try:
    with open("data.txt", "r") as file:
        print(file.read())
except:
    print("File tidak ditemukan, membuat file baru...")
    with open("data.txt", "w" , encoding="utf-8") as file:
        file.write("Ini adalah file baru yang dibuat karena file tidak ditemukan.")

print("Akhir dari program membuat file.txt")

