# 🧠 Sistema de Inventario en Python – MVP-001

📦 **Proyecto profesional** desarrollado en Python como parte de un entrenamiento estilo empresa (Google / Microsoft).  
Este sistema gestiona productos, calcula precios finales con ITBIS, clasifica por rangos de precio, filtra productos disponibles y calcula los ingresos potenciales del inventario usando exclusivamente programación funcional.

---

## 🚀 Objetivos del Proyecto

✅ Combinar productos, precios y stock en una sola estructura.  
✅ Filtrar solo los productos con stock disponible.  
✅ Calcular el **precio final con ITBIS del 18%**.  
✅ Clasificar los productos por rango de precio:  
- **Barato**: < RD$1000  
- **Medio**: ≤ RD$15000  
- **Caro**: > RD$15000  
✅ Calcular el total potencial del inventario usando `reduce()`.

---

## 🧰 Herramientas utilizadas

- `zip()` – para combinar listas en tuplas.  
- `filter()` – para filtrar productos disponibles.  
- `map()` – para transformar datos y formatear la salida.  
- `lambda` – para funciones anónimas dentro de map/filter/reduce.  
- `reduce()` – para calcular el total del inventario.

---

## 📊 Ejemplo de salida

1. Producto: Mouse | Precio final: RD$354.00 | Stock: 15 | Clase: Barato


2. Producto: Laptop | Precio final: RD$29500.00 | Stock: 8 | Clase: Caro


3. Producto: Tablet | Precio final: RD$14160.00 | Stock: 12 | Clase: Medio ...



💰 Ingresos potenciales del inventario: RD$ 523400.00

---

## 🧪 Reglas del Proyecto

- ❌ No se pueden usar bucles `for` ni `while`.  
- ✅ Solo se permiten `zip()`, `map()`, `filter()`, `lambda` y `reduce()`.  
- ✅ El resultado debe estar formateado con **dos decimales**.  
- ✅ Código limpio, ordenado y con variables descriptivas.

---

## 🏁 Autor

Desarrollado por **Luis Sosa** como parte de su formación profesional en Python 👨‍💻.


---

