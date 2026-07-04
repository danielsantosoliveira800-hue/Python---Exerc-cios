itens = ('lapis', 1.50,
         'borracha', 2.00,
         'caderno', 20.49,
         'estojo', 10.00,
         'transferidor', 7.50,
         'compasso', 18.40,
         'mochila', 90.70,
         'livro', 32.20,
         'canetas', 16.55)

print('-'* 40)
print(f'{"TABELA DE ITENS":^40}')
print('-'* 40)
for pos in range (0, len(itens)):
    if pos % 2 == 0 :
        print(f'{itens[pos]:.<30}', end='')
    else :
        print(f'R$ {itens[pos]: > 5.2f}')