sexo = str(input('digite seu sexo: [M/F] : ')).strip().upper()[0]
idade = int(input('informe sua idade : '))
while sexo not in 'MF':
    sexo = str(input(' dados invalidos. \npor favor informe seu sexo [M/F')).strip().upper()[0]
print('sexo {} registrado com sucesso'.format(sexo))