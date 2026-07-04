nex = ('zero', 'um', 'dois', 'três','quatro','cinco','seis','sete','oito','nove','dez','onze','doze','treze','quatorze','quinze','dezesseis','dezesete','dezoito','dezenove','vinte')
while True :
    numero = str(input('digite o numero desejado :'))
    if numero.strip('-').isdigit():
        numero = int(numero)
        if 0 <= numero <= 20:
            break
        else :
            print('fora do intervalo.')
    else:
        print('digite um numero :')
print(f'{numero} : voçê digitou {nex[numero]}')