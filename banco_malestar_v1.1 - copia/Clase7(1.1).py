# Banco del MALESTAR v1.2
import random
bandera = True
while bandera == True:

#Import random es una libreria que permite generar numeros aleatorios
#Bandera es una variable que controla el loop
#While es la palabra reservada que inicia el loop
   print("Bienvenido a este su banco suyo de usted llamado 'Banco del MALESTAR'\n")
   #\n es un salto de linea
   print("Seleccione su transaccion:")
   print("1.- Consultar saldo")
   print("2.- Retirar efectivo")
   print("3.- Hacer deposito")
   print("4.- Donaciones \n")

   selector = int(input("Ingrese el numero de la transaccion a realizar: "))

   if selector == 1:
      saldo = random.randint(0, 17000)
      print(f"Su saldo es: ${saldo}")
      otraTransaccion = int(input("Desea realizar otra transaccion? 1.- Si 2.- No: "))

      if otraTransaccion != 1:
         bandera = False

   elif selector == 2:
      saldo = random.randint(0, 17000)
      print(f"Su saldo es: ${saldo}")
      retiro = int(input("Ingrese la cantidad a retirar: $"))
      if retiro > saldo:
         print("Fondos insuficientes")
      else:
   # Tambien puedes usar saldo = {saldo - retiro}
         saldo -= retiro
         print(f"Retiro exitoso. Su nuevo saldo es: ${saldo}")
      otraTransaccion = int(input("Desea realizar otra transaccion? 1.- Si 2.- No: "))
      if otraTransaccion != 1:
         bandera = False

   elif selector == 3:
      saldo = random.randint(0, 17000)
      print(f"Su saldo es: ${saldo}")
      deposito = int(input("Ingrese la cantidad a depositar: $"))
      saldo -= deposito
      print(f"Deposito exitoso. Su nuevo saldo es: ${saldo}")
      otraTransaccion = int(input("Desea realizar otra transaccion? 1.- Si 2.- No: "))
      if otraTransaccion != 1:
         bandera = False

   elif selector == 4:
      saldo = random.randint(0, 17000)
      print(f"Su saldo es: ${saldo}")
      donacion = int(input("Ingrese la cantidad a donar: $"))
      saldo -= donacion
      print(f"Donacion exitosa. Su nuevo saldo es: ${saldo}")
      print(f"Gracias por su donacion de ${donacion}.")
   else:
      print("Opcion no valida. Por favor, seleccione una transaccion valida.")
      otraTransaccion = int(input("Desea realizar otra transaccion? 1.- Si 2.- No: "))
      if otraTransaccion != 1:
         bandera = False
print("Gracias por usar el Banco del Malestar, vuelva pronto.")