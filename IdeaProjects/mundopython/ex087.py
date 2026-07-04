matriz = [[0,0,0],[0,0,0],[0,0,0]]
spar = 0
scol = 0
mai = 0
for l in range(0,3):
    for c in range(0, 3):
        while True :
            num = input(f'digite um numero na posição [{l},{c}] : ')
            if num.strip('-').isdigit():
                matriz[l][c] = (int(num))
                break
            else: print('digite apenas numeros inteiros; ')

for l in range(0, 3):
    for c in range(0, 3):
        print(f'[{matriz[l][c]:^5}]', end = '')
        if matriz[l][c] % 2 == 0:
            spar += matriz[l][c]
    print()
print('-' * 40)
print(f'a soma de todos valores pares é : {spar}')
for l in range(0, 3):
    scol += matriz[l][2]
print(f'a soma da 3° coluna é : {scol}')
for c in range(0, 3):
    if c == 0:
        mai = matriz[1][c]
    elif matriz[1][c] > mai:
        mai = matriz[1][c]
print(f'o maior número da 2° linha é : {mai}')