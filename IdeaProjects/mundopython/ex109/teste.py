from ex109 import moeda


preco = float(input('digite um preço: '))
print(f'a metade de {moeda.moeda(preco)} é {moeda.metade(preco, True)} ')
print(f'o dobro de {moeda.moeda(preco)} é {moeda.dobro(preco, True)}')
taxa = float(input('digite a taxa :'))
print(f'o valor de {moeda.moeda(preco)} com {taxa}% de aumento é : {moeda.mais10(preco, taxa, True)}')
print(f'o valor de {moeda.moeda(preco)} com {taxa}% de desconto é : {moeda.menos10(preco, taxa, True)}')

