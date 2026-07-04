divn = 0

n = int(input('digite um numero : '))

if n <= 1 or n == 2:
    print('O número {} não é primo.'.format(n))
else:

    for c in range(2, n - 1):
        if n % c == 0 :
            divn += 1

    if divn == 0:
        print('o número {} é primo.'.format(n))
    else:
        print('o número {} não é primo:'.format(n))
print('fim')
