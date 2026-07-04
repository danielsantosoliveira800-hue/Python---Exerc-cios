lista = []
lpar = []
limpar = []
while True :
    while True :
        n = input('digite um numero : ')
        if n.strip('-').isdigit():
            num = int(n)
            lista.append(int(num))
            if num % 2 == 0:
                lpar.append(int(num))
            else:
                limpar.append(int(num))
                break
    while True:
        opc = (input('deseja continuar? [S/N] : '))
        if opc in 'sn':
            break
        else:
            print ('opção invalida.')
    if opc == 'n' :
        break

print (f'os numeros digitados foram ; {lista}' )
print (f'os numeros pares digitados foram : {lpar}')
print (f'os numeros digitados foram : {limpar}')