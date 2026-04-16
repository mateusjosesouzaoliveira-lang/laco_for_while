"""
Crie um programa que itera sobre uma lista de números: [15, 8, 23, 4, 42, 11, 7, 19]
e calcula: soma, média, maior e menor valor, 
e conta quantos são pares e ímpares.
"""

numeros = [15, 8, 23, 4, 42, 11, 7, 19]

soma = 0
maior = numeros[0]
menor = numeros[0]
contador_pares = 0
contador_impares = 0

for numero in numeros: #soma
    soma += numero

    # > e <
    if numero > maior:
        maior = numero
    if numero < numero:
        menor = numero

    # par e impar
    if numero % 2 == 0:
        contador_pares += 1
    else:
        contador_impares += 1


#media
media = soma / len(numeros)

print(f"Os numeros analisados são: {numeros}")
print(f"Soma: {soma}")
print(f"Media: {media:.2f}")
print(f"Maior: {maior}")
print(f"Pares: {contador_pares}")
print(f"Impares: {contador_impares}")


