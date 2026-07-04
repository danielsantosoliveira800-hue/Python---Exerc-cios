import random
from time import sleep
print('-' * 20)
print('ADIVINHE O NUMERO ENTRE  0 E 5')
print('-' * 20)
n = random.randint(1,5)
print(n)
senha = int(input('Digite um número para acesso: '))
print('PROCESSANDO... ')
sleep(2)
if senha == n:
    print('venceu!!!')
else:
    print('perdeu!!!!')
    print (n)
