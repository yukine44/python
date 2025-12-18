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

# program utama
while True:
    header()
    LEBAR,PANJANG = input_user()
    LUAS = hitung_luas(LEBAR,PANJANG)
    KELILING = hitung_keliling(LEBAR,PANJANG)

    # tampilkan hasilnya
    display("luas", LUAS)
    display("keliling", KELILING)

    isContinue = input("apakah lanjut y/n")
    if isContinue == "n":
        break

print("program slesai")
