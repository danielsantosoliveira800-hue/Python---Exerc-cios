matriz = [[0,0,0],[0,0,0],[0,0,0]]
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
    print()