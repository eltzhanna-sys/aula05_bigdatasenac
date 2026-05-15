valor = float(input('informe o valor: '))
print('''
FORMAS DE PAGAMENTO:
1 - PIX (12% DE DESCONTO)
2 - DÉBITO (8% DE DESCONTO)
3 - CRÉDITO (5% DE DESCONTO)
4 - DINHEIRO (15% DE DESCONTO)                  
''')

opção = int(input('\n informe a opção: '))
desconto = 0
operação = True
match opção:
    case 1:
        print('------pagamento via pix------')
        desconto = valor * 0.12
    case 2:
        print('-------pagamento em debito--------')
        desconto = valor * 0.8
    case 3:    
        print('-------pagamento em credito-------')
        desconto = valor * 0.5
    case 4:
        print('----pagamento em dinheiro-------')
        desconto = valor * 0.15
    case _:
        operação = False
        print('opção inválida')

#if desconto != 0:        
#if operação == True:
if opção in [1,2,3,4]:
            
     valor_final = valor - desconto
print(f'Preço normal: R$ {valor:.2f}')
print(f'valor do desconto: R$ {desconto:.2f}')
print(f'total a pagar: R$ {valor_final:.2f}')






