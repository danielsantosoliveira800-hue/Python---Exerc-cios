palavras = ('aprender','progamar','linguagem','python','curso','gratis',
            'estudar','praticar','trabalhar','mercado','progamar','futuro')

for p in palavras :
    print(f'\nna palavra {p.upper()} temos', end=' ')
    for letra in p:
        if letra.lower() in 'aeiou':
            print(letra, end=' ')