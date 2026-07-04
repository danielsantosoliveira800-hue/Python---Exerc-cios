n = (int(input('digite um numero : ')),
    int(input('digite um numero : ')),
    int(input('digite um numero : ')),
    int(input('digite um numero : ')))
print (f'voce digitrou os valores : {n}')
print(f'o numero 9 apareceu {n.count(9)} vezes.')
if 3 in n:
    print(f'o numero 3 apareceu na posição {n.index(3) + 1}')
else :
    print('o valor 3 não foi digitado nenhuma vez.')
for i in n :
    if i % 2 == 0:
        print(i)
