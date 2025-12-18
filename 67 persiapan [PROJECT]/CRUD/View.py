from . import operasi


def delete_console():
    read_console()
    while True:
        print("silahkan pilih nomor buku yang akan di hapus")
        no_buku = int(input("Nomor Buku : "))
        data_buku = operasi.read(index=no_buku)

        if data_buku:
            data_break = data_buku.split(",")
            pk = data_break[0]
            data_add = data_break[1]
            penulis = data_break[2]
            judul = data_break[3]
            tahun = data_break[4][:-1]


        # data yang ingin di update
        print("\n"+"="*100)
        print('silahkan pilih data yang ingin anda ubah')
        print(f"1. judul ({judul:40})")
        print(f"2. penulis ({penulis:40})")
        print(f"3. tahun ({tahun:4})")
        is_done = input("Yakin akan di hapus ? (y/n): ")
        if is_done == "y" or is_done == "Y":
              operasi.delete(no_buku)
              break
    else:
        print("Nomor buku tidak ditemukan, silahkan coba lagi")

    print("Data berhasil di hapus")

  


def update_console():
    read_console()
    while True:
        print("silahkan pilih nomor buku yang akan di update")
        no_buku = int(input("Nomor Buku : "))
        data_buku = operasi.read(index=no_buku)

        if data_buku:
            break
        else:
            print("Nomor buku tidak ditemukan, silahkan coba lagi")

    data_break = data_buku.split(",")
    pk = data_break[0]
    data_add = data_break[1]
    penulis = data_break[2]
    judul = data_break[3]
    tahun = data_break[4][:-1]  # Remove newline character

    while(True):
        # data yang ingin di update
        print("\n"+"="*100)
        print('silahkan pilih data yang ingin anda ubah')
        print(f"1. judul ({judul:40})")
        print(f"2. penulis ({penulis:40})")
        print(f"3. tahun ({tahun:4})")
        
        # memilih mode untuk update
        user_option = input("pilih data [1,2,3]: ")
        print("\n"+"="*100)
        match user_option:
            case "1":
                judul = input("Masukkan judul baru\t: ")
            case "2":
                penulis = input("Masukkan penulis baru\t: ")
            case "3":
                while(True):
                    try:
                        tahun = int(input("Tahun\t: "))
                        if len(str(tahun)) == 4:
                         break
                        else:
                           print("tahun harus angka, silahkan masukan tahun lagi (yyyy)")    
                    except:
                      print("tahun harus angka, silahkan masukan tahun lagi (yyyy)")
            case _:print("Pilihan tidak valid, silahkan coba lagi")
        
        print("data baru anda")
        print(f"1. judul\t:({judul:40})")
        print(f"2. penulis\t: ({penulis:40})")
        print(f"3. tahun\t: ({tahun:4})")
        is_done = input("Apakah data sesuai ? (y/n): ")
        if is_done == "y" or is_done == "Y":
            break

    operasi.update(no_buku, pk, data_add, tahun, judul, penulis)


def create_console():
    print("\n\n"+"="*100)
    print("Silahkan tambah data buku\n")
    penulis = input("Penulis\t: ")
    judul = input("Judul\t: ")
    while(True):
        try:
            tahun = int(input("Tahun\t: "))
            if len(str(tahun)) == 4:
                break
            else:
                print("tahun harus angka, silahkan masukan tahun lagi (yyyy)")    
        except:
            print("tahun harus angka, silahkan masukan tahun lagi (yyyy)")

    operasi.create(tahun,judul,penulis)
    print("\nBerikut adalah data baru anda")
    read_console()

def read_console():
    data_file = operasi.read()

    index = "No"
    judul = "Judul"
    penulis = "Penulis"
    tahun = "Tahun"

    # header
    print("\n"+"="*100)
    print(f"{index:4} | {judul:40} | {penulis:40} | {tahun:5}")
    print("-"*100)
    
    # Data
    for index,data in enumerate(data_file):
        data_break = data.split(",")
        pk = data_break[0]
        date_add = data_break[1]
        penulis = data_break[2]
        judul = data_break[3]
        tahun = data_break[4]
        print(f"{index+1:4} | {judul:.40} | {penulis:.40} | {tahun:4}",end="")


    # Footer
    print("="*100+"\n")