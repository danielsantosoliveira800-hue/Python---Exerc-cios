preco = float(input(' digite o preço do produto : R$'))

print ('-' * 70)
print ("""1) A vista (dinheiro ou cheque) : 10% de desconto.
2) A vista no cartão : 10 % de desconto.
3) Em até 2x no cartão : preço normal 
4) Em ate 3x no cartão : 20 % de juros. """)
print ('-' * 70)
opcao = int(input('digite a opção de pagamento : '))
print ('-' * 70)

if opcao == 1 :
    valor = preco - (preco * 0.10)
    print ('o valor total da compra : {:.2f}'.format(valor))
elif opcao == 2 :
    valor = preco - (preco * 0.10)
    print ('o valor total a ser pago é : {:.2f}'.format(valor))
elif opcao == 3 :
    valor = preco
    print('o valor a ser pago é : {:.2f}'.format(valor))
elif opcao == 4 :
    valor = preco + (preco * 0.20)
    print ('o valor total a ser pago é : {:.2f}'.format(valor))
else :
    print ('opção ivalida')
