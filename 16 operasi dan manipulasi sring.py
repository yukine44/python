# operasi dan manipulasi string

# 1. menyambung string (concatenate)
nama_pertama = "ucup"
nama_tengah = "D"
nama_akhir = "Fame"

nama_lengkap = nama_pertama + " " + nama_tengah + "'" + nama_akhir
print(nama_lengkap)

# .2 menghitung panjang dari string 
panjang = len(nama_lengkap)
print("panjang dari " + nama_lengkap + " = " + str(panjang))

# operator untuk string 

# mengecek apakah ada komponen char atau string di string
d = "ucup"
status = d in nama_lengkap
print(d + " ada di " + nama_lengkap + " = " + str(status))

d = "ucup"
status = d not in nama_lengkap
print(d + " ada di " + nama_lengkap + " = " + str(status))

# mengulang string
print ("wk"*2)
print (2*"wk")

# indexing
print("index ke-0 : " + nama_lengkap[0])
print("index ke-2 : " + nama_lengkap[2])
print("index ke-(-1): " + nama_lengkap[-1])
print("index ke-(-3): " + nama_lengkap[-3])
print("index ke ke-[0:3]:" + nama_lengkap[0:4])# angka di akhir di tambah 1
print("index ke ke-[3:7]:" + nama_lengkap[3:8])
print("index ke ke-[0,2,4,6,8,10]:" + nama_lengkap[0:11:2])

# item paling kecil
print(" paling kecil : " + min (nama_lengkap))
print(" paling besar : " + max (nama_lengkap))

ascii_code = ord("'")
print("ASCII code untuk spasi adalah " + str(ascii_code))
data = 117
print("char untuk ASCII 117 adalah " + chr(data))
# .4 operator dalam bentuk method

data = "otong surotong pararotong"
jumlah = data.count("o")
print("jumlah o pada " + data + " = " + str(jumlah ))