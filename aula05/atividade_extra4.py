
for aluno in range(3):
    print(f'\nAluno {aluno + 1})')

    soma = 0
    for nota in range(4):
        valor_nota = float(input(f'Informe a nota {nota + 1} do aluno: '))
        soma += valor_nota


    media = soma / 4
    print(f'Media do aluno {aluno + 1}: {media:.2f}')

    

       