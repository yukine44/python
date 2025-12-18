# lambda fuction 

def f_kuadrat(angka):
    return angka**2

print(f"hasil fungsi f_kuadrat = {f_kuadrat(3)}")

# coba dengan lambda 
# output lambda = lambda argument: expresion
kuadrat = lambda angka:angka**2
print(f"hasil lambda kuadrat = {kuadrat(5)}")

pangkat = lambda num,pow : num**pow
print(f"hasil lambda pangkat = {pangkat(4,2)}")

# kegunaan
# sorting untuk list biasa
data_list = ["otong","dudung","ucup"]
data_list.sort
print(f"sorted list = {data_list}")

# sorting pakai panjang 
def panjang_nama(nama):
    return len(nama)
data_list.sort(key=len)
print(f"sorted list by panjang nama = {data_list}")

# short pakai lamabda
data_list = ["otong","dudung","ucup"]
data_list.sort(key=lambda nama:len(nama))
print(f"sorted list by panjang nama = {data_list}")

# filter
data_angka = [1,2,3,4,5,6,7,8,9]
def kurang_dari_lima(angka):
    return angka < 5
data_angka_baru =  list(filter(kurang_dari_lima,data_angka))
print(data_angka_baru)
data_angka_baru = list(filter(lambda x:x<7,data_angka))
print(data_angka_baru)

# kasus genap
data_genap = list(filter(lambda x:(x%2==0),data_angka))
print(data_genap)

# ganjil 
data_ganjil = list(filter(lambda x:(x%2!=0),data_angka))
print(data_ganjil)

# kelipatan 3
data_3 = list(filter(lambda x:(x%3==0),data_angka))
print(data_3)

# anonymous fuction
# currying -> haskell curry
def pangkat(angka,n):
    hasil = angka**n

data_hasil = pangkat(5,2)
print(f"fungsi biasa = {data_hasil}")

# dengan currying menjadi
def pangkat(n):
    return lambda angka:angka**n

pangkat2 = pangkat(2)
print(f"pangkat2 = {pangkat2(5)}")
pangkat3 = pangkat(3)
print(f"pangkat3 = {pangkat3(3)}")
print(f"pangkat bebas = {pangkat(4)(5)}")