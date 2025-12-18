'''fungsi dengan argumen'''
'''
def nama_fungsi(argument):
    badan fungsi
'''


def hello_world(nama):
    '''fungsi hello world menerima input dengan fariable nama'''
    print(f"Selamat datang dunia wahai {nama}")

hello_world("ucup")

# program tambah
def tambah(angka_1,angka_2):
    hasil = angka_1 + angka_2
    print(f"{angka_1} + {angka_2} = {hasil}")

tambah(1,5)
tambah(100000,1)

def say_hi(list_peserta):
    '''fungsi say_hi'''
    data_peserta = list_peserta.copy()
   
   
    for peserta in data_peserta:
        print(f"Yang terhormat {peserta}")

anggota_boyband = ["Ucup","Otong","Dudung\n"]

say_hi(anggota_boyband)


def say_hi(list_peserta):
    '''fungsi say_hi'''
    data_peserta = list_peserta.copy()  # Salin list
    data_peserta[1] = "asyep"  # Modifikasi salinannya
    for peserta in data_peserta:
        print(f"Yang terhormat {peserta}")

anggota_boyband = ["Ucup","Otong","Dudung"]
say_hi(anggota_boyband)  # Kirim seluruh list