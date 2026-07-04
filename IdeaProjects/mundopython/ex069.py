mm20 = 0
th = 0
p18 = 0
while True :
    sexo = str(input('sexo : [m/f]...'))
    while sexo != 'm' and sexo !=  'f':
        sexo = str(input(' digite o sexo novamente : '))
    while True :
        idade = (input('idade : '))
        if idade.isdigit():
            idade = int(idade)
            break
        else :
            print('idade invalida !!')
    if idade > 18 :
        p18 += 1

    if sexo == 'm' :
      th += 1

    if sexo == 'f' :
        if idade > 20 :
            mm20 += 1

    while True:
        opc = str(input('deseja continuar ? [s/n]'))
        if opc in 'sn' :
            break
        print ('opção invalida')

    if opc == 'n':
        break
print (f'o total de pessoas com mais de 18 anos foi {p18}')
print(f'a quantidade de homens foi {th}')
print (f'a quantidade de mulheres com mais de 20 anos foi {mm20} ')

