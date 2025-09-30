año = int(input("Ingresa un año: "))

if año % 400 == 0:
    print("Bisiesto")
elif año % 100 == 0:
    print("No bisiesto")
elif año % 4 == 0:
    print("Bisiesto")
else:
    print("No bisiesto")
