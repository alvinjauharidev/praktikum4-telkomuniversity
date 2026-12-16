#PROGRAM KALKULATOR NILAI AKHIR MAHASISWA
#AUTHOR: M. ALVIN JAUHARI

def nilai_valid(n):
    
    #apakah nilai dalam parameter n berada pada rentang 0 sampai 100
    return 0 <= n <= 100

def baca_nilai(label):
    
    #Membaca nilai float dari input dan mengulang selama tidak valid
    nilai = float(input(label))
    while not nilai_valid(nilai):
        print("Nilai harus 0 sampai 100.")
        nilai = float(input(label))
    return nilai

def nilai_akhir(tugas, uts, uas):
    
    #Menghitung nilai akhir berdasarkan bobot: Tugas 30%, UTS 30%, UAS 40%.
    return (0.30 * tugas) + (0.30 * uts) + (0.40 * uas)

def nilai_huruf(na):
    
    #Menentukan nilai huruf berdasarkan nilai akhir.
    if na >= 85:
        return "A"
    elif na >= 70:
        return "B"
    elif na >= 55:
        return "C"
    else:
        return "D"

def rata_rata(total, banyak):
    #Menghitung rata-rata
    if banyak == 0:
        return 0.0
    return total / banyak


def main():
    jumlah_mahasiswa = int(input("Jumlah mahasiswa: "))
    jumlah_lulus = 0
    total_na = 0.0

    for _ in range(jumlah_mahasiswa):
        nama = input("Nama: ")
        tugas = baca_nilai("Nilai tugas: ")
        uts = baca_nilai("Nilai UTS: ")
        uas = baca_nilai("Nilai UAS: ")

        na = nilai_akhir(tugas, uts, uas)
        huruf = nilai_huruf(na)

        print(f"{nama} -> NA: {round(na, 2)} | Huruf: {huruf}")

        total_na += na
        if na >= 55:
            jumlah_lulus += 1

    print(f"Jumlah lulus: {jumlah_lulus} dari {jumlah_mahasiswa}")
    print(f"Rata-rata NA: {round(rata_rata(total_na, jumlah_mahasiswa), 2)}")

main()