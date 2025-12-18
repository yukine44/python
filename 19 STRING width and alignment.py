# width and multiline

# data

data_nama = "ucup Surucup"
data_umur = 17
data_tinggi = 150.1
data_nomor_sepatu = 44

# STRING
data_string = f"nama = {data_nama}, umur = {data_umur}, tinggi = {data_tinggi}, sepatu {data_nomor_sepatu}"
print(5*"="+"DATA STRING"+5*"=")
print(data_string)

#MULTILINE(dengan menggunakan enter, newline, \n)
data_string = f"nama = {data_nama}, \numur = {data_umur}, \ntinggi = {data_tinggi}, \nsepatu {data_nomor_sepatu}"
print("\n"+5*"="+"STRING MULTILINE"+5*"=")
print(data_string)

#STRING MULTILINE (KUTIP TRIPLETS)
data_string = f"""
nama = {data_nama}
umur = {data_umur}
tinggi = {data_tinggi}
sepatu = {data_nomor_sepatu}
"""
print("\n"+5*"="+"STRING MKUTIP"+5*"=")
print(data_string)

# mengatur lebar 
data_string = f"""
nama   = {data_nama}
nama   = {data_nama:.5}
umur   = {data_umur}
tinggi = {data_tinggi}
sepatu = {data_nomor_sepatu}
"""
print("\n"+5*"="+"STRING MKUTIP"+5*"=")
print(data_string)