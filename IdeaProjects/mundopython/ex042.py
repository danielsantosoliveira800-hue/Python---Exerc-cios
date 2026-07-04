l1 = int(input('digite o comprimento do primeiro lado: '))
l2 = int(input('digite o comprimento do segundo lado: '))
l3 = int(input('digite o comprimento do quarto lado: '))
if l1 + l2 > l3 and l1 + l3 > l2 and l2 + l3 > l1 :
    print('as retas {}, {} e {} formam um triângulo'.format(l1, l2, l3))
    if l1 == l2 and l2 == l3 and l1 == l3 :
        print (' l1 : {} \n l2 : {} \n l3 : {}'.format(l1,l2,l3))
        print('esse é um triângulo equilatero pois os três lados são iguais.')
    elif l1 == l2 or l1 == l3 or l2 == l3 :
        print(' l1 : {} \n l2 : {} \n l3 : {}'.format(l1,l2,l3))
        print('esse é um triângulo isóceles, pois existem dois lados iguais. ')
    else :
        print (' l1 : {} \n l2 : {} \n l3 : {}'.format(l1,l2,l3))
        print('esse é um triãngiulo escaleno, pois os três lados são difrentes. ')
else :
    print('as retas {}, {} e {} não formam um triângulo'.format(l1, l2, l3))