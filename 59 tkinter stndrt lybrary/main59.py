# GUI -> Graphical user interface

import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo

# init
window = tk.Tk()
window.configure(bg='lightblue')
window.geometry("300x200")
window.title("Sapa dia")
window.resizable(False, False)

# Variabel untuk menyimpan input pengguna
# StringVar adalah variabel yang digunakan untuk menyimpan string
NAMA_BELAKANG= tk.StringVar()
NAMA_DEPAN= tk.StringVar()

def tombol_click():
    '''fungsi ini akan dijalankan ketika tombol ditekan'''
    pesan = f"Halo {NAMA_DEPAN.get()} {NAMA_BELAKANG.get()}dkfvksevrfuseyrfuybges yubgcewrgbycixaegukyfgcefnaxfekgwc ygbeybgxwybuegicgberbc gwegiqew"
    showinfo(title="Hellooo World",message=pesan)

#frame input 
input_frame = ttk.Frame(window)
#Penempatan Grid, Pack, Place
input_frame.pack(padx=10,pady=10,fill="x",expand=True)

# komponen-komponen
#1. Label Nama depan
#Label adalah komponen yang digunakan untuk menampilkan teks statis
nama_depan_label = ttk.Label(input_frame,text="Nama Depan:")
nama_depan_label.pack(padx=10,fill="x",expand=True)
#2. Entry nama depan
#Entry adalah komponen yang digunakan untuk menerima input teks dari pengguna
nama_depan_entry = ttk.Entry(input_frame,textvariable=NAMA_DEPAN)
nama_depan_entry.pack(padx=10,fill="x",expand=True)
#3. Label Nama belakang
#Label adalah komponen yang digunakan untuk menampilkan teks statis
nama_belakang_label = ttk.Label(input_frame,text="Nama belakang:")
nama_belakang_label.pack(padx=10,fill="x",expand=True)
#4. Entry nama belakang
#Entry adalah komponen yang digunakan untuk menerima input teks dari pengguna
nama_belakang_entry = ttk.Entry(input_frame,textvariable=NAMA_BELAKANG)
nama_belakang_entry.pack(padx=10,fill="x",expand=True)
#5. TOMBOL
tombol_sapa = ttk.Button(input_frame,text="Sapa!",command=tombol_click)
tombol_sapa.pack(fill="x",expand=True,padx=10,pady=10)
#mainloop window
#mainloop adalah fungsi yang akan menjalankan aplikasi GUI
window.mainloop()