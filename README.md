# andron-tech-pyme-inventario
Automatización de control de inventario y alertas de stock bajo para pymes, desarrollada con Google Apps Script y Python. | Solución demo de Andron Tech.
# Control de Inventario y Alertas de Stock — Andron Tech

Solución ligera y de **costo cero** para ayudar a pymes y comercios locales en Costa Rica a controlar su inventario y recibir alertas automáticas antes de quedarse sin stock.

Desarrollada como demostración técnica por **Andron Tech** (Cartago, Costa Rica).

## ¿Qué problema resuelve?
Muchos negocios pequeños llevan su inventario en cuadernos o en hojas de cálculo desordenadas, lo que provoca pérdidas de ventas por falta de mercadería o tiempo perdido revisando producto por producto.

Esta herramienta automatiza ese proceso usando herramientas accesibles que el comercio ya conoce (**Google Sheets** o archivos **CSV/Excel**).

## Características
- **Google Apps Script (`apps-script/`):** Revisa el inventario directamente en Google Sheets, marca visualmente los productos con stock bajo y envía un correo automático con el resumen de lo que se debe reabastecer.
- **Script en Python (`python-demo/`):** Lee un archivo CSV de inventario, calcula el valor total en colones (₡) y genera un reporte en texto listo para revisión.

## Estructura del proyecto
```text
andron-tech-pyme-inventario/
├── README.md
├── apps-script/
│   └── Code.gs              # Código para pegar en Google Sheets > Extensiones > Apps Script
├── python-demo/
│   ├── inventario.py        # Analizador local en Python
│   └── productos_ejemplo.csv
└── docs/
    └── guia-cliente.md      # Guía rápida de uso para el dueño del negocio
