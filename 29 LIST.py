## OPERASI
# index  0(-3)  1(-2)    2(-1)
data = ["ucup","otong","dudung"]

# mengambil data dari list ini
data_0 = data[0]
print(f"data pertama (index 0) = {data_0}")

data_terakhir = data[-1]
print(f"data terakhir adalah = {data_terakhir}")

data_ucup = data[-3]
print(f"data ucup {data_ucup}")

# mengambil info jumlah data dalam list
panjang_data = len(data)
print(f"pangjang data = {panjang_data}")

## manipulasi data list

# menambahkan item pada list sesuai posisi
print(f"data sebelum di tambah =\n{data}")

# menambah di depan
data.insert(1,"asep")
print(f"data sesudah di tambah = \n{data}")

# menambah di akhir
data.append("jajang")
print(f"data ditambah lagi\n{data}")

# menambah list dengan list
data_baru = ["ujang","usep","dadang"]
data.extend(data_baru)
print(f"data gabungan = \n{data}")

# merubah data
# kita ubah data 2
data[2] = "michael"
print(f"data rubah = \n{data}")

# mengremove data
data.remove("ujang") # yang di remove harus sesuai
print(f"data remove = \n{data}")

# meremove data paling akhir
data_akhir = data.pop()
print(f"data remove akhir = \n{data}")

print(data_akhir)