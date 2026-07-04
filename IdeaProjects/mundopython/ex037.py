num = int(input('digite um número inteiro : '))
print("""digite a opção de conversão : 
1] binario
2] octal
3] hexadecimal

""")
opc = int(input('opção : '))

if opc == 1:
    print('o número {} convertido para binario é {}'.format(num, bin(num)[2:]))
elif opc ==2 :
    print ('o numero {} convertido para octal é {}'.format(num, oct(num)[2:]))
elif opc == 3 :
    print ('o numero {} convertido para hexadecimal è {}'.format(num, hex(num)[2:]))
else :
    print('opção invalida. ')