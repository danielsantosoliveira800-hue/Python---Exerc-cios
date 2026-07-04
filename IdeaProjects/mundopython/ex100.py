from random import randint
from time import sleep
def sort(num):
    for c in range(1, 6):
        num.append(randint(1, 10))

def somap(num):
    soma = 0
    for n in num:
        if n % 2 == 0 :
            soma += n
    print(f'a soma dos valores pares foi {soma}')


lista = []
sort(lista)
for n in lista:
    print(n, end = ', ', flush = True)
    sleep(0.5)
print()
somap(lista)