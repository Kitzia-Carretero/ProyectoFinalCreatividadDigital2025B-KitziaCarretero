#Tuplas
#Definicion:: una tupla es una coleccion de datos que no se pueden modificar
#Diferenci de las listas y arreglos
#Las listas y arreglos son mutables, lo que significa que sus elementos pueden ser cambiados, agregados o eliminados.
#Las tuplas, por otro lado, son inmutables, lo que significa que una vez que se crean, sus elementos no pueden ser modificados.
#Las tuplas se definen utilizando paréntesis () y los elementos están separados por comas.
#Caracteristicas principal:
#No se puede modificar una vez creada

tupla = (1, 2, 3, 4, 5)
print(tupla)

tuplaSinParentesis = 1, 2, 3, 4
print(tuplaSinParentesis)

#tupla[2] = 5

#Anidar, significa meter una lista dentro de otra lista
tuplaAnidada = 1, 2, ("a", "b", "c"), 3

#LISTAS
#Definicion: una lista es una coleccion de datos que si se pueden modificar
#Variante de arreglos

listaVirtudesCD = list ("Pundor")
#Mutacion de lista a tupla
listaLista = [1, 2, 3, 4, 5]

tuplaMutada = tuple(listaLista)


tuplaPromedios = (93, 97, 97, 76, 86, 80, 100)

for i in tuplaPromedios:
    if i > 90:
        print("Aceptado")
    else:
        print("Ponte a juntar latas de aluminio")
