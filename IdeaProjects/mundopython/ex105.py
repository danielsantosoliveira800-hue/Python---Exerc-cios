def notas(numeros, sit = False):
    dic = {}
    dic['total'] = len(numeros)
    dic['maior'] = max(numeros)
    dic['menor'] = min(numeros)
    dic['media'] = sum(numeros)/len(numeros)
    if sit:
        if dic['media'] >= 7:
            dic['situação'] = 'boa'
        elif dic['media'] >= 5:
            dic['situação'] = 'regular'
        else:
            dic['situação'] = 'ruim'
    return dic


lista = []
while True:
    while True:
        nota = input('digite a nota do aluno : ')
        nota = nota.replace('.', ',')
        if (nota.isnumeric() or (nota.count(',') == 1 and nota. replace('.', '').isnumeric())):
            n = float(nota)
            if 0 <= n <= 10:
                lista.append(n)
                break
            else:
                print('Erro : o numero deve estar entre 0 e 10.')
        else:
            print('digite um numero valido.')

    while True:
        opc = input('deseja continuar ? [s/n] : ')
        if opc in 'sn':
                    break

    if opc == 'n':
        break
if lista:
    result = notas(lista)
    print(result)
else:
    print('nao foi encontrada nenhuma nota.')