dic = {}
while True:
    name = input('digite o nome do aluno : ').strip()
    if name.isalpha():
        dic['nome'] = name
        break
    else:
        print('digite um nome valido')
while True:
    valor = input('digite a media do aluno : ')
    valor = valor.replace(',','.')
    if (valor.isnumeric() or (valor.count('.') == 1 and valor.replace('.','').isnumeric())):
        media = (float(valor))
        if 0 <= media <= 10:
            dic ['media'] = media
            break
        else:
            print('a media deve estar entre 0 e 10 :')
    else:
        print('média invalida')
if dic['media'] < 7:
    dic ['situação'] = 'reprovado'
else :
    dic ['situação'] = 'aprovado'

for k, v in dic.items():
    print (f'{k} : {v}')