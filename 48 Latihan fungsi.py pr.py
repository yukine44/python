'''latihan fungsi'''

import os
'''
# program menghitung luas dan keliling persegi panjang
# Membuat header program

# MENGAMBIL INPUT USER
LEBAR = int(input("Masukan nilai lebar : "))
PANJANG =  int(input("Masukan nilai panjang : "))

# program menghitung luas
LUAS = PANJANG*LEBAR
KELILING = 2*(PANJANG+LEBAR)

# tampilkan hasilnya
print(F"hasil perhitungan luas = {LUAS}")
print(F"hasil perhitungan luas = {KELILING}")'''

def header():
    '''fungsi header'''
    os.system("cls")
    print(F"{'PROGRAM MENGHITUNG LUAS':^40}")
    print(F"{'DAN KELILING PERSEGI PANJANG':^40}")
    print(f"{'-'*40:^40}")    

# MENGAMBIL INPUT USER
def input_user():
    '''fungsi input user'''
    lebar = int(input("Masukan nilai lebar : "))
    panjang =  int(input("Masukan nilai panjang : "))

    return lebar,panjang

def hitung_luas(lebar,panjang):
    '''fungsi luas'''
    return lebar*panjang

def hitung_keliling(lebar,panjang):
    return 2*(lebar+panjang)

def display(message,value):
    '''fungsi display'''
    print(f"hasil perhitungan {message} = {value}")

def display_opsi0():
    LEBAR,PANJANG = input_user()
    LUAS = hitung_luas(LEBAR,PANJANG)
    display('Luas', LUAS)

def display_opsi1():
    LEBAR,PANJANG = input_user()
    KELILING = hitung_keliling(LEBAR,PANJANG)
    display('Keliling', KELILING)

def display_opsi2():
    LEBAR,PANJANG = input_user()
    KELILING = hitung_keliling(LEBAR,PANJANG)
    LUAS = hitung_luas(LEBAR,PANJANG)
    display('Keliling', KELILING)
    display('Luas', LUAS)


    # Program Utamanya
while True:
    header()
    opsi = input('Pilih Opsi Perhitungan (0 = Luas, 1 = Keliling, 2 = Keduanya): ')
    if opsi == '0':
        display_opsi0()
    elif opsi == '1':
        display_opsi1()
    elif opsi == '2':
        display_opsi2()
    else:
        print('Guoblok Maneh?')

    isContinue = input("apakah lanjut (y/n)? ")
    if isContinue == "n":
        break
print("Program selesai, terima kasih")