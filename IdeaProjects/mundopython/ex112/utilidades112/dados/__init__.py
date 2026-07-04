def leiareal(msg):
    while True:
        entrada = input(msg).strip()
        entrada.replace(',' , '.')

        if entrada.isnumeric() or (entrada.count('.') == 1 and entrada.replace('.' ,'').isnumeric()):
            numero= float(entrada)

            if numero > 0:
                return numero
            else:
                print(f'ERRO: o numero deve ser maior que zero.')
        else:
            print('ERRO: o numero é invalido.')

def leiaint(msg):
    while True:
        v = input(msg).strip()
        if v and v.lstrip('+-').isdigit():
            return int(v)