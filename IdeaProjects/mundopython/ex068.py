import random
vc = 0
while True :
    nc = random.randint(1, 10)
    print(nc)
    nj = int(input('digite um numero : '))
    soma = nj + nc
    opc = ' '
    while opc not in 'PI':
        opc = str(input('voçe deseja par ou impar ? [p/i]' )).strip().upper()[0]
    if opc == 'I' :
        if soma % 2 == 1:
            print ('venceu!')
            vc += 1
        else:
            print('perdeu')
            break
    elif opc == 'P' :
        if soma % 2 == 0:
            print('venceu!')
            vc += 1
        else:
            print('perdeu')
            break

print(f'a quantidade de vitorias consecutivas foi {vc}')
