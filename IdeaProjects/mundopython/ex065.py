opc = 's'
tot = 0
c = 0

n = int(input('Digite um numero: '))
maior = menor = n
tot += n
c += 1

opc = input('Deseja continuar? [s/n]: ').lower()

while opc != 'n':
    n = int(input('Digite um numero: '))

    if n > maior:
        maior = n
    if n < menor:
        menor = n

    tot += n
    c += 1

    opc = input('Deseja continuar? [s/n]: ').lower()

med = tot / c

print('Maior número:', maior)
print('Menor número:', menor)
print('Média: {:.2f}'.format(med))
