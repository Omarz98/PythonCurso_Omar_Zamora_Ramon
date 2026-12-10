
# Crear una lista de productos
productos = [
    {
        "nombre": "Aceite para motor",
        "precio": 150,
        "disponible": True
    },
    {
        "nombre": "Bujia",
        "precio": 80,
        "disponible": False
    },
    {
        "nombre": "Filtro de aire",
        "precio": 120,
        "disponible": True
    }
]

# Imprimir únicamente los productos disponibles
print("Productos disponibles:")

for producto in productos:
    if producto["disponible"]:
        print(f'{producto["nombre"]} - ${producto["precio"]}')

# Calcular el costo de dos unidades del primer producto
cantidad = 2
primer_producto = productos[0]
costo_total = primer_producto["precio"] * cantidad

print("\nCosto de dos unidades:")
print(f'Producto: {primer_producto["nombre"]}')
print(f'Cantidad: {cantidad}')
print(f'Total: ${costo_total}')
