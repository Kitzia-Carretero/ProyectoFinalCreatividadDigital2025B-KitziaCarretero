#Generar una funcion que separe del archivo ciennombresmexicanos.py
#los nombres y los apellidos en dos listas diferentes
#Asi mismo, crear una que separe los apellidos paternos y maternos en dos listas diferentes

from cientoyseisnombresmexicanos import nombresCompletos

def separar_nombres_apellidos(nombres_completos):
    nombres = []
    apellidos_paternos = []
    apellidos_maternos = []
    
    for nombre_completo in nombres_completos:
        partes = nombre_completo.split()
        if len(partes) >= 3:
            nombres.append(" ".join(partes[:-2]))
            apellidos_paternos.append(partes[-2])
            apellidos_maternos.append(partes[-1])
        elif len(partes) == 2:
            nombres.append(partes[0])
            apellidos_paternos.append(partes[1])
            apellidos_maternos.append("")
        else:
            nombres.append(partes[0])
            apellidos_paternos.append("")
            apellidos_maternos.append("")
    
    return nombres, apellidos_paternos, apellidos_maternos

nombres, apellidos_paternos, apellidos_maternos = separar_nombres_apellidos(nombresCompletos)
print("Nombres:\n", "\n".join(nombres))
print("\nApellidos Paternos:\n", "\n".join(apellidos_paternos))
print("\nApellidos Maternos:\n", "\n".join(apellidos_maternos))