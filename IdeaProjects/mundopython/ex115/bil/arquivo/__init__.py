from ex115.bil import menu
def arqexiste(nome):
    try:
        a = open(nome, 'rt')
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True

def criararquivo(nome):
    try:
        a = open(nome, 'wt+')
        a.close()
    except:
        print('Houve um erro ao criar o arquivo. ')
    else:
        print(f'o arquivo {nome} foi criado com sucesso. ')

def lerarquivo(nome):
    try:
        a = open(nome, 'rt')
    except:
        print('houve um erro ao abrir o arquivo. ')
    else:
        menu.cabecalho('PESSOAS CADASTRADAS')
        for linha in a:
            dado= linha.split(';')
            dado[1] = dado[1].replace('\n' , '')
            print(f'{dado[0]:.<30}{dado[1]:>3} anos')
        a.close()

def cadastrar(arq, nome='desconhecido', idade=0):
    try:
        a = open(arq, 'at')
    except:
        print('houve um erro ao tentar abrir o arquivo. ')
    else:
        try:
            a.write(f'{nome};{idade}\n')
        except:
            print('erro ao escrever os dados. ')
        else:
            print(f'novo registro de {nome} adicionado. ')
            a.close()
