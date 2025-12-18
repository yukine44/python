## tutorial membaca file external

print(3*"=", " Membaca File txt", 3*"=")
file = open("data.txt", "r")

print(f"status read : {file.readable()}")
print(f"status write : {file.writable()}")

## baca seluruh file
print(file.read()) 

## baca perbaris
#print(file.readline(), end="") # end="" untuk menghilangkan newline,baca baris pertama
#print(file.readline(), end="") # baca baris kedua

## baca semua baris sebagai list    
#print(file.readlines()) # baca semua baris sebagai list

print(f"apakah file sudah diclose? = {file.closed}")
#file.close() # menutup file
print(f"apakah file sudah diclose? = {file.closed}")

## salah satu teknik membaca file di python `with`
print("\n",3*"=", " Membaca File txt dengan with", 3*"=")

with open("data.txt", "r") as file:
    conten = file .readline()
    print(conten, end="")
    print(f"apakah file sudah diclose? = {file.closed}")

print(f"apakah file sudah diclose? = {file.closed}")