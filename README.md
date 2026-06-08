# Sistema de Control de Stock y Alertas para Retail

Proyecto desarrollado en Python para analizar inventarios y generar alertas automáticas sobre productos con bajo stock o sin rotación.  
Este proyecto está inspirado en mi experiencia real en Farmacity, donde trabajé con control de stock, reposición y organización operativa.

---

## Funcionalidades

- Detecta productos con stock crítico  
- Identifica artículos sin rotación  
- Genera un reporte automático en TXT  
- Procesa inventarios desde archivos CSV  
- Ideal para tiendas físicas, farmacias y e‑commerce  

---

## Archivos incluidos

- `control_stock.py` → Script principal  
- `stock.csv` → Inventario de ejemplo  
- `reporte_stock.txt` → Archivo generado automáticamente  

---

## Cómo usarlo

1. Colocar un archivo `stock.csv` con las columnas:
   - `producto`
   - `stock`
   - `ventas`

2. Ejecutar:
   python control_stock.py

3. Se generará automáticamente:
  - reporte_stock.txt


## Ejemplo de salida

=== ALERTAS DE STOCK ===

Productos con stock bajo:
- Ibuprofeno 400mg | Stock: 5
- Alcohol en gel 250ml | Stock: 8
- Protector Solar FPS50 | Stock: 3
- Jarabe para la tos | Stock: 2

Productos sin rotación:
- Shampoo Anticaspa | Ventas: 0
- Jarabe para la tos | Ventas: 0


## Tecnologías utilizadas
- Python 3
- Pandas
- CSV

## Autor
Aixo Ochoa  
Estudiante de Medicina (UBA) & Análisis de Datos | Talento Tech  
[github.com/aixochoa](https://github.com/aixochoa)

