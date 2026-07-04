sal = float(input('digite o sal: '))
if sal > 1250:
    nsal = sal + (sal*0.10)
    print('o novo salario é R${:.2f}'.format(nsal))
else :
    nsal = sal + (sal*0.15)
    print('o novo salario é R${:.2f}'.format(nsal))
