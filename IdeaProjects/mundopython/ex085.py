lista = [[],[]]

for c in range (1,8):
    while True:
        n = input(f'digite o {c}° número : ')
        if n.strip('-').isdigit():
            num = int(n)
            break
        else: print('digite apenas numeros inteiros. ')

    if num % 2 == 0:
        lista[0].append(num)
    else:
        lista[1].append(num)
lista[0].sort()
lista[1].sort()
print(f'numeros pares : {lista[0]}')
print(f'numeros impares : {lista[1]}')