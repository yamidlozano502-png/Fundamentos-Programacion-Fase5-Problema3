# ============================================================
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 3
# Autor: Yamid Lozano Castrillón
# ============================================================

# Matriz de artículos:
# [Código, Nombre, Stock actual, Stock mínimo requerido]
articulos = [
    [101, "Mouse", 8, 10],
    [102, "Teclado", 15, 10],
    [103, "Monitor", 3, 5],
    [104, "Impresora", 2, 4],
    [105, "Memoria USB", 20, 15]
]


# ------------------------------------------------------------
# Función para calcular la cantidad que debe pedirse
# ------------------------------------------------------------
def calcular_pedido(stock_actual, stock_minimo):
    """
    Calcula la cantidad exacta que debe solicitarse.

    Si el stock actual es menor que el mínimo requerido,
    retorna la diferencia. En caso contrario, retorna cero.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual

    return 0


# ------------------------------------------------------------
# Programa principal
# ------------------------------------------------------------
print("=" * 55)
print("LISTA DE PEDIDOS PARA REABASTECIMIENTO")
print("=" * 55)

for articulo in articulos:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print(f"Código: {codigo}")
    print(f"Artículo: {nombre}")
    print(f"Stock actual: {stock_actual}")
    print(f"Stock mínimo: {stock_minimo}")
    print(f"Cantidad a pedir: {cantidad}")
    print("-" * 55)