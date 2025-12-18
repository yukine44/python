# looping dictionary

teman_teman = {
    "key":"value",  
    "cup":"ucup",
    "tong":"otong",
    "dung":"dudung",
    "sep":"asep",
    "cuy":"ucuy",
}

friends = teman_teman.copy()
print (f"teman-teman: {teman_teman}\n")
print(f"friends: {friends}\n")

teman_teman["cup"]="ucup si keren"
print(f"teman-teman: {teman_teman}\n")
print(f"friends: {friends}\n")

# pop dictionary
data_asep = friends.pop("sep")
print(f"data_asep : {data_asep}\n")
print(f"friends: {friends}\n")

# popitem dictionary
dataterakhir = friends.popitem()
print(f"dataterakhir: {dataterakhir}\n")
print(f"friends: {friends}\n")