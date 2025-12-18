#latihan konfersi satuan temperature

#program konversi celcius ke satuan lain

print("\nPROGRAM KONVERSI TEMPERATURE\n") 

celcius = float(input('masukan suhu dalam celcius : '))
print("suhu adalah",celcius, "celcius")

# reamur 
reamur = (4/5) * celcius
print("suhu dalam reamur adalah",reamur, "reamur")

# fahrenheit
fahrenheit = ((9/5) * celcius ) + 32
print("suhu dalam fahrenheit adalah",fahrenheit, "fahrenheit")

# kelvin
kelvin = celcius + 273
print("suhu dalam kelvin adalah",kelvin, "kelvin")

# farenheit to kelvin
print("\nfahrenheit to kelvin\n")
fahrenheit = float(input('masukan suh data fahrenheit'))

celcius = (5/9)*(fahrenheit-32)
kelvin = celcius + 273
print("suhu dalam kelvin adalah",kelvin,"kelvin")

# kelvin to fahrenheit
print("\kelvin to fahrenheit\n")
kelvin = float(input('masukan suh data kelvin'))

celcius = kelvin - 273
fahrenheit = ((9/5)*celcius) + 32
print("suhu dalam fahrenheit adalah",fahrenheit,"fahrenheit")