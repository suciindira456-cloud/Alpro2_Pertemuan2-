# Fungsi validasi input
def validasi_nilai(nama_nilai):
    while True:
        nilai = float(input(f"Masukkan nilai {nama_nilai} (0-100): "))
        if 0 <= nilai <= 100:
            return nilai
        else:
            print("Nilai harus antara 0 sampai 100! Coba lagi.")

# Fungsi input nilai
def input_nilai():
    tugas = validasi_nilai("Tugas")
    uts = validasi_nilai("UTS")
    uas = validasi_nilai("UAS")
    return tugas, uts, uas

# Fungsi hitung nilai akhir
def hitung_nilai(tugas, uts, uas):
    return (0.3 * tugas) + (0.3 * uts) + (0.4 * uas)

# Fungsi menentukan grade
def tentukan_grade(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 75:
        return "B"
    elif nilai >= 65:
        return "C"
    elif nilai >= 50:
        return "D"
    else:
        return "E"

# Fungsi tampilkan hasil
def tampilkan_hasil(nilai):
    grade = tentukan_grade(nilai)
    print("Nilai akhir:", nilai)
    print("Grade:", grade)

# Program utama
tugas, uts, uas = input_nilai()
nilai_akhir = hitung_nilai(tugas, uts, uas)
tampilkan_hasil(nilai_akhir)