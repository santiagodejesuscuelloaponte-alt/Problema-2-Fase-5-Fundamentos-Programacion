
productos = [
    ["Hamburguesa", "Comidas rápidas", 30000],
    ["Pizza", "Comidas rápidas", 25000],
    ["Perro caliente", "Comidas rápidas", 18000],
    ["Ensalada", "Saludable", 22000],
    ["Lasaña", "Pastas", 28000],
    ["Sándwich", "Comidas rápidas", 15000]
]
categoria_objetivo = "Comidas rápidas"
umbral = 20000
descuento = 0.15
def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    return precio_final
print("====== PROMOCIONES DEL RESTAURANTE ======")

for producto in productos:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("------------------------------------------")
    print("Producto:", nombre)
    print("Precio base: $", precio_base)
    print("Precio final: $", precio_final)

print("------------------------------------------")
