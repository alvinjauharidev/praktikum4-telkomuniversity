#Fungsi dasar/parameter
def hitung_luas(panjang, lebar):
    luas = panjang * lebar
    return luas

hasil = hitung_luas(10, 5)
print("Hasil luas:", hasil, "cm")

#Fungsi dengan kondisi 
def predikat_nilai(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 70:
        return "B"
    elif nilai >= 60:
        return "C"
    else:
        return "D"

print("nilai anda adalah", predikat_nilai(50))


#Fungsi tanpa return
#program seseorang apabila : Dihujat, dihina dan direndahkan

def tanggapan(dihujat, dihina, direndahkan):
    if dihujat == "Ya" or dihina == "Ya" or direndahkan == "Ya":
        print("SAYA AKAN LAWAN!")
    else:
        print("SAYA MUNDUR")

    print("--Jawab dengan ya / tidak--")
    hujat = input("Apakah dihujat?")
    hina = input("Apakah dihina?")
    rendah = input("Apakah direndahkan?")
    tanggapan(hujat, hina, rendah)