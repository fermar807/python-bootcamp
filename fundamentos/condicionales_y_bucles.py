#condicionales
edad = 20

if edad < 18:
    print("Menor de edad")
elif edad < 65:
    print("Adulto")
else:
    print("Adulto mayor")

#bucles
for i in range(1,6): #del 1 al 5
    print(i)


contador = 0
while contador <5:
    print(contador)
    contador +=1


#combinaciones de condicionales y bucles
numero_secreto = 7
adivinanza = 0

while adivinanza != numero_secreto:
    adivinanza = int(input("Adivina el número: "))
    if adivinanza == numero_secreto:
        print("¡Correcto!")
    else:
        print("Intenta otra vez")
