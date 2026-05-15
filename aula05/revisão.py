print('''
[1]- CRIANÇA
[2]- ADOLESCENTE
[3]- ADULTO      
''')

opção = int(input('informe a opção: '))


match opção:
    case 1:
        print('criança')

    case 2:
        print('adolescente')
    case 3:
        print('adulto')

        


