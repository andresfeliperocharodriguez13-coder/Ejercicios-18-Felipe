temperaturas = {
    "Cúcuta": [32, 35, 34, 36, 33],
    "Bogotá": [14, 15, 13, 16, 14],
    "Medellín": [24, 25, 26, 23, 24]
}

promedios = {}


for ciudad, lista_temps in temperaturas.items():
    promedio_ciudad = sum(lista_temps) / len(lista_temps)
    promedios[ciudad] = promedio_ciudad
    print(f"{ciudad} tiene promedio de temperatura: {promedio_ciudad:.1f}")


ciudad_mas_caliente = ""
ciudad_mas_fria = ""
max_promedio = -999.0
min_promedio = 999.0


for ciudad, prom in promedios.items():
    if prom > max_promedio:
        max_promedio = prom
        ciudad_mas_caliente = ciudad
        
    if prom < min_promedio:
        min_promedio = prom
        ciudad_mas_fria = ciudad

print(f"\nCiudad más caliente: {ciudad_mas_caliente}")
print(f"Ciudad más fría: {ciudad_mas_fria}")