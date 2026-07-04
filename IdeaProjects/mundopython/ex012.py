produto = input('Qual o produto? ')
preco = float(input('qual o valor do produto? R$'))
desconto = preco * 0.05
desc = preco - desconto
print('o preço do produto com desconto é R${:.2f} e o total de desconto é R${:.2f}'.format(desc, desconto))