def calcular_cantidad_a_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Calcula la cantidad exacta a solicitar para reabastecer un artículo.
    Si el stock actual es menor que el stock mínimo requerido, retorna
    (stock_minimo - stock_actual). En caso contrario, retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_reporte_reabastecimiento(inventario: list) -> None:
    """
    Recorre la matriz de inventario y muestra el nombre de cada artículo
    junto con la cantidad exacta a pedir.
    """
    print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    print("-" * 52)
    for item in inventario:
        # Formato esperado: [codigo, nombre, stock_actual, stock_minimo]
        _codigo = item[0]
        nombre = item[1]
        stock_actual = item[2]
        stock_minimo = item[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"Artículo: {nombre} | Cantidad a solicitar: {cantidad_pedir}")
    print("-" * 52)


def main() -> None:
    # Matriz con al menos 5 artículos: [Código, Nombre, Stock actual, Stock mínimo]
    matriz_inventario = [
        ["ART-001", "Cable UTP Cat6", 12, 20],
        ["ART-002", "Switch 24 Puertos", 5, 5],
        ["ART-003", "Conector RJ45 (Bolsa x100)", 3, 10],
        ["ART-004", "Patch Cord 2m", 25, 15],
        ["ART-005", "Canaleta Ranurada", 0, 8],
        ["ART-006", "Bridas / Amarras Plásticas", 18, 18],
    ]

    generar_reporte_reabastecimiento(matriz_inventario)


if __name__ == "__main__":
    main()