n = 0
soma = 0
while n != 999 :
    n = int(input('digite um numero : '))
    if n == 999 :
        break
    soma += n
print(f'a soma entre todos os numeros foi {soma}')