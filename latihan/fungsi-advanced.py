def tunda(lama):
    """Menunda sebentar tanpa import: komputer disuruh menghitung saja."""
    hitung = 0
    for i in range(lama):
        hitung = hitung + 1 #incremental


def loading_bar(pesan, panjang):
    print(pesan)
    print("[", end="", flush=True)
    for i in range(panjang):
        print("#", end="", flush=True)
        tunda(1500000)
    print("] 100%")


def tanggapi(dihujat, dihina, direndahkan):
    if dihujat == "ya" or dihina == "ya" or direndahkan == "ya":
        print("10 tahun Saya dihujat-hujat, dihina-hina, direndahkan...")
        print("SAYA AKAN LAWAN!")
    else:
        print("Aman, saya tetap tenang dan lanjut bekerja.")


# MAIN INTERFACE

loading_bar("Memuat program...", 20)
print()
print("Jawab dengan ya / tidak")
hujat = input("Apakah kamu dihujat? ")
hina = input("Apakah kamu dihina? ")
rendah = input("Apakah kamu direndahkan? ")
print()
loading_bar("Memproses jawaban...", 20)
print()
tanggapi(hujat, hina, rendah)