menor = 0
total = 0
cont = 0
mais = 0
prodmenor = ' '
while True :
    while True :
        produto = str(input('digite o produto : '))
        if produto.replace(' ','').isalpha():
            break
        print('digite apenas letras.')

    while True :
        preco = input('preço : ').replace(',','.')
        if preco.count('.') <= 1 and preco.replace('.','').isdigit():
            preco = float(preco)
            if preco > 0 :
                break
            else:
                print('o preço deve ser maior que zero')
        else :
            print('preco invalido !!')

    cont += 1
    total += preco

    if preco > 1000 :
         mais += 1

    if cont == 1 or preco < menor :
        menor = preco
        prodmenor = produto

    while True :
        opc = str(input('deseja continuar ? [s/n]  '))
        if opc in 'sn' :
           break
        print ('opção invalida.')
    if opc == 'n':
        break
print(f'o total gasto na compra foi : {total:.2f}')
print (f'o total de produtos que custam mais de R$1000,00 é : {mais}')
print (f'o nome do produto mais barato foi : {prodmenor}')