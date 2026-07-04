dis = int(input('digite a distância da sua viagem: '))
if dis <= 200:
    valor = dis * 0.50
    print('o valor da sua viagem: R$ {:.2f}'.format(valor))
else:
    valor = dis * 0.45
    print('o valor da sua viagem: R$ {:.2f}'.format(valor))