
import datetime
import os
# fromkeys
# template dict mahasiswa
mahasiswa_temlate = {
    'nama':'nama',
    'nim':'000000',
    'sks_lulus':0,
    'lahir':datetime.datetime(1111,1,1)
}

data_mahasiswa = {}
os.system("cls")
#os.system("clear") # untuk linux
print(f"{'SELAMAT DATANG':^20}")
print(f"{'DATA MAHASISWA':^20}")
print("-"*20)

mahasiswa = dict.fromkeys(mahasiswa_temlate.keys())

mahasiswa['nama'] = input("Nama Mahasiswa:")
mahasiswa['nim'] = input("NIM Mahasiswa:")
mahasiswa['sks_lulus'] = int(input("SKS LULUS : "))
TAHUN_LAHIR = int(input('Tahun lahir (YYYY): '))
BULAN_LAHIR = int(input('bulan lahir (1-12): '))
TANGGAL_LAHIR = int(input('Tanggal lahir (1-31): '))
print(mahasiswa)