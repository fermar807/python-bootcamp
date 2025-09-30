#entrada de datos del usuario
nombre = input("¿Cuál es tu nombre? ")
edad = input("¿Cuántos años tienes? ")

#input siempre devuelve texto (string)
print("Tipo de edad antes de convertir: ", type(edad))

#conversión de tipos
edad = int(edad) #convierte el string a número entero
print("Tipo de edad después de convertir: ", type(edad))

#uso de los datos
print(f"Hola {nombre}, el proximo año tendrás {edad+1} años.")