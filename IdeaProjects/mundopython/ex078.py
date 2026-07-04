lista = []
menor = 0
maior = 0
for c in range(0, 6):
    while True:
        valor = input(f'digite um numero para adicionar a lista na posição {c} : ')
        if valor.strip('-').isdigit():
            lista.append(int(valor))
            break
        else:
            print('valor invalido. digite um numero inteiro.')

print(f'os valorres digitados foram : {lista}')

for i, v in enumerate(lista):

    if i == 0 or v < menor:
            menor = v
            posmen = i

    if  i == 0 or v > maior  :
            maior = v
            posmai = i

print(f'o menor valor digitado foi {menor} nas posições ', end = '')
for i, v in enumerate (lista):
    if menor == v:
        print(f'{i}... ', end = '')
print(f'o maior valor digitado foi {maior} nas posições ', end = '')
for i, v in enumerate(lista):
    if maior == v:
        print(f'{i}... ', end = '')