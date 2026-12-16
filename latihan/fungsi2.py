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