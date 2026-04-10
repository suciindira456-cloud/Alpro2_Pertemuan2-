def input_nilai():
    tugas = float(input("Nilai Tugas: "))
    uts = float(input("Nilai UTS: "))
    uas = float(input("Nilai UAS: "))
    return tugas, uts, uas

def hitung_nilai(tugas, uts, uas):
    return (0.3 * tugas) + (0.3 * uts) + (0.4 * uas)

def tampilkan_hasil(nilai):
    print("Nilai akhir:", nilai)

# Program utama
tugas, uts, uas = input_nilai()
nilai_akhir = hitung_nilai(tugas, uts, uas)
tampilkan_hasil(nilai_akhir)