#Crie um programa que itera sobre a string "Python" e conta quantas vogais existem.

palavra = "Python"
vogais = "aeiouAEIOU"
contador_vogais = 0

for letra in palavra:
    if letra in vogais:
        contador_vogais +=1

print(f"Esta palavra: {palavra}, tem {contador_vogais}")

