biblioteca = {
    "Cien años de soledad": {
        "autor": "Gabriel García Márquez",
        "anio": 1967,
        "disponible": True
    },
    "El principito": {
        "autor": "Antoine de Saint-Exupéry",
        "anio": 1943,
        "disponible": True
    }
}

while True:
    print("\n--- SISTEMA DE BIBLIOTECA ---")
    print("1. Mostrar todos los libros")
    print("2. Buscar un libro")
    print("3. Prestar un libro")
    print("4. Devolver un libro")
    print("5. Agregar un nuevo libro")
    print("6. Salir")
    
    opcion = input("Selecciona una opción: ")
    
    if opcion == "1":
        print("\n--- CATÁLOGO DE LIBROS ---")
        for libro, info in biblioteca.items():
            estado = "Disponible" if info["disponible"] else "Prestado"
            print(f"Libro: {libro} | Autor: {info['autor']} | Año: {info['anio']} | Estado: {estado}")
            
    elif opcion == "2":
        libro_buscar = input("Ingresa el título del libro a buscar: ")
        if libro_buscar in biblioteca:
            info = biblioteca[libro_buscar]
            estado = "Disponible" if info["disponible"] else "Prestado"
            print(f"\nLibro encontrado:\nAutor: {info['autor']}\nAño: {info['anio']}\nEstado: {estado}")
        else:
            print("El libro no se encuentra en el registro.")
            
    elif opcion == "3":
        libro_prestar = input("Ingresa el título del libro a prestar: ")
        if libro_prestar in biblioteca:
            if biblioteca[libro_prestar]["disponible"]:
                biblioteca[libro_prestar]["disponible"] = False
                print(f"¡Éxito! El libro '{libro_prestar}' ha sido prestado.")
            else:
                print("Lo sentimos, este libro ya fue prestado.")
        else:
            print("Error: El libro no existe en la biblioteca.")
            
    elif opcion == "4":
        libro_devolver = input("Ingresa el título del libro a devolver: ")
        if libro_devolver in biblioteca:
            if not biblioteca[libro_devolver]["disponible"]:
                biblioteca[libro_devolver]["disponible"] = True
                print(f"¡Éxito! El libro '{libro_devolver}' ha sido devuelto y está disponible.")
            else:
                print("Este libro ya se encuentra marcado como disponible.")
        else:
            print("Error: El libro no pertenece a esta biblioteca.")
            
    elif opcion == "5":
        titulo = input("Título del nuevo libro: ")
        autor = input("Autor: ")
        anio = int(input("Año de publicación: "))
        
        biblioteca[titulo] = {
            "autor": autor,
            "anio": anio,
            "disponible": True
        }
        print(f"Libro '{titulo}' agregado al catálogo de manera exitosa.")
        
    elif opcion == "6":
        print("Cerrando el sistema de biblioteca. ¡Buen día!")
        break
    else:
        print("Opción inválida. Intenta nuevamente.")