from ex112.utilidades112 import moeda
from ex112.utilidades112 import dados
print(dados.__file__)
preco = dados.leiareal('digite o preço: R$ ')
taxa = float(input('digite a taxa: '))
moeda.resumo(preco,taxa)
