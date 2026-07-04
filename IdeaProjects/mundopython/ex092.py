from datetime import datetime
dados = {}
while True:
    name = input('digite o nome : ').strip().title()
    if name.isalpha():
        dados['nome'] = name
        break
    else :
        print('digite um nome valido.')
while True:
    nasc1 = input('digite o ano de nascimento :')
    if nasc1.strip().isdigit():
        nasc = int(nasc1)
        if 1900 <= nasc <= datetime.now().year:
            dados['idade'] = datetime.now().year - nasc
            break
        else:
            print('ano invalido.')
    else:
        print ('digite um numero inteiro : ')
while True:
    ctps1 = input('carteira de trabalho (0 não tem): ')
    if ctps1.strip().isdigit():
        dados ['ctps'] = int(ctps1)
        break
    else:
        print('digite um numerointeiro. (0 não tem)')
if dados['ctps'] != 0 :
    while True:
        ctt1 = input('digite o ano de contratação :')
        if ctt1.strip().isdigit():
            dados['contratação'] = int(ctt1)
            break
        else:
            print('digite um numero inteiro : ')
    while True:
        sal1 = input('digite o salário : ')
        sal1 = sal1.replace('.' , ',')
        if sal1.count('.') <= 1 and sal1.replace('.',',').isnumeric():
            dados['salário'] = float(sal1)
            break
        else:
            print('digite um valor valido. ')
    dados ['aposentadoria'] = (dados ['contratação'] + 35 - datetime.now().year)
    print('-' * 30)
    for k, v in dados.items():
        print (f'  -  {k} tem o valor {v}.')
else:
    if dados['ctps'] == 0:
        dados ['ctps'] = 'não consta'
        for k, v in dados.items():
            print(f'o {k} tem o valor {v}')


