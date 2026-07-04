while True :
    saque = (input('qual o valor deseja sacar ?'))
    if saque.isdigit():
        saque = int(saque)
        if saque > 0 :
            break
        else :
            print('o valor deve ser maior do que 0. ')
    else :
        print ('valor invalido.')
total= saque
ced = 50
totced = 0
while True :
    if total >= ced:
        total -= ced
        totced += 1
    else :
        if totced > 0 :
            print (f'o total de {totced} cedulas de {ced}.')
        if ced == 50 :
            ced = 20
        elif ced == 20 :
            ced = 10
        elif ced == 10 :
            ced = 1
        totced = 0
        if total == 0 :
            break