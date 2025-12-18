import numpy as np

list_a = [1, 2, 3, 4]
vector_a = np.array([1, 2, 3, 4])

print(list_a)
print(f"List_a = {list_a}")
#print(list_a**2)  --> akan gagal karena list tidak mendukung operasi pangkat
print(f"Vector_a = {vector_a}")
print(f"a pangkat 2 = {vector_a**2}")
print(f"a kali 5 = {vector_a*5}")

matrix_b = np.array([[1, 2], [3, 4]])
print(f"Matrix_b = \n{matrix_b}")
print(f"Matrix_b pangkat 2 = \n{matrix_b**2}")
print(f"Matrix_b kali 2 = \n{matrix_b*2}")

zeros_c = np.zeros((2, 2))
print(f"zeros_c = \n{zeros_c}")

ones_d = np.ones((2, 2))
print(f"ones_d = \n{ones_d}")

jumlah = matrix_b + matrix_b**2 + ones_d
print(f"Jumlah = \n{jumlah}")