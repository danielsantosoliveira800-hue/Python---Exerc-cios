exp = str(input('digite a expressão : '))
lista =[]
for sim in exp:
    if sim == '(' :
        lista.append('(')
    elif sim == ')' :
        if len(lista) > 0 :
            lista.pop()
        else:
            lista.append(')')
            break
if len(lista) == 0 :
    print('sua expressão é valida. ')
else :
    print('sua expressão é invalida.')