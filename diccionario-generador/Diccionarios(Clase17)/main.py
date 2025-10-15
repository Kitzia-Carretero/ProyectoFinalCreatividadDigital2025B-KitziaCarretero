from names import names
from last_name import last_name

#print(names)
#print(last_name)

#Crear una funcion que genere nombres completos
#Utilizando los arreglos de los archicos name y last_name

#TIP: Todo esto de forma aleatoria
import random

def generar_nombre_completo():
    nombre = random.choice(names)
    apellido = random.choice(last_name)
    nombre_completo = f"{nombre} {apellido}"
    return nombre_completo

print(generar_nombre_completo())

#Crear una funcion que genere 100 nombres completos
def generar_nombres_completos(cantidad):
    nombres_completos = []
    for _ in range(cantidad):
        nombres_completos.append(generar_nombre_completo())
    return nombres_completos
    
print(generar_nombres_completos(100))

#Funcion aletoria (Solucion del maestro)

# def aleatoria():
#    return random.randint(0, 999)

# for i in range(100):
#    print(f"{names[aleatoria()]} {aleatoria()}")

