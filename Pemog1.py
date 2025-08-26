#LIST
#Membuat List
my_list= [10, "pyhton", 3.14, True]
print(my_list)

#Menambahkan Elemen
my_list.append("Al")       #Fungsi append
print(my_list) 

#Menghapus Elemen 
my_list.remove(10) 

#Update Elemen 
my_list[1]= "Machine Learning"

#Menampilkan List Langsung 
isi_list = ['Machine Learning', 3.14, True,'Al']
print("Isi List:", my_list)

import array as arr
#ARRAY
#Membuat Array bertipe Integrer
my_array = arr.array('i',[1, 2, 3, 4, 5])

#Operasi Dasar
my_array.append(6)             #Tambah Elemen
my_array.remove(2)             #Hapus Elemen
my_array[0] = 10                 #Update Elemen

#Menampilkan Array
print("Isi array:", end=" ")
for x in my_array: 
    print(x, end=" ")
    
#List
my_list = [10, "Python", 3.14, True]   # campuran tipe data
my_list.append("AI")
print("List:", my_list)

#Array Dengan Modul Array
import array as arr
my_array = arr.array('i', [1, 2, 3, 4, 5])  # semua integer
my_array.append(6)
print("Array (module array):", my_array.tolist())

#Array Dengan NumPy
import numpy as np
np_array = np.array([1, 2, 3, 4, 5])
print("Numpy Array:", np_array)
print("Operasi aritmatika (+10):", np_array + 10)

#Random
random_arr = np.random.randint(0,10, size=(9,9))
print(random_arr)