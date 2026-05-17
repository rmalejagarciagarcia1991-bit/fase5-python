# Programa de inventario y reabastecimiento
# Fase 5 - Fundamentos de Programación

# Matriz con los datos del inventario
inventario = [
    [101, "Cuadernos", 5, 10],
    [102, "Lapices", 20, 15],
    [103, "Borradores", 3, 8],
    [104, "Reglas", 12, 12],
    [105, "Marcadores", 1, 6]
]

# Funcion para calcular la cantidad que se debe pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir

# Mostrar resultados
print("REPORTE DE INVENTARIO")
print("----------------------------")

# Recorrer la matriz
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    pedido = calcular_pedido(stock_actual, stock_minimo)

    print("Codigo del articulo:", codigo)
    print("Nombre del articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a pedir:", pedido)
    print("----------------------------")
    