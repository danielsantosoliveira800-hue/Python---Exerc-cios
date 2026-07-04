def fat(n, show = True):
    """
    --> CALCULANDO FATORIAL
    :param n: numeros a ser faturado
    :param show: True=mostrar detalhes do calculo, False=mostrar somente resultado.
    :return: o valor fatorial de um numero.
    """
    f = 1
    for c in range(n, 0, -1):
        if show:
            print(c, end='')
            if c > 1:
                print(' X ', end='')
            else:
                print(' = ', end='')
        f *= c
    return f
n = int(input('digite um numero : '))
print(fat(n))