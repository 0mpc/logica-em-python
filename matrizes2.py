notas = [
    [6.5,5,4,8.6],
    [10,4.5,7,9],
    [6.4,6.6,6.7,8]
]

for linha in notas:
    numero_aluno = 1
    soma = 0
    for nota in linha:
        soma = soma + nota
        
    media = soma/len(linha)

    if media >= 6.0:
        situacao = "Aprovado"
    else:
        situacao = "Reprovado"

numero_aluno += 1
print(f"Aluno{numero_aluno}:média{media:.2f}-{situacao}")