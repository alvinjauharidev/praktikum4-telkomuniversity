#Latihan fungsi dengan return

#Fungsi 1
def celcius_ke_fahrenheit(celcius):
    return celcius* 9/5 + 32

#Fungsi 2
def luas_persegi_panjang(p,l):
    return p * l

#Input suhu dalam celcius
suhu = float(input("Suhu (celcius) :"))
f = celcius_ke_fahrenheit(suhu)
print("Fahrenheit :", f)

#Pakai parameter dari fungsi 2 : LUAS KAMAR
luas_kamar = luas_persegi_panjang(3,4) 
print("Luas kamar", luas_kamar)

#Pakai parameter dari fungsi 2 : LUAS DAPUR
luas_dapur = luas_persegi_panjang(4,5)
print("Luas dapur", luas_dapur)

#Menghitung total luas
print("Total Luas :", luas_kamar + luas_dapur)
