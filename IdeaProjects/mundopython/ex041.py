from datetime import date
atual = date.today().year
nasc = int(input('Ano de nascimento: '))
idade = atual - nasc
print('idade', idade)
if idade < 9:
    print('categoria MIRIM')
elif idade >= 9 and idade <= 14:
    print('categoria INFANTIL')
elif idade >= 14 and idade <= 19:
    print('categoria JUNIOR')
elif idade >= 19 and idade <= 20:
    print('categoria SENIOR')
elif idade >= 20 and idade <= 21:
    print('categoria MASTER')
else:
    print('categoria MASTER')