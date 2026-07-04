def area(l,p):
    a = l*p
    print(f'o valor da área é : {a:5.2f}')

print('    CALCULO DE ÁREA')
print('-'*25)
largura = float(input('digite o valor da largura : '))
profundidade = float(input('digite o valor da profundidade :'))
area(largura, profundidade)