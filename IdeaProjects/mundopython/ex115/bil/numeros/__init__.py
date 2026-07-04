def leiaint(txt):
    while True:
        try:
            num = int(input(txt))
            return num
        except ValueError :
            print('ERRO: digite um numero inteiro valido.')
        except KeyboardInterrupt:
            print('\nEntrada cancelada pelo usuario.')
            return 0

def leiareal(txt):
    while True:
        try:
            n1 = input(txt).strip().replace(',','.')
            n = float(n1)
            return n
        except ValueError :
            print('ERRO: digite um numero decimal valido. ')
        except KeyboardInterrupt:
            print('\nEntrada cancelada pelo usuario.')
            return 0
