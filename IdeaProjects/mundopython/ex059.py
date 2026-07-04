import time
n1 = float(input('digite um numero : '))
n2 = float(input('digite outro numero : '))
opc = 0

while opc != 5:
    time.sleep(1)
    print('*' * 80)
    print('-----MENU-----')
    print("""[1] somar \n[2]multiplicar \n[3]maior \n[4]novos números \n[5]sair """)
    print('*' * 80)
    opc = int(input('digite a opção desejada : '))

    if opc == 1 :
        soma = n1 +n2
        print (' a soma entre {} e {} é = {}'.format(n1, n2, soma))

    elif opc == 2 :
        mult = n1 * n2
        print (' a multiplicação ente {} e {} = {}'.format(n1, n2, mult))

    elif opc == 3 :
        if n1 > n2 :
            print('{} é maior que {}.'.format(n1, n2))
        elif n1 < n2:
            print('{} é maior que {}.'.format(n2, n1))
        else :
            print (' os valores {} e {} são iguais. '.format(n1, n2))

    elif opc == 4 :
        n1 = float(input('digite um numero : '))
        n2 = float(input('digite outro numero : '))


    elif opc == 5:
        print('progama encerrado')

    else :
        print('opção invalida.')

print('fim')
