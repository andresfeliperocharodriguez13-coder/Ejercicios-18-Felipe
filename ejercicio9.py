votos = {
    "Python": 0,
    "JavaScript": 0,
    "Java": 0,
    "C#": 0,
    "PHP": 0
}
num_personas = int(input("¿Cuántas personas van a votar? "))

for i in range(1, num_personas + 1):
    voto = input(f"Voto {i}: ")
    
   
    if voto in votos:
        votos[voto] += 1
    else:
        print("Opción no válida (voto perdido)")

print("\nResultados:")
for lenguaje, cantidad in votos.items():
    print(f"{lenguaje}: {cantidad} voto{'s' if cantidad != 1 else ''}")