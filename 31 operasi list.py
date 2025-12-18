## teknik menduplikat list

a = ["Ucup","Otong","Dudung"]
print(f"a = {a}")

b = a
print(f"b = {b}")

# kita akan merubah member dari a

# ini akan merubah kedua list
a[1] = "michael"
b.sort
print(f"a = {a}")
print(f"b = {b}")

# addres dari kedua list a dan b
print(f"addres a = {hex(id(a))}")
print(f"addres a = {hex(id(b))}")

# menduplikat list dengan copy

print("membuat list c dengan a.copy()")
c = a.copy()
print(f"addres a = {hex(id(a))}")
print(f"addres b = {hex(id(b))}")
print(f"addres c = {hex(id(c))}")

print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")

print("kita ubah data 0")
c[0] = "Dadang"
print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")

print("kita ubah data 1")
c[1] = "Otong"
print(f"a = {a}")
print(f"b = {b}")
print(f"c = {c}")
