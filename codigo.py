inventario = [
    ["A001", "Teclado", 10, 20],
    ["A002", "Mouse", 25, 15],
    ["A003", "Monitor", 5, 12],
    ["A004", "Disco SSD", 18, 18],
    ["A005", "Memoria RAM", 7, 10]
]


# Función para calcular la cantidad a solicitar
def calcular_pedido(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta de unidades
    que deben solicitarse para un artículo.
    """

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Encabezado del reporte
print("=" * 60)
print("REPORTE DE REABASTECIMIENTO DE INVENTARIO")
print("=" * 60)

# Recorrido de la matriz
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(
        stock_actual,
        stock_minimo
    )

    print(f"Código: {codigo}")
    print(f"Artículo: {nombre}")
    print(f"Stock actual: {stock_actual}")
    print(f"Stock mínimo: {stock_minimo}")
    print(f"Cantidad a solicitar: {cantidad_pedir}")
    print("-" * 60)

print("Fin del reporte.")