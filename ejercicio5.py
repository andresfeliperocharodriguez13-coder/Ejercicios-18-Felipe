
frase = input("Ingresa una frase: ")
palabras = frase.split()

contador_palabras = {}

for palabra in palabras:
 
    palabra = palabra.lower() 
    
    if palabra in contador_palabras:
        contador_palabras[palabra] += 1  # Si ya existe, aumentar contador
    else:
        contador_palabras[palabra] = 1   # Si no existe, agregarla con valor 1

print(contador_palabras)