#Latihan math

import math
import random

def jarak(x1, y1, x2, y2):
    return math.sqrt((x2 - x1))**2 + (y2 - y1) **2 + (y2-y1)**2
    # Cara membaca : x1 + y1 pangkat 2

def lempar_dadu():
    return random.randint(1,6)

print("Jarak a ke b", jarak(0,0,3,4))
print("Jarak c ke d", math.ceil(jarak(1,1,4,5)))

for i in range(3):
    print("Hasil lemparan dadu ke-" + str(i+1), " :", lempar_dadu())
