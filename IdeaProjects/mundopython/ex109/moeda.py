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
