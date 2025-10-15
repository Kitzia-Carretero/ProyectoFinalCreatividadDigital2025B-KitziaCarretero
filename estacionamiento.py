# Actividad: Gestión de un estacionamiento con colas (FIFO)

# Integrantes: Kitzia Denisse Carretero Contreras

# 1. Definir la cola del estacionamiento
# ○ Usar una estructura de cola para representar los autos dentro del estacionamiento.
# ○ Cada auto se identifica por su patente (string).

estacionamiento = []

# 2. Definir el límite del estacionamiento
# ○ Establecer una capacidad máxima (por ejemplo, 15 autos).
# ○ Si la cola está llena, un nuevo auto no puede entrar y debe ser rechazado.

# 3. Operaciones principales
# ○ Entrada de auto:
#   ■ Si hay espacio, el auto se agrega al final de la cola.
#   ■ Si no hay espacio, se muestra un mensaje indicando que el estacionamiento está lleno.
# ○ Salida de auto:
#   ■ El primer auto en entrar (el que está al frente de la cola) es el primero en salir.
#   ■ Se elimina de la cola y se muestra cuál auto salió.

# 4. Opciones del programa
# ○ Mostrar menú con las acciones:
#   ■ 1. Ingresar auto
#   ■ 2. Retirar auto
#   ■ 3. Mostrar autos en el estacionamiento
#   ■ 4. Salir

# 5. Ejecución en bucle
# ○ Mientras el usuario no elija salir:
#   ■ Preguntar la acción a realizar.
#   ■ Ejecutar la operación correspondiente.
#   ■ Mostrar el estado actual del estacionamiento después de cada acción.

# Entregar el programa en un archivo llamado estacionamiento.py
# Al principio del archivo deben estar los nombres de los dos integrantes del equipo como comentarios.
# Ambos integrantes deben subir el mismo archivo.

CAPACIDAD = 15

while True:

    print("\n=== MENÚ ESTACIONAMIENTO ===")
    print("1. Ingresar auto")
    print("2. Retirar auto")
    print("3. Ver autos dentro")
    print("4. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        # Entrada de auto
        if len(estacionamiento) < CAPACIDAD:
            placa = input("Placa del auto: ")
            estacionamiento.append(placa)
            print(f"Auto {placa} ingresado. Total: {len(estacionamiento)}")
        else:
            print("Estacionamiento lleno. Espera a que salga uno.")

    elif opcion == "2":
        # Salida de auto
        if len(estacionamiento) > 0:
            placa = estacionamiento.pop(0)   # saca el primero
            print(f"Auto {placa} retirado.")
        else:
            print("No hay autos para retirar.")
    elif opcion == "3":
        # Mostrar autos
        if estacionamiento:
            print("Autos dentro:", estacionamiento)
        else:
            print("Estacionamiento vacío.")

    elif opcion == "4":
        print("Adiós.")
        break

    else:
        print("Opción no válida.")
    

#----------------------------------------------------------------------------------------

#Solucion del maestro

# Importar utilerias de python para el uso de colas
from collections import deque

# Variable bandera para el ciclo while y determinar cuando salir del programa
flag = True

# Variable cola para almacenar los carros y de uso global
cola_carros = deque()
cola_carros.append("A4U723")
cola_carros.append("K5U96F")
cola_carros.append("F7L96B")

while flag:
    selector = int(input("\nSeleccione una opción:\n"
                         "1. Ingresar vehículo\n"
                         "2. Retirar vehículo\n"
                         "3. Mostrar vehículos\n"
                         "4. Salir\n"))
    if selector == 4:
        flag = False
        print("Saliendo del programa...")
    if selector == 1:
        if len(cola_carros) >= 5:
            print("Estacionamiento lleno, vuelva mas tarde...")
            break
        placa = input("Ingresa la placa: ")
        cola_carros.append(placa)
        print(f"Vehiculo con placa {placa} ha sido registrado exitosamente.")
    if selector == 2:
        placaretirada = cola_carros.popleft()
        print(f"Vehiculo con placa {placaretirada} fue retirado satisfactoriamente")
    if selector == 3:
        print("Vehiculos estacionados: ", cola_carros)