from ex108 import moeda


preco = float(input('digite um preço: '))
print(f'a metade de {moeda.moeda(preco)} é {moeda.moeda(moeda.metade(preco))} ')
print(f'o dobro de {moeda.moeda(preco)} é {moeda.moeda(moeda.dobro(preco))}')
taxa = float(input('digite a taxa :'))
print(f'o valor de {moeda.moeda(preco)} com {taxa}% de aumento é : {moeda.moeda(moeda.mais10(preco, taxa))}')
print(f'o valor de {moeda.moeda(preco)} com {taxa}% de desconto é : {moeda.moeda(moeda.menos10(preco, taxa))}')

