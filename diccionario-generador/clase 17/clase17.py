#El maestro no asistio a la clase 15 y 16
#Pilas
#Principio FIFO (first in, first out)

pila = []
#Agregar elementos a la pila
pila.append(1)
pila.append(2)
pila.append(3) 
pila.append(4)

print(pila) # Salida: [1, 2, 3, 4]

#Seleccionar elemento de la pila
print(pila.pop()) # Salida: 4


#QUEUE - Cola

from collections import deque

cola = deque()

print(type(cola))
cola.append("Marco")
cola.append("Ana")
cola.append("Kitzia")

#Acceder a los elementos
elemento1 = cola.popleft()