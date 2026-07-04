from time import sleep
def contador(i,f,p):
    if p == 0:
        p = 1
    if i < f:
        for c in range(i,f+1,p):
            print (c, end =', ', flush = True)
            sleep(0.3)
        print()
    else :
        for c in range(i, f-1, -p):
            print(c, end = ', ', flush = True)
            sleep(0.3)
        print()

def ml():
    print('-' * 25)
    print()

ml()
contador(0,10,1)
ml()
contador(10,0,2)
ml()
while True:
    inicio = int(input('inicio : '))
    fim = int(input('fim : '))
    if inicio == fim :
        print('o inicio deve ser diferente do fim.')
    else:
        passo = int(input('passo : '))
        ml()
        break
contador(inicio, fim, passo)