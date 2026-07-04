tabela = ('flamengo','palmeira','cruzeiro','mirassol','fluminense','botafogo','bahia','são paulo','grêmio','redbull','atl mineiro','santos','corinthians','vasco','vitoria','internacional','ceara','fortaleza','juventude','sport')
print('os primeiros cinco colocados foram : ')
for c in range (0,5):
        print (f'time: {tabela[c]} || pos : {c+1}')

for i in range (1,5):
    print(f'os ultimos  4 times são : {tabela[-i]}')

print ('a tabela em ordem alfabtica é : ')
for e in sorted(tabela):
    print(e)

time = str(input('qual time deseja consultar ? '))
posicao = tabela.index(time)
print(f'o time {time} esta na posição {posicao}')