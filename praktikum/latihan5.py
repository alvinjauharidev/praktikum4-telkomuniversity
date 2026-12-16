#Fungsi faktorial
def faktorial(n):
    if n == 0:
        return 1
    return n * faktorial(n-1)

#Fungsi hitung mundur
def hitung_mundur(n):
    if n == 0:
        print("mulai")
    else:
        print(n)
        hitung_mundur(n-1)

#Hitung faktorial dan hitung mundur
print("5! =", faktorial(5))
hitung_mundur(5)
