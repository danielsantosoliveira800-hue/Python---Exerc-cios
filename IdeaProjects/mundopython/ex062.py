primeiro = int(input('digite o primeiro termo da PA :'))
razao = int(input('razão : '))
termo = primeiro
cont = 1
total = 0
mais = 10
while mais != 0 :
    total = total + mais
    while cont <= total:
        print(termo)
        termo += razao
        cont += 1
    print('pausa')
    mais = int(input('quantos termos mais quer mostrar ?'))
print('fim')