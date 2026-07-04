n = int(input ('digite um numero da para a sequência : '))
termo1 = 0
termo2 = 1
print ('{}\n{}'.format(termo1,termo2))
c = 3
while c <= n :
    proxt = termo1 + termo2
    print(proxt)
    termo1 = termo2
    termo2 = proxt
    n -= 1