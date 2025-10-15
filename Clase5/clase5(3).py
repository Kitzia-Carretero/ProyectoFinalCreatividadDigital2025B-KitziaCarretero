# ELIF
import random

sensorMovimiento = True
sensorDistancias = random.randint(10, 100)

print("Distancia en tiempo real:", sensorDistancias)

if sensorMovimiento:
    print("Movimiento detectado")
elif sensorDistancias < 20:
    print("Frena")
elif sensorDistancias > 50:
    print("Acelera")
elif sensorDistancias > 90 and sensorDistancias <= 100:
    print("Baja la velocidad, las multas estan caras")

# Ejemplo con if
numero = 10
if numero > 5:
    print("El numero es mayor a 5")

# Ejemplo con if-else
edad = 16
if edad >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")

#Ejemplo con if-elif-else
nota = 7
if nota >= 9:
    print("Excelente")
elif nota >= 7:
    print("Aprobado")
elif nota >= 5:
    print("Suficiente")
else:
    print("Reprobado")