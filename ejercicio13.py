# Base de datos inicial de estudiantes
estudiantes_db = {
    "1001": {
        "nombre": "Ana Martínez",
        "edad": 17,
        "materias": {
            "Python": 4.5,
            "Bases de Datos": 4.0,
            "HTML": 5.0
        }
    },
    "1002": {
        "nombre": "Luis Pérez",
        "edad": 18,
        "materias": {
            "Python": 3.2,
            "Bases de Datos": 2.8,
            "HTML": 4.1
        }
    }
}

def registrar_estudiante(estudiantes):
    codigo = input("Ingresa el código único del estudiante: ")
    if codigo in estudiantes:
        print("Error: Ya existe un estudiante registrado con ese código.")
        return
    
    nombre = input("Nombre completo: ")
    edad = int(input("Edad: "))
    
    # Crear la estructura base sin materias registradas inicialmente
    estudiantes[codigo] = {
        "nombre": nombre,
        "edad": edad,
        "materias": {}
    }
    print(f"Estudiante '{nombre}' registrado correctamente.")

def buscar_estudiante(estudiantes):
    codigo = input("Ingresa el código del estudiante a buscar: ")
    if codigo in estudiantes:
        est = estudiantes[codigo]
        print(f"\nCódigo: {codigo}")
        print(f"Nombre: {est['nombre']}")
        print(f"Edad: {est['edad']}\n")
        
        print("Materias:")
        if not est['materias']:
            print("  Sin materias registradas.")
        else:
            for materia, nota in est['materias'].items():
                print(f"  {materia}: {nota}")
        
        promedio = calcular_promedio(est)
        print(f"\nPromedio: {promedio:.1f}")
        estado = "Aprobado" if promedio >= 3.0 else "Reprobado"
        print(f"Estado: {estado}")
    else:
        print("Error: El estudiante solicitado no existe.")

def agregar_materia(estudiantes):
    codigo = input("Ingresa el código del estudiante: ")
    if codigo in estudiantes:
        materia = input("Nombre de la nueva materia: ")
        if materia in estudiantes[codigo]["materias"]:
            print("La materia ya está registrada. Usa la opción de modificar nota.")
            return
        
        nota = float(input(f"Ingresa la nota inicial para {materia}: "))
        estudiantes[codigo]["materias"][materia] = nota
        print(f"Materia '{materia}' agregada con éxito al estudiante.")
    else:
        print("Error: El estudiante no existe.")

def modificar_nota(estudiantes):
    codigo = input("Ingresa el código del estudiante: ")
    if codigo in estudiantes:
        materia = input("Nombre de la materia a modificar: ")
        if materia in estudiantes[codigo]["materias"]:
            nueva_nota = float(input(f"Ingresa la nueva nota para {materia}: "))
            estudiantes[codigo]["materias"][materia] = nueva_nota
            print("Nota modificada con éxito.")
        else:
            print("Error: El estudiante no tiene inscrita esa materia.")
    else:
        print("Error: El estudiante no existe.")

def calcular_promedio(estudiante):
    materias = estudiante["materias"]
    if not materias:
        return 0.0
    return sum(materias.values()) / len(materias)

def mostrar_estudiantes(estudiantes):
    if not estudiantes:
        print("No hay estudiantes en el sistema.")
        return
    
    print("\n========= LISTA GENERAL DE ESTUDIANTES =========")
    for codigo, est in estudiantes.items():
        prom = calcular_promedio(est)
        estado = "Aprobado" if prom >= 3.0 else "Reprobado"
        print(f"Cod: {codigo} | Nombre: {est['nombre']} | Promedio: {prom:.1f} | Estado: {estado}")

def eliminar_estudiante(estudiantes):
    codigo = input("Ingresa el código del estudiante a eliminar: ")
    if codigo in estudiantes:
        eliminado = estudiantes.pop(codigo)
        print(f"Estudiante '{eliminado['nombre']}' fue removido de la institución.")
    else:
        print("Error: Estudiante no encontrado.")

while True:
    print("\n--- SISTEMA DE GESTIÓN ACADÉMICA ---")
    print("1. Registrar estudiante")
    print("2. Buscar estudiante por código")
    print("3. Agregar materia a un estudiante")
    print("4. Modificar nota de una materia")
    print("5. Mostrar todos los estudiantes")
    print("6. Eliminar estudiante")
    print("7. Salir")
    
    opcion = input("Selecciona una opción (1-7): ")
    
    if opcion == "1":
        registrar_estudiante(estudiantes_db)
    elif opcion == "2":
        buscar_estudiante(estudiantes_db)
    elif opcion == "3":
        agregar_materia(estudiantes_db)
    elif opcion == "4":
        modificar_nota(estudiantes_db)
    elif opcion == "5":
        mostrar_estudiantes(estudiantes_db)
    elif opcion == "6":
        eliminar_estudiante(estudiantes_db)
    elif opcion == "7":
        print("Finalizando el sistema académico. ¡Buen día!")
        break
    else:
        print("Opción incorrecta. Digita un número del 1 al 7.")