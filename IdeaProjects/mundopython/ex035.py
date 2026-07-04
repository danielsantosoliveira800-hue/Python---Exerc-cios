l1 = int(input('digite o comprimento do primeiro lado: '))
l2 = int(input('digite o comprimento do segundo lado: '))
l3 = int(input('digite o comprimento do quarto lado: '))
if l1 + l2 > l3 and l1 + l3 > l2 and l2 + l3 > l1 :
    print('as retas {}, {} e {} formam um triângulo'.format(l1, l2, l3))
else :
    print('as retas {}, {} e {} não formam um triângulo'.format(l1, l2, l3))
