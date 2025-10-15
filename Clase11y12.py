#La clase 11 no vino el maestro.

#Esta es la  clase 12 y unidad 2

#Las estructuras de datos primitivas son los bloques de construcción fundamentales en la programación. 
#Representan los tipos de datos más simples y no descomponibles que un lenguaje de programación 
#puede manejar. Estas estructuras son esenciales para la manipulación de datos y son directamente 
#soportadas por el hardware, ocupando una cantidad fija de memoria. 

#Estructura de memoria dinamica
#que contiene un conjunto de
#elementos

#Ejemplos:

#Las estructuras de datos compuestas son aquellas que permiten agrupar diferentes tipos de datos
#en una sola entidad. A diferencia de las estructuras de datos simples, 
#que contienen un solo tipo de dato (como enteros o caracteres), 
#las compuestas pueden incluir múltiples tipos, lo que las hace más versátiles y 
#adecuadas para manejar información compleja.

#Ejemplos:
#Arreglos (Arrays): 
#
#
#
#

#Estructiras compuestas  arreglos
#arregloenteros = [1, 2, 3, 4, 5]
#arreglosTextos = ["Hola", "Mundo", "Python", "Laura"]
#arregloFlotantes = [1.5, 2.5, 3.5, 4.5]
#arregloBoeanos = [True, False, True, False]

Jericallos = ["Tabata", "Dante", "Jorge", "Kitzia", "Leonardo", "Jillean", "Elena", "Ruben", "Atziri", "Marco", "Alex"]

TortaAhogados = ["Perla", "Martha", "Tabata", "Ariel", "Miguel", "Jennifer"]

#print(Jericallos, "\n")

#Metodo append
""" print(TortaAhogados, "\n")
TortaAhogados.append("Diego")
print(TortaAhogados) """

#Metodo clear()
""" print(Jericallos, "\n")
Jericallos.clear()
print(Jericallos, "\n") """

#Metodo copy()
#CarneEnSuJugo = Jericallos.copy()

#Metodo count()
""" Jericallos.extend(TortaAhogados)
print(Jericallos, "\n")
print(Jericallos.count("Tabata")) """

#Metodo extend()
""" print("Antes de la unificacion: ", Jericallos)
Jericallos.extend(TortaAhogados)
print("Despues de la unificacion: ", Jericallos) """

#Aqui si afecta el orden

""" print("Antes de la unificacion: ", Jericallos)
TortaAhogados.extend(Jericallos)
print("Despues de la unificacion: ", Jericallos) """

#Metodo index()
Tapatios = Jericallos + TortaAhogados
""" print(Tapatios)
print(Tapatios.index("Jennifer")) """
#Solo te indica el primer elemento que encuentra y se solicita

#Metodo insert()
""" print(Tapatios, "\n")
Tapatios.insert(7, "Paola")
print(Tapatios) """

#Metodo pop()

""" print(Tapatios, "\n")
Tapatios.insert(12, "ProfeNava")
print(Tapatios, "\n")

Tapatios.pop(3)
Tapatios.pop(8)
print("Tapatios removidos:" ,Tapatios) """

#Metodo remove()
""" print(Tapatios, "\n")
Tapatios.remove("Miguel")
print(Tapatios, "\n") """

#Metodo reverse()
""" Tapatios.reverse()
print(Tapatios, "\n") """

#Metodo sort()

#BONUS
LoremIpsum = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Cras pharetra augue dolor, et feugiat dolor fermentum fringilla. Sed ex magna, finibus non lorem at, congue efficitur risus. Pellentesque aliquet orci eu nisl porta consectetur sit amet at ligula. Pellentesque ex dui, blandit at eros ut, tempus malesuada mauris. Lorem ipsum."
#Metodo split()
#Permite convertir o fraccionarun string en un arreglo

ArrayLIFromString = LoremIpsum.split()

print(ArrayLIFromString)

#Metodo join()
#El inverso del metodo spliy()
StringLIFromArray = "+¿-_¡".join(ArrayLIFromString)
print(StringLIFromArray)

StringFromArray = StringLIFromArray.split(".")
print(StringFromArray)