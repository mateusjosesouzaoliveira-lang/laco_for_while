#Use continue para imprimir apenas os números positivos da lista: [-2, 5, -1, 8, -3, 10]

numeros = [-2, 5, -1, 8, -3, 10]

for numero in numeros:
    if numero <=0:
        continue
    print(numero)