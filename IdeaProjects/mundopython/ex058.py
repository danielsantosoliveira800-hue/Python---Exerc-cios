import random
from time import sleep
print('-' * 20)
print('ADIVINHE O NUMERO ENTRE  0 E 10')
print('-' * 20)
n = random.randint(1,10)
print(n)
senha = int(input('Digite um número para acesso: '))
print('PROCESSANDO... ')
sleep(2)
t = 1
while senha != n:
    if n < senha :
        print('menor')
    else:
        print ('maior')
    senha = int(input('Tente novamete. Digite um número para acesso: '))
    print('PROCESSANDO... ')
    sleep(2)
    t = t +1
print('VENCEU!!')
print('numero sorteado {} \nnumero exato {} \ntotal de tentativas {}. '.format(n, senha, t))
