#Use um laço for para calcular a média das notas: [7.5, 8.0, 9.5, 6.0, 8.5]

notas = [7.5, 8.0, 9.5, 6.0, 8.5,]
soma = 0

for nota in notas:
    soma = soma + nota

media = soma / len(notas)
print(f"A media é de: {media:.2f}")