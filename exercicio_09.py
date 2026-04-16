"""
Crie um programa que itera sobre 
uma lista de notas: [8.5, 6.0, 9.5, 7.0, 5.5] 
e classifica cada uma 
(>= 9.0: Excelente, >= 7.0: Bom, >= 5.0: Regular, < 5.0: Insuficiente).
"""

notas = [8.5, 6.0, 9.5, 7.0, 5.5]

for nota in notas:
    if nota >= 9.0:
        classificacao = "Excelente"
    elif nota >=7.0:
        classificacao = "Bom"
    elif nota >= 5.0:
        classificacao = "Regular"
    else:
        classificacao = "Insufucuente"

    print(f"A nota {nota:.2f} tem como classificação: {classificacao}")
