import random

s = random.randint(1, 3)

print('----- JOKENPÔ -----')
print('-' * 40)
print('1) Pedra | 2) Papel | 3) Tesoura')
print('-' * 40)

opc = int(input('Digite a opção da jogada: '))
print (' ')

if s == 1:
    pc = 'pedra'
elif s == 2:
    pc = 'papel'
elif s == 3:
    pc = 'tesoura'
else :
    print ('jogada invalida.')
    exit()

if opc == 1:
    jog = 'pedra'
elif opc == 2:
    jog = 'papel'
elif opc == 3:
    jog = 'tesoura'
else:
    print('Jogada inválida')
    exit()

print('Jogador escolheu:', jog)
print('Computador escolheu:', pc)
print (' ')

if jog == pc:
    print('----- EMPATE -----')

elif jog == 'pedra' and pc == 'tesoura':
    print('JOGADOR VENCEU! Pedra x Tesoura')

elif jog == 'pedra' and pc == 'papel':
    print('PC VENCEU! Pedra x Papel')

elif jog == 'papel' and pc == 'tesoura':
    print('PC VENCEU! Papel x Tesoura')

elif jog == 'papel' and pc == 'pedra':
    print('JOGADOR VENCEU! Papel x Pedra')

elif jog == 'tesoura' and pc == 'pedra':
    print('PC VENCEU! Tesoura x Pedra')

elif jog == 'tesoura' and pc == 'papel':
    print('JOGADOR VENCEU! Tesoura x Papel')
    