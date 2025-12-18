# __main__ adalah top level code environment untuk aplikasi ini

# __name__ = '__main__' adalah kondisi yang digunakan untuk menentukan apakah file 
# ini dijalankan sebagai program utama atau diimpor sebagai modul.

## __name__ pada file program utama
# Jika file ini dijalankan sebagai program utama, maka __name__ akan bernilai '__main__'.
print(f"nilai __name__ adalah: '{__name__}'")

## __name__ pada file eksternal
import fungsi


# contoh penggunaan __main__

# deklarasi
def fungsi_tambah(a:int,b:int) -> int:
    return a + b

# fungsi utama
if __name__ == '__main__':
    angka1 = 5
    angka2 = 10
    hasil = fungsi_tambah(angka1, angka2)
    print(f"Hasil penjumlahan {angka1} + {angka2} = {hasil}")

## impor package
import package