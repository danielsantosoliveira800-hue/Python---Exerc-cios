pessoa = {}
cad = []
soma = media = 0
while True:
    pessoa ['nome'] = str(input('nome : '))
    pessoa ['idade'] = int(input('idade : '))
    soma += pessoa ['idade']
    while True:
        sexo1 = input('digite seu sexo : [M/F] : ')
        if sexo1 in 'mf':
            pessoa ['sexo'] = str(sexo1)
            break
        else:
            print('digite um sexo valido.')
    cad.append(pessoa.copy())
    while True:
        opc = str(input('deseja continuar ? [S/N] : '))
        if opc in 'sn':
            break
    if opc == 'n':
        break
print(f'o total de pessoas cadastradas é {len(cad)}')
media = soma / len(cad)
print(f'a media de idade é de {media:5.2f}.')
print('as mulhres cadastradas foram ', end = '')
for p in cad:
    if p['sexo'] in 'f':
        print(f'{p["nome"]}', end = '')
print()
print('lista das pessoas que estão acima da média :')
for p in cad:
    if p['idade'] >= media:
        for k, v in p.items():
            print(f'{k} = {v}.', end=' | ')
        print()