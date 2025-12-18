# modu matematika dengan import

from matematika55 import tambah as add
from matematika55 import kali as k
from matematika55 import pangkat as buba
import matematika55 as math
hasil_tambah = add(1,2,3,4,5)
print(f"hasil tambah = {hasil_tambah}")

hasil_kali = k(1,2,3,4,5)
print(f"hasil kali = {hasil_kali}")

hasil_pangkat_3 = buba(3)
print(f"hasil pangkat 3  = {hasil_pangkat_3(3)}")

hasil_kali = math.kali(1,2,3,4,5)
print(f"hasil kali = {hasil_kali}")