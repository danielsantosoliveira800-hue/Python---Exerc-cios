from ex107 import moeda

p = float(input('digite o valor: '))
print(f'a metade de {p} è: {moeda.metade(p)}')
print(f'o dobro de {p} é: {moeda.dobro(p)}')
taxa = float(input('digite a taxa: '))
print(f'com a taxa de +{taxa}% o valor é : {moeda.mais(p, taxa)}')
print(f'com a taxa de -{taxa}% o valor é: {moeda.menos(p, taxa)}')