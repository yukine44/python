## GLOBAL DAN LOKAL SCOPE
nama_global = "otong" # variable global
# akses variable global dalam fungsi
def fungsi():
    print(f"fungsi menampilkan {nama_global}")

fungsi()

# akses variable global dalam loop 
for i in range(0,5):
    print(f"loop {i} - {nama_global}")

# percabangan
if True:
    print(f"if menampilkan {nama_global}")

## VARIABLE LOCAL SCOOP
def fungsi2():
    nama_lokal = "ucup" # variable lokal scope (di dalam def)

fungsi2()

# contoh 1
def say_otong():
    print(f"hello {nama}")

nama = "otong"
say_otong()# harus setelah nama

# contoh 2
angka = 0
name = "ucup"
def ubah_angka(nilai_baru, nama_baru):
    global angka # fungsi ini mendapat akses merubah angka
    global name
    name = nama_baru
    angka = nilai_baru

print(f"sebelum{angka,name}")
ubah_angka(10,"otong")
print(f"sebelum{angka,name}")

# contoh 3:
angka = 0

for i in range(0,5):
    angka += 1
    angka_dummy = 0

print(angka)
print(angka_dummy)

if True:
    angka = 10
    angka_dummy = 10
    
print(angka)
print(angka_dummy)