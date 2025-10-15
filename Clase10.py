#FUNCIONES

#Definicion
#Una funcion es un bloque de codigo que se puede reutilizar
#Se define con la palabra reservada def

#Maquinab que trnasformma datos. Recibe entradas o no y arroja salidas o no

#Ejemplo de aplicacion
#Calcular el area de un rectangulo
""" def area_rectangulo(base, altura):
    return base * altura """
#Llamada a la funcion
""" print(area_rectangulo(5, 10)) """

#Modulizar el codigo
# Puede o no tener parametros

""" def saludar(nombre, edad):
    print(f"Hola{nombre}, tienes {edad} años") """

#Realizar un programa que simule el juego piedra, papel y tijera
#Usted como usuario jugara vs la maquina y tomara la decision
#ganar o perder segun la logica vista en el curso

#Papel > Piedra > Tijera
import random
import time
bandera = True
while bandera:
    computadora = random.randint(1, 3)


    print("Bienvenido al juego de piedra, papel o tijera.\n")
    print("1.- piedra")
    print("2.- papel")
    print("3.- tijera")
    print("4.- Salir")
    selector = int(input("Elige piedra, papel o tijera: "))

    if selector == 4:
        bandera = False
    elif selector == computadora:
        print ("Empate")
    elif selector == 1 and computadora == 3:
        print("Jugando...")
        time.sleep(3)
        print("Ganaste contra tijera")
    elif selector == 2 and computadora == 1:
        print("Jugando...")
        time.sleep(3)
        print("Ganaste contra piedra")
    elif selector == 3 and computadora == 2:
        print("Jugando...")
        time.sleep(3)
        print("Ganaste contra papel")
    else:
        ("Perdiste!!")