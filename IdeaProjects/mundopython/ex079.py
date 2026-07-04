lista = []
c = 0
while True:
    while True:
        valor = str(input(f'digite um valor para adicionar na posição {c} : '))
        if valor.strip('-').isdigit():
            num = int(valor)
            if num not in lista:
                lista.append(int(num))
                c += 1
                print('valor adicionado com sucesso. ')
                break
            else:
                print('digite valores diferentes para adicionar a lista.')
        else:
            print('digite um valor inteiro.')

    while True:
        opc = str(input('deseja continuar ? [s/n] : '))
        if opc in 'sn' :
            break
        print ('opção invalida')

    if opc == 'n':
        break
print ('os valores digitados forma :... ')
lista.sort()
for v in lista:
    print(f'{v}', end= '...')
