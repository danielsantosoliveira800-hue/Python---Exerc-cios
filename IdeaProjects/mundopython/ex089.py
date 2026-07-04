alunos = []
while True:
    aluno = []
    while True:
        name = input('digite o nome do aluno : ')
        if name.isalpha():
            aluno.append(name)
            break
        else : print('nome invalido.')
    totn = 0
    for c in range(1,3):
        while True:
            nota = input(f'digite o valor da {c}° nota : ').replace(',', '.')
            if nota.replace('.','').isdigit():
                nota = float(nota)
                aluno.append(nota)
                totn += nota
                t += 1
                break
            else:
                print('numero invalido')
    aluno.append(totn/2)
    alunos.append(aluno[:])
    while True:
        opc = input('deseja continuar ? [S/N] : ')
        if opc in 'sn':
            break
    if opc == 'n' :
        break

print('-'* 50)
print(f'{'N°':<4}{'NOME':<10}{'MÈDIA':>8}')
print('-'* 50)
for i, a in enumerate(alunos):
    print(f'{i:<4}{a[0]:<10}{a[3]:>8.1f}')
while True:
    print()
    print('-'* 40)
    opc = input('deseja ler as notas de qual aluno? : [999 para sair] :')
    if opc == '999' :
        break
    else:
        if opc.isdigit() :
            opc = int(opc)
            if opc <= len(alunos) -1:
                print(f'as notas de {alunos[opc][0]} são {alunos[opc][1:3]}')
            else:
                print('aluno enexistente.')
        else:
            print('opc invalida.')
print('fim')


