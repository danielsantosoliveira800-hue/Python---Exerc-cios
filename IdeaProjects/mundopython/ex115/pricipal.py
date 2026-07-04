from ex115.bil import numeros, menu, arquivo
from time import sleep

arq = 'cadastrados.txt'
if not arquivo.arqexiste(arq):
    arquivo.criararquivo(arq)

menu.inicio(['ver pessoaas cadastradas', 'cadastrar nova pessoa', 'sair do sistema'])

while True:
    n = numeros.leiaint('digite uma opção: ')
    if n == 1:
        arquivo.lerarquivo(arq)
    elif n == 2:
        menu.cabecalho('NOVO CADASTRO')
        nome = str(input('nome: '))
        idade = numeros.leiaint('idade: ')
        arquivo.cadastrar(arq, nome, idade)
    elif n == 3:
        menu.cabecalho('saindo do sistema....')
        break
    else:
        print(menu.ln())
        print('digite uma opção valida.')
        sleep(1)
print(menu.ln())