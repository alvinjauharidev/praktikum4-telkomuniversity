def nilai_huruf(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >=70:
        return "B"
    elif nilai >=65:
        return "C"
    elif nilai >=60:
        return "BC"
    elif nilai >=50:
        return "C"

#Pendefinisian penentuan lulus
def lulus(nilai):
    return nilai >= 60

#Perulangan dengan input 3x
for i in range(3):
    n = int(input("Nilai :"))
    if lulus(n):
        status = "lulus"
    else:
        status = "Tidak lulus"
    print(f"Nilai : {n} Huruf: {nilai_huruf(n)} Status: {status}")

