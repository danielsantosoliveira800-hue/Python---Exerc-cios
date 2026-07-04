lista = []
for c in range (0, 5):
    while True:
        valor = input('digite um numero para adicionar a lista : ')
        if valor.strip('-').isdigit():
            num = int(valor)
            if c == 0 or num > lista[-1]:
                lista.append(int(num))
            else:
                pos = 0
                while pos < len(lista):
                    if num <= lista[pos]:
                        lista.insert(pos, num)
                        break
                pos += 1
            break
        else:
            print('digite um valor inteiro.')
print (f'os valores ordenados em ordem foram : {lista}')


