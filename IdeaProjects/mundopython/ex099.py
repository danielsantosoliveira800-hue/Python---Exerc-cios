def mai(i):
    tot = maior = 0
    for j in range(1, i+1):
        num = int(input(' digite um parametro : '))
        tot += 1
        if j == 0 or num > maior:
            maior = num
    print(f'foram passados {tot} parametros e o maior foi {maior}')

for c in range(1,4):
    n = int(input('quantos parametros deseja passar  ?: '))
    mai(n)