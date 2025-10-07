# Importamos el modulo reduce
from functools import reduce

# Datos de entrada
productos = ["Mouse", "Laptop", "Tablet", "Monitor", "Audífonos", "Impresora"]
precios   = [300, 25000, 12000, 18000, 950, 22000]
stock     = [15, 8, 12, 7, 25, 5]

# Combinamos la lista
combinar = list(zip(productos, precios, stock))

# Filtramos los productos con stock mayor a 0
filtrar = list(filter(
    lambda item: item[2] > 0, combinar
))

# Tramsformamos con ITBIS 18%  y clasificamos
catalogo = list(map(
    lambda item: f"Producto: {item[0]} | Precio: RD${item[1] * 1.18:.2f} | "
                f"Stock: {item[2]} | "
                f"Clase: {'Barato' if item[1] * 1.18 < 1000 else 'Medio' if item[1] * 1.18 <= 15000 else 'Caro'}",
                filtrar
))

# Mostrar en pantalla cada producto con este formato exacto
for i, lista in enumerate(catalogo, start=1):
    print(f"{i}. {lista}")


# Calcular e imprimir el total de ingresos potenciales del inventario
print("\n=== INGRESOS TOTALES ===")

ingresos_totales = reduce(lambda acc, item: acc + (item[1] * 1.18 * item[2]), filtrar, 0)
print(f"Ingresos potenciales del inventario: {ingresos_totales:.2f}")

