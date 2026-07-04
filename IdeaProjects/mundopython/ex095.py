jogador ={}
partidas = []
time = []
while True:
    while True:
        jogador.clear()
        name = input('digite o nome do jogador : ')
        if name.isalpha():
            jogador ['nome'] = name
            break
        else :
            print('digite um nome valido. ')
    tot = int(input(f' quantas partidas o jogador {jogador["nome"]} jogou ?'))
    partidas.clear()
    for c in range (1 , tot+1):
        partidas.append(int(input(f' quantos gols na partida {c} :')))
    jogador ['gols'] = partidas[:]
    jogador ['total'] = sum(partidas)
    time.append(jogador.copy())
    while True:
        opc = input('quer continuar? [s/n] : ')
        if opc in 'sn':
            break
    if opc == 'n':
        break
print('-' * 35)
print('cod', end = '')
for i in jogador.keys():
    print(f'{i:<15}', end = '')
print()
print('-' * 35)
for k, v in enumerate(time):
    print(f'{k:>3}',end = '')
    for d in v.values():
        print(f'{str(d):<15}',end = '')
    print()
print('-' * 35)
while True :
    bus = int(input('mostrar dados de qual jogador ? (999 para parar)'))
    if bus == 999:
        break
    if bus >= len(time):
        print(f'ERRO. não existe jogador com o código {bus}')
    else:
        print(f' -- LEVANTAMENTO DO JOGADOR {time[bus]["nome"]} : ')
        for i, g in enumerate(time[bus]['gols']):
            print(f'     no jogo {i+1} fez {g} gols.')
    print('-' * 35)
