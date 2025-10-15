from DiezMilNombres import nombresCompletos
from CienPeliculas import peliculasMasVistas

DiezMilNombres = nombresCompletos
CienPeliculas = peliculasMasVistas

# Instrucción 1: Agregar tu nombre completo al final del arreglo nombresCompletos

nombresCompletos.append("Kitzia Denisse Carretero Contreras")

# Usé .append() porque añade un solo elemento al final de la lista sin necesidad de crear una nueva.

#print({"nombresCompletos": nombresCompletos})

# Instrucción 2: Crear un nuevo arreglo llamado FrankesteinArray
FrankesteinArray = []

# Lo inicializo vacío para ir llenándolo después con los otros dos arreglos.

# Instrucción 3: Copiar los arreglos en nuevos
nc1 = nombresCompletos.copy()
pvm1 = peliculasMasVistas.copy()

# .copy() crea una copia superficial; así no modifico los originales cuando manipule las copias.

# Instrucción 4: Llenar FrankesteinArray con nc1 y pvm1
FrankesteinArray.extend(nc1) # Agrega todos los nombres
FrankesteinArray.extend(pvm1) # Agrega todas las películas

#print(f"Longitud después de la extensión: {len(FrankesteinArray)}")
#print(f"Primeros 3 elementos: {FrankesteinArray[:3]}")
#print(f"Últimos 3 elementos: {FrankesteinArray[-3:]}\n")

# .extend() es más rápido que hacer muchos .append() porque agrega todos los elementos de una vez.

# Instrucción 5: Insertar un string en múltiples posiciones específicas
texto = "P.Sherman,calle Wallaby,42,Sydney"
posiciones = [47862, 3207, 19880, 23845, 89659, 99515, 67427, 85030, 16232, 76148,
              91368, 48370, 92469, 25542, 25752, 44716, 65896, 45433, 9639, 23366,
              56630, 61188, 17988, 94996, 69153, 78184, 15322, 14179, 28304, 39938,
              17997, 79152, 46246, 14031, 20242, 44850, 14581, 23015, 45545, 42079,
              42670, 91044, 35203, 68530, 26615, 91330, 5273, 21817, 76052, 53913,
              43999, 29239, 67667, 61232, 88338, 95500, 1102, 56637, 36731, 4189,
              85711, 28507, 48210, 16889, 33442, 77577, 75372, 99706, 57401, 23393,
              61692, 63367, 27742, 63876, 54736, 86757, 70450, 16108, 61613, 66316,
              99743, 13753, 22505, 60737, 45529, 78338, 43624, 8162, 49336, 58490,
              70903, 82869, 23808, 69378, 98290, 95458, 1911, 60790, 52294, 57228,
              54746, 95707, 36615, 87976, 27486, 23600, 54518, 70533, 68351, 86674,
              74711, 53153, 63630, 29389, 28197]

inserciones_realizadas = 0

for pos in posiciones:
    if pos < len(FrankesteinArray):  # Verifica que la posición exista
        FrankesteinArray.insert(pos, texto)
        inserciones_realizadas += 1

#print(f"Se insertó el texto '{texto}' en {inserciones_realizadas} posiciones")
#print(f"Longitud del arreglo después de inserciones: {len(FrankesteinArray)}\n")

# .insert(pos, elem) coloca el elemento justo en el índice deseado; verifico que exista para evitar errores.


# Instrucción 6: Buscar elementos específicos en FrankesteinArray
elementos_buscar = ["Are you talking to me?", "Allene Tomasino Baily", "Cristal Capnerhurst Silverson", "Spider-Man: Lejos de casa"]

resultados = {}
for elem in elementos_buscar:
    if elem in FrankesteinArray:
        resultados[elem] = FrankesteinArray.index(elem) # Guarda la posición
    else:
        resultados[elem] = "No encontrado"

""" print("Posiciones de elementos buscados:")
for k, v in resultados.items():
    print(f"  {k}: {v}")
print() """

# Uso el operador ternario para ahorrar líneas: si está, guardo el índice; si no, el mensaje.

# Instrucción 7: Insertar texto en posiciones específicas
texto2 = "Mi estrategia en cambio es más profunda y más simple,mi estrategia es que un día cualquiera no sé cómo ni sé con qué pretexto por fin me necesites..."
posiciones2 = [500, 546, 634, 854, 897, 899, 934, 956, 976]

inserciones_realizadas2 = 0
for pos in posiciones2:
    if pos < len(FrankesteinArray):
        FrankesteinArray.insert(pos, texto2)
        inserciones_realizadas2 += 1

#print(f"Se insertó el segundo texto en {inserciones_realizadas2} posiciones")
#print(f"Longitud del arreglo después de estas inserciones: {len(FrankesteinArray)}\n")

# Mismo mecanismo que antes; reutilizo la lógica para no repetir código.

# Instrucción 7 (otra): Contar cuántos elementos se llaman "Eustaquio De Jesus Rodriguez"
conteo_eustaquio = nombresCompletos.count("Eustaquio De Jesus Rodriguez")

#print(f"Número de elementos llamados 'Eustaquio De Jesus Rodriguez': {conteo_eustaquio}\n")

# .count() devuelve un entero: cuántas veces existe el valor exacto en la lista.

# Instrucción 8: Invertir el arreglo CienPeliculas.peliculasMasVistas y extenderlo a FrankesteinArray
pvm1_reversed = pvm1[::-1]
#[::-1] es una técnica en Python llamada slicing que crea una copia de la lista pero en orden invertido. La vi por un short de tiktok y la quise usar.
longitud_antes = len(FrankesteinArray)
FrankesteinArray.extend(pvm1_reversed) # Agrega las películas al revés

""" print(f"Se agregaron {len(pvm1_reversed)} elementos")
print(f"Longitud antes: {longitud_antes}")
print(f"Longitud después: {len(FrankesteinArray)}")
print(f"Último elemento agregado: {FrankesteinArray[-1]}\n") """

# El slice [::-1] crea una nueva lista en orden inverso; después la extiendo como antes.

# Instrucción 9: Crear arreglo RostrosDeVos a partir de un string
texto_poema = ("Tengo una soledad tan concurrida Tan llena de nostalgias y de rostros de vos De adioses hace tiempo y besos bienvenidos De primeras de cambio y de último vagón Tengo una soledad tan concurrida Que puedo organizarla como una procesión Por colores,tamaños y promesas Por época,por tacto y por sabor Sin un temblor de más Me abrazo a tus ausencias Que asisten y me asisten Con mi rostro de vos Estoy lleno de sombras De noches y deseos De risas y de alguna maldición Mis huéspedes concurren Concurren como sueños Con sus rencores nuevos Su falta de candor Yo les pongo una escoba tras la puerta Porque quiero estar solo Con mi rostro de vos.Pero el rostro de vos Mira a otra parte Con sus ojos de amor que ya no aman Como viveres que buscan su hambre Miran y miran y apagan mi jornada Las paredes se van Queda la noche Las nostalgias se van No queda nada Ya mi rostro de vos Cierra los ojos Y es una soledad Tan desolada")
RostrosDeVos = texto_poema.split() # Separa el texto en palabras

""" print(f"Longitud de RostrosDeVos: {len(RostrosDeVos)}")
print(f"Primeras 5 palabras: {RostrosDeVos[:5]}\n") """

# .split() sin argumentos separa por espacios y deja cada palabra como un elemento.

# Instrucción 10: Invertir RostrosDeVos y extenderlo a FrankesteinArray
RostrosDeVos_reversed = RostrosDeVos[::-1]
longitud_antes2 = len(FrankesteinArray)
FrankesteinArray.extend(RostrosDeVos_reversed)

""" print(f"Primeras 3 palabras del poema original: {RostrosDeVos[:3]}")
print(f"Primeras 3 palabras del poema invertido: {RostrosDeVos_reversed[:3]}")
print(f"Últimas 3 palabras del poema original: {RostrosDeVos[-3:]}")
print(f"Últimas 3 palabras del poema invertido: {RostrosDeVos_reversed[-3:]}") """

# Mismo truco de slice para invertir; después lo uno al arreglo principal.

# Instrucción 11: Eliminar elementos específicos de FrankesteinArray
elementos_a_eliminar = [
    "rostro", "rostros", "soledad", "apagan", "Tengo", "Jose", "Cierra",
    "Ethelind Godfery Boick", "Petronille Alfonzo Kingh", "Meryl McCroary McCroary",
    "Deborah Beevers Burdytt", "Judi Bleythin Teligin", "Linnell Hillborne Demaid",
    "Annabella Dyneley Stallon", "Jo ann Geerdts Lauritsen", "Moe Shalliker Hannent",
    "Ree Renzullo"
]

longitud_antes3 = len(FrankesteinArray)
FrankesteinArray = [elem for elem in FrankesteinArray if elem not in elementos_a_eliminar]
elementos_eliminados = longitud_antes3 - len(FrankesteinArray)

""" print("Se eliminaron los elementos especificados")
print(f"Elementos eliminados: {elementos_eliminados}")
print(f"Longitud antes: {longitud_antes3}")
print(f"Longitud final: {len(FrankesteinArray)}")
print(f"Primeros 3 elementos actuales: {FrankesteinArray[:3]}")
print(f"Últimos 3 elementos actuales: {FrankesteinArray[-3:]}") """

# Lista de comprension para filtrar y crear una nueva lista sin los elementos no deseados.

# Mostrar longitud final del arreglo
#print(f"\nLongitud final del arreglo FrankesteinArray: {len(FrankesteinArray)}")
# Un simple len() para verificar cuántos elementos quedaron tras todas las operaciones.