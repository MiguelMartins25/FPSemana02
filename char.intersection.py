# 2º Script #

# > Quantos orangotangos? #
# > Quantos ornitorrincos? #

# < Quantos ? #

frase1 = input()
frase2 = input()
frase1 = frase1.split(" ")
frase2 = frase2.split(" ")


frasecommun = set()

for i in frase1:
    if i in frase2:
        frasecommun.add(i)

frasecommun = sorted(frasecommun)
charsespeciais = []


for a in frasecommun:
    if "?" in frasecommun:
        charsespeciais.append("?")
        frasecommun.remove("?")
for b in frasecommun:   
    if "!" in frasecommun:
        charsespeciais.append("!")
        frasecommun.remove("!")

for j in frasecommun:
    for e in charsespeciais:
        print(j,e, end=" ")