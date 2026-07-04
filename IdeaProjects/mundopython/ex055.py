mip = 0
mep = 0
for c in range (0, 6):

    peso = float(input('digite o seu peso : KG '))

    if mep > peso or mep == 0:
        mep = peso

    if peso == 0 or peso > mip :
        mip = peso


print('o maior peso digitado foi :',mip)
print('o menor peso digitado foi :',mep)
