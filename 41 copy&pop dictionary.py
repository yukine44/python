
import datetime
mahasiswa1 = {
    'nama':'ucup',
    'nim':'190221001',
    'sks_lulus':130,
    'beasiswa':False,
    'lahir':datetime.date(2001,4,10)
}
mahasiswa2 = {
    'nama':'otong',
    'nim':'1902202',
    'sks_lulus':140,
    'beasiswa':True,
    'lahir':datetime.date(2002,10,10)
}
mahasiswa3 = {
    'nama':'asep',
    'nim':'190222003',
    'sks_lulus':100,
    'beasiswa':False,
    'lahir':datetime.date(2000,2,29)
}

data_mahasiswa ={
    'key1':mahasiswa1,
    'key2':mahasiswa2,
    'key3':mahasiswa3
}

print(f"{'KEY':<6} {'nama':<17} {'SKS':<3} {'Beasiswa':<9} {'lahir':<10}")
print("-"*50)

for mahasiswa in data_mahasiswa:
    KEY = mahasiswa

    NAMA = data_mahasiswa[KEY]['nama']
    NIM  = data_mahasiswa[KEY]['nim']
    SKS = data_mahasiswa[KEY]['sks_lulus']
    BEASISWA = data_mahasiswa[KEY]['beasiswa']
    LAHIR = data_mahasiswa[KEY]['lahir'].strftime("%x")

    print(f"{KEY:<6} {NAMA:<17} {SKS:<3} {BEASISWA:<9} {LAHIR:<10}")