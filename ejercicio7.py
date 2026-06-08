agenda = {
    "Carlos": {
        "telefono": "3001234567",
        "correo": "carlos@email.com"
    },
    "Laura": {
        "telefono": "3019876543",
        "correo": "laura@email.com"
    }
}

while True:
    print("\n--- MENÚ AGENDA DE CONTACTOS ---")
    print("1. Agregar contacto")
    print("2. Buscar contacto")
    print("3. Actualizar teléfono")
    print("4. Eliminar contacto")
    print("5. Mostrar contactos")
    print("6. Salir")
    
    opcion = input("Selecciona una opción (1-6): ")
    
    if opcion == "1":
        nombre = input("Nombre del nuevo contacto: ")
        telefono = input("Teléfono: ")
        correo = input("Correo: ")
        agenda[nombre] = {"telefono": telefono, "correo": correo}
        print(f"Contacto de {nombre} agregado con éxito.")
        
    elif opcion == "2":
        nombre = input("Nombre del contacto a buscar: ")
        if nombre in agenda:
            print(f"\nInformación de {nombre}:")
            print(f"Teléfono: {agenda[nombre]['telefono']}")
            print(f"Correo: {agenda[nombre]['correo']}")
        else:
            print("El contacto no existe.")
            
    elif opcion == "3":
        nombre = input("Nombre del contacto a actualizar: ")
        if nombre in agenda:
            nuevo_tel = input("Ingresa el nuevo teléfono: ")
            agenda[nombre]["telefono"] = nuevo_tel
            print(f"Teléfono de {nombre} actualizado.")
        else:
            print("Error: El contacto no existe.")
            
    elif opcion == "4":
        nombre = input("Nombre del contacto a eliminar: ")
        if nombre in agenda:
          
            agenda.pop(nombre)
            print(f"Contacto de {nombre} eliminado correctamente.")
        else:
            print("Error: El contacto no existe.")
            
    elif opcion == "5":
        if not agenda:
            print("La agenda está vacía.")
        else:
            print("\n--- LISTA DE CONTACTOS ---")
            for nombre, datos in agenda.items():
                print(f"Nombre: {nombre} | Teléfono: {datos['telefono']} | Correo: {datos['correo']}")
                
    elif opcion == "6":
        print("Saliendo de la agenda. ¡Hasta luego!")
        break
    else:
        print("Opción no válida. Intenta de nuevo.")