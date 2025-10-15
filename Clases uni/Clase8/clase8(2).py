#Funciones en python

#Funciones son maquinas que pueden o no introducir datos y devolver o arrojar datos

#Declaracion de funciones

""" def suma(a, b):
   return a + b """

"""   print("La suma de a + b = ", a + b)

suma(3, 3)
suma(10, 5)
suma(-7, 8) """

""" def resta(a, b):
   return a - b """

"""  print("La resta de a - b = ", a - b)

resta(10, 5)
resta(5, 10)
resta(-17, 8)
 """
""" def multiplicacion(a, b):
   return a * b """
"""  print("La multiplicacion de a * b = ", a * b)

multiplicacion(10, 5)
multiplicacion(20, 2)
multiplicacion(-4, 8) """

""" def division(a, b):
   if b == 0:
      return "Error: Division por cero no es permitida"
   else:
      return a / b """
""" print("La division de a / b = ", a / b)

division(15, 5)
division(4, 20)
division(100, 5) """

# Llamado a la funcion

""" def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: división por cero"

def calculadora(a, b, operacion):
    if operacion == "suma":
        return suma(a, b)
    elif operacion == "resta":
        return resta(a, b)
    elif operacion == "multiplicacion":
        return multiplicacion(a, b)
    elif operacion == "division":
        return division(a, b)
    else:
        return "Operación no válida" """

# Interfaz de usuario
""" print("Calculadora básica")
print("Operaciones disponibles: suma, resta, multiplicacion, division")
num1 = int(input("Ingrese el primer número: "))
num2 = int(input("Ingrese el segundo número: "))
operacion = input("Ingrese la operación a realizar: ")

resultado = calculadora(num1, num2, operacion)
print(f"Su resultado es: {resultado}") """

#Hacer una funcion que calcule el area de un circulo, triangulo y cuadrado

""" import math
def area_circulo(radio):
   return math.pi * radio ** 2
print(area_circulo(5)) """

#Return es una palabra reservada que indica el valor que va a devolver la funcion.
#Es importante return para que la funcion pueda ser reutilizable. Eso es, que pueda
#ser llamada varias veces con diferentes valores de entrada.
#def es la palabra reservada que indica el inicio de una funcion

""" def area_triangulo(base, altura):
   return (base * altura) / 2
print(area_triangulo(10, 5))

def area_cuadrado(lado):
   return lado ** 2
print(area_cuadrado(4)) """

#Hacer funcion para sacar el perimetro del circulo, triangulo y cuadrado
""" def perimetro_circulo(radio):
   return 2 * math.pi * radio
print(perimetro_circulo(5))

def perimetro_triangulo(lado1, lado2, lado3):
   return lado1 + lado2 + lado3
print(perimetro_triangulo(3, 4, 5))

def perimetro_cuadrado(lado):
   return lado * 4
print(perimetro_cuadrado(4)) """

# Hacer una calculadora que saque el area de las 3 figuras
""" def calculadora_area(figura, *args):
   if figura == "circulo":
      return area_circulo(*args)
   elif figura == "triangulo":
      return area_triangulo(*args)
   elif figura == "cuadrado":
      return area_cuadrado(*args)
   else:
      return "Figura no valida"
   
print("Calculadora de areas")
print("Figuras disponibles: circulo, triangulo, cuadrado")
figura = input("Ingrese la figura para calcular el area: ").lower()
if figura == "circulo":
   radio = float(input("Ingrese el radio del circulo: "))
   resultado = calculadora_area(figura, radio)
   print(f"El area del circulo es: {resultado}")

elif figura == "triangulo":
   base = float(input("Ingrese la base del triangulo: "))
   altura = float(input("Ingrese la altura del triangulo: "))
   resultado = calculadora_area(figura, base, altura)
   print(f"El area del triangulo es: {resultado}")

elif figura == "cuadrado":
   lado = float(input("Ingrese el lado del cuadrado: "))
   resultado = calculadora_area(figura, lado)
   print(f"El area del cuadrado es: {resultado}") """

