import package
from package.matematika import sientific,basic
hasil_tambah = package.matematika.tambah(1,2,3,4,45)
print(f"hasil tambah = {hasil_tambah}")

hasil_fisika = package.fisika.gaya(4,45)
print(f"hasil fisika = {hasil_fisika}")

hasil_kali = basic.kali(4,45,2,5,3,5,1)
print(f"hasil kali = {hasil_kali}")

pangkat_3 = sientific.pangkat(4)
print(f"hasil pangkat 3 = {pangkat_3(5)}")