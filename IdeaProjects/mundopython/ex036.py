sal = float(input('Digite o valor do seu salario : R$'))
valor = float(input('Digite o valor do imovel : '))
qtd = int(input('Em quantas parcelas deseja pagar ? '))
parcelas = valor / qtd
if qtd <= 0 :
    print('invalido')
else:
    if qtd == 1 :
        print ('pagamento a vista')
        print('valor : R${:.2f}'.format(valor))
    elif parcelas > (sal * 0.30) :
        print ('financiamento negado!! ')
    else :
        print ('financiamento aprovado!')
        print('valor : R${:.2f}'.format(parcelas))