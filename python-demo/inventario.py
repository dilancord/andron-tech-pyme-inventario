import csv
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent
ARCHIVO_INVENTARIO = BASE_DIR / "productos_ejemplo.csv"
ARCHIVO_REPORTE = BASE_DIR / f"reporte_stock_{datetime.now().strftime('%Y-%m-%d')}.txt"


def analizar_inventario(ruta_csv: Path):
    bajos_de_stock = []
    valor_total = 0.0

    with open(ruta_csv, mode="r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            nombre = fila["producto"]
            cantidad = int(fila["cantidad"])
            stock_minimo = int(fila["stock_minimo"])
            precio = float(fila["precio_colones"])

            valor_total += cantidad * precio

            if cantidad <= stock_minimo:
                bajos_de_stock.append(
                    f"- {nombre}: quedan {cantidad} (mínimo: {stock_minimo})"
                )

    return bajos_de_stock, valor_total


def generar_reporte(bajos, valor_total):
    lineas = [
        "=== REPORTE AUTOMÁTICO DE INVENTARIO - ANDRON TECH ===",
        f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M')}",
        f"Valor total en inventario: ₡{valor_total:,.0f}",
        "",
    ]

    if bajos:
        lineas.append(f"ALERTA ({len(bajos)} productos por agotarse):")
        lineas.extend(bajos)
    else:
        lineas.append("Todo el inventario está en niveles normales.")

    contenido = "\n".join(lineas)

    with open(ARCHIVO_REPORTE, mode="w", encoding="utf-8") as salida:
        salida.write(contenido)

    print(contenido)
    print(f"\nReporte guardado en: {ARCHIVO_REPORTE.name}")


if __name__ == "__main__":
    bajos, total = analizar_inventario(ARCHIVO_INVENTARIO)
    generar_reporte(bajos, total)
