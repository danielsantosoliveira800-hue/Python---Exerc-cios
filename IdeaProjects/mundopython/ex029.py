vel = int(input('Digite a velocidade: '))
if vel > 80:
    print('Voce foi multado')
    multa = (vel - 80) * 7
    print('Valor da multa: R$ {:.2f}'.format(multa))
else:
    print('Voce não foi multado')