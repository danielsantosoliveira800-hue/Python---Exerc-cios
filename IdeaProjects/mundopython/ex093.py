jogador ={}
partidas = []
while True:
    name = input('digite o nome do jogador : ')
    if name.isalpha():
        jogador ['nome'] = name
        break
    else :
        print('digite um nome valido. ')
tot = int(input(f' quantas partidas o jogador {jogador["nome"]} jogou ?'))
for c in range (1 , tot+1):
    partidas.append(int(input(f' quantos gols na partida {c} :')))
jogador ['gols'] = partidas[:]
jogador ['total'] = sum(partidas)
print('-'* 30)
for k, v in jogador.items():
    print (f'o campo {k} tem o valor {v}.')
print(f'o jogador {jogador["nome"]} jogou {len(jogador["gols"])} partidas.')
for i, v in enumerate(jogador['gols']):
    print (f'   => na partida {i}, fex {v} gols. ')
print(f' o total de gols foi {jogador["total"]} gols. ')