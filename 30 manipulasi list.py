# 
data_angka = [1,5,1,4,3,2,4,3,2,3,7,8,9,0]

print(f"data angkka = \n{data_angka}")

# count data 

jumlah_data_4 = data_angka.count(4)
jumlah_data_3 = data_angka.count(3)

print(f"jumlah angka 4 = {jumlah_data_4}")
print(f"jumlah angka 3 = {jumlah_data_3}")

# ambil posisi data

data = ["ucup","otong","dudung","ujang"]

print(f"data = {data}")

index_dudung = data.index("dudung")
index_ujang = data.index("ujang")
print(f"index si dudung = {index_dudung}")
print(f"index si ujang = {index_ujang}")

# mengurutkan list 
print(F"data angka sebelum sort = \n{data_angka}")
data_angka.sort()
print(f"data angka sort{data_angka}")

print(f"data = {data}")
data.sort()
print(f"data sort = {data}")

# balik list nya
data_angka.reverse()
data.reverse()
print(f"data di reverse = \{data_angka} \n{data}")