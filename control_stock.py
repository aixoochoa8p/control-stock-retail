import csv

STOCK_MINIMO = 10

def cargar_stock(archivo):
    productos = []
    with open(archivo, "r", encoding="utf-8") as f:
        lector = csv.DictReader(f)
        for fila in lector:
            fila["stock"] = int(fila["stock"])
            fila["ventas"] = int(fila["ventas"])
            productos.append(fila)
    return productos

def detectar_stock_bajo(productos):
    return [p for p in productos if p["stock"] < STOCK_MINIMO]

def detectar_sin_rotacion(productos):
    return [p for p in productos if p["ventas"] == 0]

def generar_reporte(stock_bajo, sin_rotacion):
    with open("reporte_stock.txt", "w", encoding="utf-8") as f:
        f.write("=== ALERTAS DE STOCK ===\n\n")

        f.write("Productos con stock bajo:\n")
        for p in stock_bajo:
            f.write(f"- {p['producto']} | Stock: {p['stock']}\n")

        f.write("\nProductos sin rotación:\n")
        for p in sin_rotacion:
            f.write(f"- {p['producto']} | Ventas: {p['ventas']}\n")

    print("Reporte generado: reporte_stock.txt")

def main():
    productos = cargar_stock("stock.csv")
    stock_bajo = detectar_stock_bajo(productos)
    sin_rotacion = detectar_sin_rotacion(productos)
    generar_reporte(stock_bajo, sin_rotacion)

if __name__ == "__main__":
    main()
