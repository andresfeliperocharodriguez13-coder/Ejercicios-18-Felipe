
inventario = {
    "arroz": {
        "precio": 3500,
        "cantidad": 20
    },
    "panela": {
        "precio": 5000,
        "cantidad": 15
    },
    "aceite": {
        "precio": 12000,
        "cantidad": 8
    }
}

valor_total_inventario = 0

for producto, info in inventario.items():
    print(f"Producto: {producto}")
    print(f"Precio: {info['precio']}")
    print(f"Cantidad: {info['cantidad']}\n")
    
  
    valor_total_inventario += info['precio'] * info['cantidad']

print(f"Valor total del inventario: {valor_total_inventario}")
print("-" * 30)

busqueda = input("Ingresa el nombre del producto a consultar: ").lower()


if busqueda in inventario:
    print(f"\n¡Producto encontrado!")
    print(f"Precio: {inventario[busqueda]['precio']}")
    print(f"Cantidad disponible: {inventario[busqueda]['cantidad']}")
else:
    print("\nError: El producto no existe en el inventario.")