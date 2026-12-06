# ==============================================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA (UNAD)
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA - Problema 3 (Control de Inventario)
# ==============================================================================

# 1. REQUISITO: Matriz con al menos 5 artículos
# Formato de cada fila: [Código, Nombre del artículo, Stock actual, Stock mínimo requerido]
inventario = [
    ["ART-001", "Teclado Mecánico RGB", 5, 15],
    ["ART-002", "Mouse Inalámbrico", 20, 10],
    ["ART-003", "Monitor 24 Pulgadas", 8, 8],
    ["ART-004", "Cable HDMI 2m", 3, 25],
    ["ART-005", "Memoria USB 64GB", 12, 20],
    ["ART-006", "Audífonos Diadema", 14, 12]
]


# 2. REQUISITO: Módulo (Función) que determina la cantidad exacta a pedir
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Calcula la cantidad exacta a solicitar según la lógica de negocio:
    - Si stock_actual es menor que stock_minimo: stock_minimo - stock_actual
    - Si stock_actual es mayor o igual a stock_minimo: 0
    """
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


# 3. REQUISITO: Salida - Mostrar lista con el nombre y la cantidad exacta a solicitar
def generar_reporte_reabastecimiento(matriz_inventario):
    print("==========================================================")
    print("          REPORTE DE REABASTECIMIENTO DE INVENTARIO       ")
    print("==========================================================")

    # Recorremos cada fila (artículo) de la matriz
    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        # Llamamos al módulo para calcular el pedido exacto
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        # Mostramos el resultado requerido
        print(f"Artículo: {nombre} | Cantidad a solicitar: {cantidad_pedir} unidades")

    print("==========================================================")


# Ejecución principal del programa
if __name__ == "__main__":
    generar_reporte_reabastecimiento(inventario)
