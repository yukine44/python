'''Program data mahasiswa menggunakan dictionary'''
import datetime
import os
import string
import random

# template dict mahasiswa
mahasiswa_temlpate = {
    'nama':'nama',
    'nim':'000000',
    'sks_lulus':0,
    'lahir':datetime.datetime(1111,1,1)
}

data_mahasiswa = {}

while True:
    os.system("cls")
    #os.system("clear") # untuk linux
    print(f"{'SELAMAT DATANG':^20}")
    print(f"{'DATA MAHASISWA':^20}")
    print("-"*20)    

    mahasiswa = dict.fromkeys(mahasiswa_temlpate.keys())    

    mahasiswa['nama'] = input("Nama Mahasiswa:")
    mahasiswa['nim'] = input("NIM Mahasiswa:")
    mahasiswa['sks_lulus'] = int(input("SKS LULUS : "))
    TAHUN_LAHIR = int(input('Tahun lahir (YYYY): '))
    BULAN_LAHIR = int(input('bulan lahir (1-12): '))
    TANGGAL_LAHIR = int(input('Tanggal lahir (1-31): '))
    mahasiswa['lahir'] = datetime.datetime(TAHUN_LAHIR,BULAN_LAHIR,TANGGAL_LAHIR)

    KEY = ''.join((random.choice(string.ascii_uppercase) for i in range(6)))
    data_mahasiswa.update({KEY:mahasiswa})

    print(f"\n{'KEY':<6} {'nama':<17} {'NIM':<8} {'SKS':<10} {'lahir':<10}")
    print("-"*60)

    for key in data_mahasiswa:
     data = data_mahasiswa[key]
     NAMA = data_mahasiswa[KEY]['nama']
     NIM  = data_mahasiswa[KEY]['nim']
     SKS = data_mahasiswa[KEY]['sks_lulus']

     LAHIR = data_mahasiswa[KEY]['lahir'].strftime("%x")

     print(f"{KEY:<6} {NAMA:<17} {NIM:<8} {SKS:<3} {LAHIR:<10}")

    is_done = input("\nTambahkan data lagi? (y/n): ").lower()
    if is_done == 'n':
     break

print("\nAkhir dari program, arigatou")