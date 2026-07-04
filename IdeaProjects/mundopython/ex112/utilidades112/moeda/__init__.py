def metade(p=0, formato=False):
    r = p/2
    return r if formato is False else moeda(r)


def dobro(p=0, formato=False):
    r = p*2
    return r if formato is False else moeda(r)

def menos10(p=0, t=0, formato=False):
    r = p - (p * t / 100)
    return r if formato is False else moeda(r)


def mais10(p=0, t=0, formato=False):
    r = p + (p * t / 100)
    return r if formato is False else moeda(r)

def moeda(p=0, moeda='R$' ):
    return f'{moeda}{p:.2f}'.replace('.', ',')

def resumo(preco, taxa):
    print('-'* 60)
    print('RESULTADO DE VALORES'.center(55))
    print('-'* 60)
    print(f'{f"metade de {moeda(preco)} é:":.<50}  {metade(preco, True)} ')
    print(f'{f"dobro de {moeda(preco)} é:":.<50}  {dobro(preco, True)}')
    print(f'{f"valor de {moeda(preco)} com {taxa}% de aumento é :":.<50}  {mais10(preco, taxa, True)}')
    print(f'{f"valor de {moeda(preco)} com {taxa}% de desconto é :":.<50}  {menos10(preco, taxa, True)}')
