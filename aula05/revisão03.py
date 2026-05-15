print('''
CLASSIFICAÇÃO DE IDADE:
ADULTO: 18 ANOS OU MAIS
ADOLESCENTE: 12 A 17 ANOS
CRIANÇA: 11 ANOS OU MENOS    
''')

idade = float(input('informe a idade: '))


match idade :
    case i if 0 <= i < 12:
        print('criança')

    case i if 12 <= i < 18:
        print('adolescente')
    case i if i >= 18:
        print('adulto')
