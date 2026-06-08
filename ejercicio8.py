personajes = {
    "Guerrero": {
        "vida": 100,
        "estamina": 80,
        "nivel": 1,
        "armas": ["espada", "escudo"]
    },
    "Arquera": {
        "vida": 80,
        "estamina": 100,
        "nivel": 1,
        "armas": ["arco", "dagas"]
    }
}

print("--- Personajes Disponibles ---")
for p in personajes.keys():
    print(f"- {p}")


seleccion = input("\nSelecciona un personaje para actualizar: ")


if seleccion in personajes:
    print(f"\nPersonaje seleccionado: {seleccion}")
    
    # 3. Agregarle una nueva arma usando .append()
    nueva_arma = input("Ingresa la nueva arma para agregarle: ")
    personajes[seleccion]["armas"].append(nueva_arma)
    
    personajes[seleccion]["nivel"] += 1    

    personajes[seleccion]["vida"] += 20
    
    # 6. Mostrar la información actualizada
    print("\n--- INFORMACIÓN ACTUALIZADA ---")
    print(f"Nueva arma agregada: {nueva_arma}")
    print(f"Nivel actual: {personajes[seleccion]['nivel']}")
    print(f"Vida actual: {personajes[seleccion]['vida']}")
    print(f"Armas: {personajes[seleccion]['armas']}")
else:
    print("El personaje seleccionado no existe.")