s = 0
for c in range (1, 501, 2):
    if c % 3 == 0:
        print (c)
        s += c
print('fim')
print('a soma entre os numeros impares e multiplos de 3 é',s)
