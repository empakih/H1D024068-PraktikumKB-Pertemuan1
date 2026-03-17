import random
import datetime

nilai_mahasiswa = []

for i in range(3):
    nama = input(f"Masukkan nama mahasiswa ke-{i+1}: ")
    nilai = random.randint(50, 100)
    nilai_mahasiswa.append((nama, nilai))

print("\n=== HASIL ===")
for nama, nilai in nilai_mahasiswa:
    if nilai >= 75:
        status = "Lulus"
    else:
        status = "Tidak Lulus"
    
    waktu = datetime.datetime.now()
    print(nama, "-", nilai, "-", status, "-","waktu cek", waktu)

"""
Struktur kontrol: perulangan for dan percabangan if

Struktur data: list dan tuple

Library: random dan datetime
"""
