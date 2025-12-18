# 1. mode write 
# dia akan membuat fie baru jika tidak ada
# lalu akan menimpa atau overwrite file yang sudah ada

with open("data_1.txt",'w',encoding="utf-8") as file:
    file.write("Anang marsunang")

with open("data_1.txt",'w',encoding="utf-8") as file:
    file.write("tertimpa")

# 2. mode append
# dia akan menambahkan data di akhir file

with open("data_2.txt",'a',encoding="utf-8") as file:
    file.write("jon si jhonny\n")# jika dengan a akan menambahkan data di akhir file

with open("data_2.txt",'a',encoding="utf-8") as file:
    file.write("ucup surucup\n")

with open("data_2.txt",'a',encoding="utf-8") as file:
    file.write("tambah lagi append\n")

# 3. mode r+
with open("data_3.txt",'w',encoding="utf-8") as file:
    file.write("data ke 3\n")

with open("data_3.txt",'r+',encoding="utf-8") as file:
    file.write("baris pertama\n")  # akan menimpa data pertama
    file.write("baris kedua\n")    # akan menambahkan data di akhir file
    file.write("baris ketiga\n")  # akan menambahkan data di akhir file

with open("data_3.txt",'r+',encoding="utf-8") as file:
    data = file.read()
    print(data)

with open("data_3.txt",'r+',encoding="utf-8") as file:
    file.write("human\n")  # akan menimpa isi text sesuai dengan panjang data yang ada