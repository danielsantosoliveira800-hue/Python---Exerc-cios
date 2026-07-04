lista = []
t = 0
while True:
    while True:
        valor = input('digite um valor para adicionar na lista : ')
        if valor.strip('-').isdigit():
            num = int(valor)
            lista.append(int(num))
            t += 1
            break
        else:
            print('digite um numero inteiro : ')

    while True:
        opc = str(input('deseja continuar ? [S/N] : '))
        if opc in 'sn' :
            break
        else :
            print ('opção invalida')

    if opc == 'n':
        break
lista.sort(reverse = True)

if 5 in lista :
    print(f'o elemento 5 faz parte da lista.')
else:
    print('o elemento 5 não faz parte da lista. ')

print(lista)
print('fim')