# Nombre del estudiante: Federico Sanin Almeyda
# Grupo: 2204
# Programa: Ingeniería de Sistemas
#
# Problema 3 - Banco de problemas Fase 5:
# revisar el inventario y calcular cuántas unidades
# se deben pedir de cada artículo.


# Función que calcula la cantidad a pedir de un artículo
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


# Matriz del inventario, cada fila es un artículo:
# [código, nombre, stock actual, stock mínimo]
inventario = [
    ["A01", "Cuaderno", 12, 20],
    ["A02", "Lapicero", 50, 30],
    ["A03", "Borrador", 5, 15],
    ["A04", "Regla", 10, 10],
    ["A05", "Carpeta", 0, 25]
]

# Recorrer la matriz y mostrar cuánto se debe pedir de cada artículo
print("----- ARTÍCULOS Y CANTIDAD A PEDIR -----")
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    cantidad = calcular_pedido(stock_actual, stock_minimo)
    print(f"{nombre}: pedir {cantidad} unidades")
