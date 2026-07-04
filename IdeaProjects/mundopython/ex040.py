n1 = float(input('digite a primeira nota: '))
n2 = float(input('digite a segunda nota: '))
media = (n1 + n2) / 2
if media >= 7 :
    print('nota : {:.1f} \nAprovado! '.format(media))
elif media >= 5 and media < 7 :
    print('nota : {:.1f} \nExame! '.format(media))
else :
    print('nota : {:.1f} \nReprovado! '.format(media))