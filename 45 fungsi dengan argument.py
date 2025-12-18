'''fungsi dengan kembalian'''

# template fungsi dengan kkembalian
# def nama_fungsi(argument):
#    badan fungsi
#    return output

# fungsi kuadrat

def kuadrat(input_angka):
    '''fungsi kuadrat'''
    output_kuadrat = input_angka**2
    return output_kuadrat

y = kuadrat(3)
print(y)
print(kuadrat(6))

z = 10 + kuadrat(7)
print(z)

def fungsi_tambah(angka_1,angka_2):
    '''fungsi return dengan multi input'''
    return angka_1 + angka_2

a = fungsi_tambah(10,8)

# fungsi dengan return banyak

def operasi_matematika(angka_1,angka_2):
    tambah = angka_1 + angka_2
    kurang = angka_1 - angka_2
    kali = angka_1 * angka_2
    bagi = angka_1 / angka_2

    return tambah,kurang,kali,bagi

k,l,m,n = operasi_matematika(9,5)
print(F"hasil tambah = {k}")
print(F"hasil kurang = {l}")
print(F"hasil kali = {m}")
print(F"hasil bagi = {n}")