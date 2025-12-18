# latihan 
# kalkulator sederhana 
# percabangannya
print(20*"=")
print("kalkulator sederhana")
print(20*"=" + "\n")

angka_1 = float(input("masukan angka 1 ="))
operator = input("operator (+,-,*,/) :")
angka_2 = float(input("masukkan angka 2 = "))

#percabangannya

if operator == "+":
    hasil = angka_1 + angka_2
    print(F'hasilnya adalah {hasil}')
elif operator == "-":
    hasil = angka_1 - angka_2
    print(F'hasilnya adalah {hasil}')
elif operator == "*" or operator == "x":
    hasil = angka_1 * angka_2
    print(F'hasilnya adalah {hasil}')
elif operator == "/":
    hasil = angka_1 / angka_2
    print(F'hasilnya adalah {hasil}')
else:
    print("isi dengan angka yang sudah di tentukan")

print("akhir program")