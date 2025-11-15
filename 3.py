numeros = (1,2,3,4,5,6)
print(numeros)
lista_numeros = list(numeros)
lista_numeros.append(7)
numeros = tuple(lista_numeros)
print(numeros)


print("")
print("")
print(numeros)
lista2_numeros = list(numeros)
lista2_numeros[1] = 8
numeros = tuple(lista2_numeros)
print(numeros)

print("")
print("")

print(numeros)
lista3_numeros = list(numeros)
del lista3_numeros[2]
numeros = tuple(lista3_numeros)
print(numeros)

print("")
print("")

print(numeros)
lista4_numeros = list(numeros)
for i in range(len(lista4_numeros)):
    print(i, end="--")
