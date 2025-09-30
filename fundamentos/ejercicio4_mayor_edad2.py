#Pide la edad del usuario.
#Muestra un mensaje según la edad:
#<18 → "Menor de edad"
#18–64 → "Adulto"
#>=65 → "Adulto mayor"

edad = int(input("Ingresa tu edad: "))

if edad < 18:
    print("Menor de edad")
elif edad < 65:
    print("Adulto")
else:
    print("Adulto mayor")