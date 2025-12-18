# looping dictionary

teman_teman = {
    "cup":"ucup",
    "tong":"otong",
    "dung":"dudung",
    "sep":"asep",
    "cuy":"ucuy",
}

# looping firts try (yang keluar adalah key nya)

for teman in teman_teman:
    print(teman)

# operator untuk mengambil item / iteraables
keys = teman_teman.keys()
print(keys)

for key in teman_teman.keys():
    print(teman_teman.get(key))

values = teman_teman.values()
print(values)

for value in teman_teman.values():
    print(value)

items = teman_teman.items()
print(items)
