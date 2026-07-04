def ficha(nome='<<<desconhecido>>>', gols=0):
    print(f'O jogador {nome} fez {gols} gol(s) no jogo.')

nome = input('Nome do jogador: ').strip()
if nome == '':
    nome = '<<<desconhecido>>>'

while True:
    gols = input('Quantidade de gols: ')
    if gols == '':
        gols = 0
        break
    else:
        if gols.isdigit() :
            gols = int(gols)
            break
        else:
            print('Digite um número válido.')

ficha(nome, gols)
