# Fungsi tanpa nilai kembalian

#Fungsi 1
def cetak_garis(panjang):
    print("=" * panjang)

#Fungsi 2
def kartu_nama(nama, prodi):
    cetak_garis(30) #memanggil fungsi cetak_garis
    print("Nama :", nama)
    print(f"Prodi : {prodi}")
    cetak_garis(30)

kartu_nama("Alvin", "Sistem Informasi")
