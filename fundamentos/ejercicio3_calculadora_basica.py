#Calculadora básica
#Pide dos números y una operación (+, -, *, /).
#Haz la operación elegida.
#Si el usuario pone algo distinto, indica que no es válido.

numero1 = int(input("Ingresa un número: "))
numero2 = int(input("Ingresa otro número: "))
operacion = input("digita la operación a realizar +,-,*,/: ")

if operacion == "+":
    print("Resultado: ", numero1+numero2)
elif operacion=="-":
    print("Resultado: ", numero1-numero2)
elif operacion=="*":
    print("Resultado: ", numero1*numero2)
elif operacion=="/":
    print("Resultado: ", numero1/numero2)
else:
    print("Operación inválida")