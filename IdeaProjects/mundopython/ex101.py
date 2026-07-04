def voto(n):
    from datetime import datetime
    anoatual = datetime.now().year
    idade = anoatual - n

    if 0 <= idade < 18:
       return f'pessoas com idade {idade} tem o voto não permitido.'
    elif 18 <= idade < 65:
        return f'pessoas com idade {idade} tem o voto obrigatorio.'
    else :
        return f'pessoas com {idade} tem o voto opcional'

print('-' * 30)
nasc = int(input('em que ano voçê nasceu ? '))
r = voto(nasc)
print (r)
