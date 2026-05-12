import threading
import time
import math

# Task 1 : Menghitung kuadrat angka
def hitung_kuadrat():
    print("Task 1 dimulai: Menghitung kuadrat angka")
    
    for i in range(1, 6):
        hasil = i ** 2
        print(f"Kuadrat dari {i} = {hasil}")
        time.sleep(1)

    print("Task 1 selesai\n")


# Task 2 : Menghitung faktorial
def hitung_faktorial():
    print("Task 2 dimulai: Menghitung faktorial")

    for i in range(1, 6):
        hasil = math.factorial(i)
        print(f"Faktorial dari {i} = {hasil}")
        time.sleep(1)

    print("Task 2 selesai\n")


# Task 3 : Simulasi loading/proses
def loading():
    print("Task 3 dimulai: Simulasi loading")

    for i in range(5):
        print("Loading...")
        time.sleep(0.8)

    print("Task 3 selesai\n")


# Membuat thread untuk setiap task
thread1 = threading.Thread(target=hitung_kuadrat)
thread2 = threading.Thread(target=hitung_faktorial)
thread3 = threading.Thread(target=loading)

# Menjalankan semua task secara paralel
thread1.start()
thread2.start()
thread3.start()

# Menunggu semua task selesai
thread1.join()
thread2.join()
thread3.join()

print("Semua task selesai dijalankan")