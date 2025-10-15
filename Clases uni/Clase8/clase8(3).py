# FUNCION TIRAR DADO

""" def tirar_dado():
    return random.randint(1, 6)

bandera = True

while bandera:
    selector = input("Presione cualquier tecla para tirar el dado o 'q' para salir: ")
    if selector == 'q':
         bandera = False
         print("Gracias por jugar. Hasta luego!")
    else:
          print("Tirando el dado...")
          time.sleep(3)  # Pausa de 1 segundo para simular el lanzamiento
          print(f"Has sacado un {tirar_dado()}") """

# Hacer dos dados virtuales y sumar sus resultados
import random
import time

def tirar_dos_dados():
    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)
    return dado1, dado2, dado1 + dado2

bandera = True

while bandera:
    selector = input("Presione cualquier tecla para tirar los dados o 'q' para salir: ")
    if selector == 'q':
         bandera = False
         print("Gracias por jugar. Hasta luego!")
    else:
        print("Tirando dos dados...")
        time.sleep(3)
        dado1, dado2, suma = tirar_dos_dados()
        print(f"Has sacado un {dado1} y un {dado2}. La suma es {suma}.")