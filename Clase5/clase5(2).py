# importaciones, librerias
import random

sensorCarrito = random.randint(60, 100)
sensorTemperatura = random.randint(18, 35)

print("IMECAS:", sensorCarrito)
print("Temperatura:", sensorTemperatura)

if sensorCarrito > 85 and sensorTemperatura < 28:
    print("Calidad mala del aire y temperatura optima")
else:
    print("Calidad buena del aire, temperatura mala")
    