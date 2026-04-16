"""Crie uma lista de números: [5, 12, 8, 3, 15, 7]. 
Use um laço for para encontrar o primeiro número maior que 10 
parar quando encontrar.
"""

numeros = [5, 12, 8, 3, 15, 7]

for numero in numeros:
    print(f"Verificando {numero}")
    if numero > 10:
        print(f"Numero encontrado {numero} é maior que 10")
        break