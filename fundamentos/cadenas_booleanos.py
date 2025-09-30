#cadenas de texto
nombre = "Fernando"
saludo ="Hola, " +nombre+"!"

#formateo con f-strings
edad = 28
print(f"{nombre} tiene {edad} años.")

#booleanos y comparaciones
es_adulto = edad >=18
print("Es adulto:", es_adulto)

#operadores logicos
tiene_permiso = True
puede_entrar = es_adulto and tiene_permiso
print("Puede entrar: ", puede_entrar)