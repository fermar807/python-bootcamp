#Saludo personalizado
#Pide el nombre y la hora actual (0–23).
#Si la hora es:
#< 12 → “Buenos días”
#< 18 → “Buenas tardes”
#≥ 18 → “Buenas noches”
#Imprime el saludo junto con el nombre.

nombre = input("Ingresa tu nombre: ")
hora = int(input("Ingresa la hora del día (0-23): "))

if hora < 0 or hora > 23:
    print("La hora debe estar entre 0 y 23.")
elif hora < 12:
    print(f"Buenos días {nombre}, son las {hora} horas")
elif hora < 18:
    print(f"Buenas tardes {nombre}, son las {hora} horas")
else:
    print(f"Buenas noches {nombre}, son las {hora} horas")
