# Pilas

# Son colecciones de elementos ordenados que únicamente permiten dos acciones:
# • Añadir un elemento a la pila.
# • Sacar un elemento de la pila.

# La peculiaridad es que el último elemento en entrar es el primero en salir.
# En inglés se conocen como estructuras LIFO (Last In First Out).

# Las podemos crear como listas normales y añadir elementos al final con el append():

pila = [3, 4, 5]
pila.append(6)
pila.append(7)
print(pila)  # Salida: [3, 4, 5, 6, 7]

# Para sacar los elementos utilizaremos el método pop().
# Al utilizar este método devolveremos el último elemento, pero también lo borraremos:

print(pila.pop())  # Salida: 7
print(pila)        # Salida: [3, 4, 5, 6]

# Si queremos trabajar con él deberíamos asignarlo a una variable:

numero = pila.pop()
print(numero)  # Salida: 6

# Si vamos sacando elementos llegará un momento en que la pila estará vacía
# y dará error porque no podrá sacar nada más:

# pila.pop()  # IndexError: pop from empty list

# Colas

# Son colecciones de elementos ordenados que únicamente permiten dos acciones:
# • Añadir un elemento a la cola.
# • Sacar un elemento de la cola.

# La peculiaridad es que el primer elemento en entrar es el primero en salir.
# En inglés se conocen como estructuras FIFO (First In First Out).

# Debemos importar la colección deque manualmente para crear una cola:

from collections import deque

cola = deque()
print(cola)  # Salida: deque([])

# Podemos añadir elementos al crear la cola pasándolos en una lista:

cola = deque(['Hector', 'Juan', 'Miguel'])
print(cola)  # Salida: deque(['Hector', 'Juan', 'Miguel'])

# Luego podemos seguir añadiéndolos utilizando el método append():

cola.append('Maria')
cola.append('Arnaldo')
print(cola)  # Salida: deque(['Hector', 'Juan', 'Miguel', 'Maria', 'Arnaldo'])

# La parte interesante es a la hora de sacar los elementos,
# pues en esta ocasión utilizaremos el método popleft().
# Hace lo mismo que pop() pero los extrae por la parte izquierda,
# que sería el principio de la cola:

print(cola.popleft())  # Salida: 'Hector'
print(cola)            # Salida: deque(['Juan', 'Miguel', 'Maria', 'Arnaldo'])

# Además, al igual que antes debemos asegurarnos de almacenar los elementos al sacarlos
# o los perderemos:

persona = cola.popleft()
print(persona)  # Salida: 'Juan'
print(cola)     # Salida: deque(['Miguel', 'Maria', 'Arnaldo'])