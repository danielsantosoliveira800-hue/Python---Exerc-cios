def leiaint(msg):
    while True:
        v = input(msg).strip()
        if v and v.lstrip('+-').isdigit():
            return int(v)
        print('numero inteiro invalido.')


n = leiaint('digite um numero: ')
print(f'você acabou de digitar o numero {n}')