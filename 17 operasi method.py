# operator dalam bentuk methods
## merubah case dari string

# merubah smeua ke upper case
salam = "bro!"
print("normal = " + salam)
salam = salam.upper()
print("upper = " + salam)

# merubah smeua ke lower case
alay = "aKu KeCe abieeezZZZzzz"
print("normal = " + alay)
alay = alay.lower()
print("lower = " + alay)

## pengecekan dengan isX method

# contoh pengecekan lower case
salam = "halo"
apakah_lower = salam.islower() # hasilnya boolean
print (salam + " is lower = " + str(apakah_lower))
apakah_upper = salam.isupper() # hasilnya boolean
print (salam + " is upper = " + str(apakah_upper))

# isalpha() <--- untuk mengecek semuanya huruf
# isalnum() <--- untuk huruf dan angka
# isdecimal() <--- angka saja
# isspace() <--- spasi ,tab , newline \n
# istitle() <--- semua kata dimulai dengan huruf besar

judul = "It Is Okay Not To Be Orkay"
cek_judul = judul.istitle() # hasil boolean

print(judul + " is title = " + str(cek_judul))

## cek kompenen starswith() endwith() <--- keren
cek_start= ("qwerty my word").startswith("qwerty")
print("start with qwerty = " + str(cek_judul))

cek_end = "qwerty my word".endswith("word")
print("end with word= " + str(cek_end))

## penggabungan komponen join() split()
pisah = ['aku','sayang','kamu']
gabung = ','.join(pisah)
print (pisah)
print(gabung)

gabung = ' '.join(pisah)
print(gabung)

gabung = ' ehm '.join(pisah)
print(gabung)

gabung = "akuehmsayangehmkamu"
print(gabung.split('ehm'))

# alokasi karakter rjust(), ljust(), centre()

kanan= "kanan".rjust(10)
print("'"+kanan+"'")
kiri= "kiri".ljust(10,"*")
print("'"+kiri+"'")
tengah= "tengah".center(20,"?")
print("'"+tengah+"'")

# kebalikanya -> strip()
tengah = tengah.strip("?") # menghilangkan tanda
print("'"+tengah+"'")

kanan = kanan.strip(" ")
print("'"+kanan+"'")

tes_capitalize = "ayam goreng enak"# Membuat karakter pertama di string menjadi uppercase
cek_hasil = tes_capitalize.capitalize()
print(cek_hasil)

tes_casefold = "außen IS AN GERMAN WORD"# <-- sama dengan lower()
#bedanya, casefold() mengkonversi karakter tidak umum menjadi lowercase karakter umum Contoh  : 'ß' (german) = menjadi 'ss
cek_hasil = tes_casefold.casefold()
print(cek_hasil)

tes_swapcase = "Ayam Goreng Suharti" #Uppercase jadi lowercase dan kebalikannya
cek_hasil = tes_swapcase.swapcase()
print(cek_hasil)

tes_expandtabs = "Ayam\tGoreng\tSuharti"#Mengatur lebar tab (\t)
cek_hasil = tes_expandtabs.expandtabs(100)
print(cek_hasil)

