# Loops o Bucles

# Esta instrucción nos permite repetir un bloque de código varias veces,
# hasta que se cumpla una condición determinada.
# Esta instruccion ejecuta n veces una parte del código.

#Se utiliza con la palabra reservada "for"

# i representa un contador que va desde 0 hasta n-1
# range es una función que genera una secuencia de números

#Ejemplo 1.- Realice una plana repitiendo 100 veces la siguiente frase: Sopa de caracol ehh !!
# En este ejemplo se cuenta desde 0 hasta 99

""" for i in range(100):
    print(f"Sopa de caracol ehh !!,{i}") """

#Este ejemplo cuenta desde 1 hasta 100

""" for i in range(100):
    print(f"Sopa de caracol ehh !!,{i+1}") """

# Realice un selector de numeros pares del 1 hasta el 2563

# % es el operador modulo, devuelve el residuo de una division
""" for i in range(0, 100):
    if i % 2 == 0:
        print(f"Numero par: {i}")  """

# Ejemplo 2.- Cree un programa que sume los numeros pares del 1 al 36

""" suma = 0
for i in range(1, 36):
    if i % 2 == 0:
        suma += i """
#+= es una forma corta de escribir suma = suma + i

""" print(f"La suma de los numeros pares es: {suma}") """

# Calculo media aritmetica o promedio

sumaCaptura = 0

for i in range(1, 22):
    edadCaptura = int(input(f"Ingrese su promedio, usuario {i}:"))
    suma += edadCaptura

promedio = suma / 21
print("Promedio general:", promedio)