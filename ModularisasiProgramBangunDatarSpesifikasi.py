import math

# Fungsi menghitung luas
def luas_persegi(sisi):
    return sisi * sisi

def luas_persegi_panjang(panjang, lebar):
    return panjang * lebar

def luas_lingkaran(jari):
    return math.pi * jari * jari

# Program utama
print("=== Program Hitung Luas Bangun Datar ===")
print("1. Persegi")
print("2. Persegi Panjang")
print("3. Lingkaran")

pilih = int(input("Pilih menu (1/2/3): "))

if pilih == 1:
    s = float(input("Masukkan sisi: "))
    print("Luas Persegi:", luas_persegi(s))

elif pilih == 2:
    p = float(input("Masukkan panjang: "))
    l = float(input("Masukkan lebar: "))
    print("Luas Persegi Panjang:", luas_persegi_panjang(p, l))

elif pilih == 3:
    r = float(input("Masukkan jari-jari: "))
    print("Luas Lingkaran:", luas_lingkaran(r))

else:
    print("Pilihan tidak valid")