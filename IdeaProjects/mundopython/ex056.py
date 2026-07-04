mm20 = 0
hm = 0
nmn = ''

for c in range(0, 6):

    sexo = input('Digite seu sexo [M/F]: ').lower()

    if sexo != 'm' and sexo != 'f':
        print('Opção inválida')
    else:
        nome = input('Digite seu nome: ')
        idade = int(input('Digite sua idade: '))

        if sexo == 'm':
            if hm == 0 or idade > hm:
                hm = idade
                nmn = nome

        elif sexo == 'f':
            if idade < 20:
                mm20 += 1

print('O homem mais velho foi {} e sua idade é {}'.format(nmn, hm))
print('A quantidade de mulheres com menos de 20 anos é', mm20)
