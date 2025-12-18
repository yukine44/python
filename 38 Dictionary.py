# operator dictionary

data_dict = {
    "cup":"ucup surucup",
    "tong":"otong",
    "dung":"dudung",
}

#panjang dictionary
LENDICT = len(data_dict)
print(f"panjang dictionary: {LENDICT}")

# MENGECEK key exist atau tidak
KEY = "cup"
CHEKKEY = KEY in data_dict
print(f"apakah {KEY} ada di data_dict: {CHEKKEY}")

# mengakses value (read) dengan get
print(data_dict["cup"])
print(data_dict.get("cup"))
print(data_dict.get("kis","key tidak di temukan"))# cek key dengan messege

# mengupdate data
data_dict["cup"] = "ucup su"
print(data_dict)
data_dict["sep"] = "asep"
print(data_dict)

data_dict.update({"cup":"ucup surucup"})
print(data_dict)
data_dict.update({"faqih":"faqihza"}) # kalau tidak ada dia akan menambah sendiri/add
print(data_dict)

# mendelete data pada dictionary
del data_dict["faqih"]
print(data_dict)
