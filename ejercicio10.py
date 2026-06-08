productos = {
    "camisa": 45000,
    "pantalon": 80000,
    "zapatos": 120000,
    "gorra": 25000
}

total_final = 0
carrito = []

print("--- Productos Disponibles ---")
for prod, prec in productos.items():
    print(f"- {prod}: ${prec}")
print("-" * 30)

while True:
    prod_comprar = input("\nIngresa el nombre del producto que deseas comprar: ").lower()
    
    if prod_comprar in productos:
        cantidad = int(input(f"¿Cuántas unidades de '{prod_comprar}' deseas?: "))
        
       
        subtotal = productos[prod_comprar] * cantidad
        total_final += subtotal 
        
       
        carrito.append({"producto": prod_comprar, "cantidad": cantidad, "subtotal": subtotal})
        
        print(f"Subtotal: {subtotal}")
    else:
        print("El producto ingresado no existe.")
        
    
    continuar = input("¿Deseas seguir comprando? (si/no): ").lower()
    if continuar != "si":
        break


print("\n--- RESUMEN DE COMPRA ---")
for item in carrito:
    print(f"Producto: {item['producto']}")
    print(f"Cantidad: {item['cantidad']}")
    print(f"Subtotal: {item['subtotal']}\n")

print(f"Total a pagar: {total_final}")