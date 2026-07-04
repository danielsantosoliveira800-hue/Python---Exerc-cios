from datetime import date
ano = date.today().year
print('ano atual : {}'.format(ano))
anonasc = int(input('ano de nascimento: '))
idade = ano - anonasc
print('idade', idade)
if idade < 18:
    fal = 18 - idade
    print ('voçe não precissa se alistar ainda! Ainda falta {} anos'.format(fal))
elif idade == 18:
    print('voçe deve se alistar com esssa idade!')
else:
    tempo = idade - 18
    print('voçe ja deve estar alistado a {} anos'.format(tempo))