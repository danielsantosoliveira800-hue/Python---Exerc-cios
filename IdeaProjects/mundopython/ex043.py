peso = float(input(' digite seu peso em KG : '))
altura = float(input(' digite sua altura em M : '))
imc = peso / (altura ** 2)
print (' imc : {:.2f}'. format(imc))
if imc < 18.5 :
    print (' abaixo do peso !')
elif imc >= 18.5 and imc < 25 :
    print (' peso ideal')
elif imc >= 25 and imc < 30 :
    print (' sobrepeso !')
elif imc >= 30 and imc < 40 :
    print ('obesidade !')
else :
    print (' obesidade morbida !')