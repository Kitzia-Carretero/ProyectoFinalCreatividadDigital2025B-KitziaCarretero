#loop-while o Bucle
#Este es un loop que se ejecuta mientras una condición sea verdadera.

# El loop while se utiliza cuando no sabemos cuántas veces se va a repetir un bloque de código,
# pero sí sabemos la condición que debe cumplirse para que el loop continúe ejecutándose.

#Como su nombre lo indica, el bucle while ejecuta una instruccion
# basandose en un(unos) argumento(s) logicos

# Banco del MALESTAR v1.0
import random
#Import random es una libreria que permite generar numeros aleatorios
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
elif selector == 3:
   saldo = random.randint(0, 17000)
   print(f"Su saldo es: ${saldo}")
   deposito = int(input("Ingrese la cantidad a depositar: $"))
   saldo -= deposito
   print(f"Deposito exitoso. Su nuevo saldo es: ${saldo}")
elif selector == 4:
   donacion = int(input("Ingrese la cantidad a donar: $"))
   print(f"Gracias por su donacion de ${donacion}.")
else:
   print("Opcion no valida. Por favor, seleccione una transaccion valida.")
