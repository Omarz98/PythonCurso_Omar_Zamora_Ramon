
# Funcion para calcular el importe del IVA
def calcular_iva(precio: float, iva: float) -> float:
    return precio * iva


# Funcion para calcular el precio final
def calcular_precio_final(precio: float, iva: float) -> float:
    monto_iva = calcular_iva(precio, iva)
    return precio + monto_iva


# Funcion para mostrar la informacion del producto
def mostrar_producto(nombre: str, precio: float, iva: float) -> None:
    monto_iva = calcular_iva(precio, iva)
    precio_final = calcular_precio_final(precio, iva)

    print("===== DETALLE DEL PRODUCTO =====")
    print(f"Producto: {nombre}")
    print(f"Precio base: ${precio:.2f}")
    print(f"Porcentaje IVA: {iva * 100:.0f}%")
    print(f"Importe IVA: ${monto_iva:.2f}")
    print(f"Precio final: ${precio_final:.2f}")


# Funcion principal
def main() -> None:
    nombre: str = "Aceite para motor"
    precio: float = 150.00
    iva: float = 0.16

    mostrar_producto(nombre, precio, iva)


# Punto de entrada del programa
if __name__ == "__main__":
    main()
