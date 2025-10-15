# Ejemplo de if-else utilizando tipos de Pokémon

# Comando INPUT
tipo_pokemon = input("Ingresa el tipo de Pokémon (agua, fuego, planta): ").lower()
print("Seleccionaste el pokemon", tipo_pokemon)

#EParte logica
if tipo_pokemon == "agua":
    print("Tu Pokemon es tipo agua, ejemplo: Squirtle")
elif tipo_pokemon == "fuego":
    print("Tu Pokemon es tipo fuego, ejemplo: Charmander")
elif tipo_pokemon == "planta":
    print("Tu Pokemon es tipo planta, ejemplo: Bulbasaur")
else:
    print("Pokemon no valido, especie extinta por tu culpa...")