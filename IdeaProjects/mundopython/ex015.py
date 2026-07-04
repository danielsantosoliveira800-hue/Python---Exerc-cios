dias = int(input('quantos dias o carro foi alugado ?'))
kms = float(input('quantos km rodados ? '))
calculo = (dias * 60) + (kms * 0.15)
print ('o valor a pagar é R${:.2f}'.format(calculo))
