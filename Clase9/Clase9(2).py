#Codigo de lavadora

bandera = True
import time

while bandera:
    print("Bienvenido al sistema de selección de lavado")
    print("Seleccione el tipo de lavado: ")
    print("1.-Ropa Delicada")
    print("2.-Ropa Normal")
    print("3.-Ropa Muy Sucia")

    selector = int(input("Seleccione el numero de lavado a realizar: "))

    if selector == 1:
        print("Seleccionas Ropa Delicada")
        print("Desea comenzar el lavado? S/N")
        iniciar = input().upper()
        if iniciar == "N":
            bandera = False
            print("Lavado cancelado. Hasta luego!")
        else:
            print("Iniciando ciclo de lavado...")

        Temperatura1 = 30
        print(f"El lavado se realizara a {Temperatura1} grados")

        print("Tiempo estimado de lavado: 30 minutos")
        time.sleep(30)

        print("Lavado finalizado. Puede retirar su ropa.")
        print("Desea realizar otro lavado? S/N")
        repetir = input().upper()
        if repetir == "N":
            bandera = False
            print("Gracias por usar el sistema de seleccion de lavado. Hasta luego!")


    elif selector == 2:
        print("Seleccionas Ropa Normal")
        print("Desea comenzar el lavado? S/N")
        iniciar = input().upper()
        if iniciar == "N":
            bandera = False
            print("Lavado cancelado. Hasta luego!")
        else:
            print("Iniciando ciclo de lavado...")
        time.sleep(45)
        Temperatura2 = 40
        print(f"El lavado se realizara a {Temperatura2} grados")

        print("Tiempo estimado de lavado: 45 minutos")

        print("Lavado finalizado. Puede retirar su ropa.")
        print("Desea realizar otro lavado? S/N")
        repetir = input().upper()
        if repetir == "N":
            bandera = False
            print("Gracias por usar el sistema de seleccion de lavado. Hasta luego!")
        
    elif selector == 3:
        print("Seleccionas Ropa Muy Sucia")
        print("Desea comenzar el lavado? S/N")
        iniciar = input().upper()
        if iniciar == "N":
            bandera = False
            print("Lavado cancelado. Hasta luego!")
        else:
            print("Iniciando ciclo de lavado...")
            Temperatura3 = 60
            print(f"El lavado se realizara a {Temperatura3} grados")

        print("Tiempo estimado de lavado: 60 minutos")
        
        time.sleep(60)

        print("Lavado finalizado. Puede retirar su ropa.")
        print("Desea realizar otro lavado? S/N")
        repetir = input().upper()
        if repetir == "N":
            bandera = False
            print("Gracias por usar el sistema de seleccion de lavado. Hasta luego!")

    else:
        print("No sea pendejo, elija bien.")
