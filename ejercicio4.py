
notas = {
    "Ana": 4.5,
    "Luis": 3.8,
    "Carlos": 2.9,
    "María": 5.0
}
suma_notas = 0

aprobados = []
reprobados = []

for estudiante, nota in notas.items():
    print(f"{estudiante} tiene nota {nota}")
    suma_notas += nota  # Acumular nota
    
    if nota >= 3.0:
        aprobados.append(estudiante)
    else:
        reprobados.append(estudiante)

promedio = suma_notas / len(notas)
print(f"\nPromedio general: {promedio:.2f}")

print("\nAprobados:")
for estudiante in aprobados:
    print(estudiante)

print("\nReprobados:")
for estudiante in reprobados:
    print(estudiante)