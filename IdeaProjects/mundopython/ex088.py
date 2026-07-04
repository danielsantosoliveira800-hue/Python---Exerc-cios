from random import randint
from time import sleep
lista=[]
jogos=[]
print('-'* 40)
print('JOGA NA MEGA'.center(35))
print('-' * 40)
quant = int(input('quantos jogos deseja gerar ? : '))
tot = 1
while tot <= quant:
    cont = 0
    while True:
        num = randint(1,60)
        if num not in lista:
            lista.append(num)
            cont += 1
        if cont == 6:
            break
    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    tot += 1
print('-'* 5, f'SORTEANDO {quant} JOGOS', '-' * 5)
for i, l in enumerate(jogos):
    print(f'jogo {i} : {l}')
    sleep(1)
print('-'*5, f'BOA SORTE !! ', '-'*5)