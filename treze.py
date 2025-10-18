numeros = [10, 5, 8, 20, 15, 7]

maior = max(numeros)
copia = [n for n in numeros if n != maior]
segundo_maior = max(copia)

print("Segundo maior número:", segundo_maior)
