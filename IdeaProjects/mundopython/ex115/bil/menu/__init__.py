def ln():
    return '-' * 30


def cabecalho(msg):
    print(ln())
    print(msg.center(30))
    print(ln())

def inicio(lista):
    cabecalho('MENU PRINCIPAL')
    c = 1
    for i in lista:
        print(f'{c} {i}'.center(30))
        c += 1
    print(ln())

