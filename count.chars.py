# 1º Script #

# > Quantos orangotangos? #

# < {"Q":1 , "u":1 , "a":3 ...(TODOS os characteres)}

frase = input()
frase = list(frase)
for a in frase:
    if " " in frase:
        frase.remove(" ")

chars = {

}
for i in frase:
    if i in chars:
        chars[i] = chars[i] + 1
    else:
        chars[i]= 1
print(chars)