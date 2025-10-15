#Instruccion 1

#Crear una funcion que genere un cogigo aleatorio
#la nomenclatura de la UDG que consta de 9 numeros
#debe de regresar el tipo de dato string
import random
from names import names
from last_name import last_name

#def generar_codigo_udg():
    #return ''.join(str(random.randint(0, 9)) for _ in range(9))

#Otras soluciones, 1.
def generar_codigo_udg2():
    return f"{random.randint(0, 9)}{random.randint(0, 9)}{random.randint(0, 9)}{random.randint(0, 9)}{random.randint(0, 9)}{random.randint(0, 9)}{random.randint(0, 9)}{random.randint(0, 9)}{random.randint(0, 9)}"

#Solucion 2
    #return str(random.randint(225000000, 22600000000))


#Instruccion 2
#Crear una funcion que genere un diccionario siguiendo
# el formato a continuacion

#""" names = ["Juan", "Maria", "Luis", "Ana", "Carlos", "Sofia"]
#last_names = ["Perez", "Lopez", "Garcia", "Martinez", "Hernandez"] """

#diccionario = {
#    "codigo" : "",
#   "nombre" : "",
#    "apellido_P" : "",
#    "apellido_M" : "",
#}
def generar_diccionario():
    return {
        "codigo" : generar_codigo_udg2(),
        "nombre" : names[random.randint(0, 999)],
        "apellido_P" : last_name[random.randint(0, 999)],
        "apellido_M" : last_name[random.randint(0, 999)],
    }

print(generar_diccionario())