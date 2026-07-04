ano = int(input('digite o ano : '))
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print('o ano é bissesto. ')
else:
    print('o ano não é bissesto')