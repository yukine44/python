# operasi komperasi
# setiap hasil dari operasi komperasi adalah boolean
# >,  <,  >=,  <==,  ==,  !=,  is,  is not

a = 4
b = 2

# lebih besar dari > 
print("======== LEBIH BESAR DARI(>)")
hasil = a > 3 
print(a,'>',3,'=',hasil)
hasil = b > 3 
print(b,'>',3,'=',hasil)
hasil = b > 2 
print(b,'>',2,'=',hasil)

# lebih kurang dari <
print("======== LEBIH KURANG DARI(<)")
hasil = a < 3 
print(a,'<',3,'=',hasil)
hasil = b < 3 
print(b,'<',3,'=',hasil)
hasil = b < 2 
print(b,'<',2,'=',hasil)

# lebih dari sama dengan>=
print("======== LEBIH DARI SAMA DENGAN(>=)")
hasil = a >= 3 
print(a,'>=',3,'=',hasil)
hasil = b >= 3 
print(b,'>=',3,'=',hasil)
hasil = b >= 2 
print(b,'>=',2,'=',hasil)

# kurang dari sama dengan <=
print("======== KURANG DARI SAMA DENGAN(<=)")
hasil = a <= 3 
print(a,'<=',3,'=',hasil)
hasil = b <= 3 
print(b,'<=',3,'=',hasil)
hasil = b <= 2 
print(b,'<=',2,'=',hasil)

# sama dengan (==)
print("======== SAMA DENGAN(==)")
hasil = a == 4
print(a,'==',4,'=',hasil)
hasil = b == 4
print(b,'==',4,'=',hasil)

# tidak sama dengan (!=)
print("======== TIDAK SAMA DENGAN(!=)")
hasil = a != 4
print(a,'!=',4,'=',hasil)
hasil = b != 4
print(b,'!=',4,'=',hasil)

# (IS) sebagai komperasi object identyty
print("======== OBJECT IDENTITY(is not)")
x = 5 # ini adlah assignment membuat object
y = 5
print('nilai x =',x,',id = ',hex(id(x)))
print('nilai y =',y,',id = ',hex(id(y)))
hasil = x is not 5
print('x is y=',hasil)

# (IS) sebagai komperasi object identyty
x = 5 # ini adlah assignment membuat object
y = 5
print('nilai x =',x,',id = ',hex(id(x)))
print('nilai y =',y,',id = ',hex(id(y)))
hasil = x is 5
print('x is y=',hasil)