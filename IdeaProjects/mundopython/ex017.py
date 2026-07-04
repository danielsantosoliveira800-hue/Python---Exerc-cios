import math
co = float(input('qual o cateto oposto? '))
ca = int(input('qual o cateto adjacente? '))
h = math.sqrt((ca ** 2) + (co ** 2))
print('o valor da hipotenusa é de {}'.format(h))
