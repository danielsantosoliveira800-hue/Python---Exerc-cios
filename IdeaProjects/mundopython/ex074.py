from random import randint
tupla = (randint(1,10),randint(1,10),randint(1,10)
                 ,randint(1,10),randint(1,10),)
print('os numeros sorteados foram :')
for e in tupla:
    print(f'{e}')

print(f'o maior valor sorteado foi : {max(tupla)}')
print(f'o menor valor sorteado foi : {min(tupla)}')

