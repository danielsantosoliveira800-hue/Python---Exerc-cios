lista = []
dados = []
mp = 0
ml =0
while True :
    lista.append(str(input('nome : ')))
    lista.append(float(input('peso : ')))
    dados.append(lista[:])
    lista.clear()

    for i,v in enumerate(dados):
        if i == 0 or v[1] >= mp :
            mp = v[1]

        if i == 0 or v[1] <= ml:
            ml = v[1]

    opc = str(input('deseja continuar ? [S/N] : '))
    if opc not in 'sn':
        break

    if opc == 'n':
        break
print(f'o total de pessoas cadastradas foi : {len(dados)}')
print(f'o maior peso foi: {mp}Kg. peso de : ', end = '' )
for p in dados:
    if p[1] == mp:
        print(f' [{p[0]}]')

print(f'o menor peso foi :{ml}Kg. peso de : ', end= '')
for p in dados:
    if p[1] == ml:
        print(f' [{p[0]}]')

print('fim')

