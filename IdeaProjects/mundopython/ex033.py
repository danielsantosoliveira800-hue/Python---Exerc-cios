n1 = int(input('digite um numero: '))
n2 = int(input('digite outro numero: '))
n3 = int(input('digite mais um numero: '))
if n1 == n2 and n2 == n3:
    print('todos os valores são iguais. ')

elif n1 == n2 or n1 == n3 or n3 == n2:
    print('dois valores são iguais. ')

else:
    if n1 > n2 and n1 > n3:
        if n2 < n3 :
            print('o menor número é {}'.format(n2))
        else:
            print('o menor número é {}'.format(n3))
        print('{} é maior que {} e {}'.format(n1, n2, n3))
    elif n2 > n1 and n2 > n3:
        if n1 < n3:
            print('o menor número é {}'.format(n1))
        else:
            print('o menor número é {}'.format(n3))
        print('{} é maior que {} e {}'.format(n2, n1, n3))
    else:
        if n1 < n2:
            print('o menor número é {}'.format(n1))
        else:
            print('o menor número é {}'.format(n2))
        print('{} é  maior que {} e {}'.format(n3, n1, n2))

