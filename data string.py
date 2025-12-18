data = "ini adalah string"
print(data)
print(type(data))

# 1. cara membuat string

''' 
   1. dengan menggunakan singgle quote '...'
'''

data ='menggunakan singgle quote'
print(data)

data = "menggunakan double quote"
print(data)

print('"halo dunia"')
print("'halo dunia'")
print("ayo sholat jum'at")

# 2. menggunakan tanda \ menjadi string

# membuat tanda ' menjadi string
print('mari sholat jum\'at')
print('g\'day, isn\'t it?')

# backslash
print("c:\\user\\Ucup")

# tab
print("ucup\t\t\otong, jauhan")

#backspace
print("ucup \botong,jadi deketan")

# newline
print("baris pertama.\nbaris kedua") # LF -> line feed
print("baris pertama.\rbaris kedua") # CR -> carrier return
print("baris pertama.\r\nbaris kedua") # CRLF -> line feed carriage return

# 3. string literal atau raw

# hati hati
print('C:\new folder') # akan salah pathnya

# menggunsksn raw string
print(r'C:\new folder')

# multiline literal string
print("""
nama : ucup
kelas : 10 sd
""")

# multiline literal string dan RAW
print(r"""
nama    : ucup
kelas   : 10 SD\new normal
website : www.ucup.com/newID
""")