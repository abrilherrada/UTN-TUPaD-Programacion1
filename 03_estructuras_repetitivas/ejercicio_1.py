nombre = input("Cliente: ").title()

while not nombre.isalpha():
  nombre = input("El nombre debe contener solo letras. Cliente: ").title()

cantidad_productos = input("Cantidad de productos: ")

while not cantidad_productos.isdigit() or int(cantidad_productos) == 0:
  cantidad_productos = input("La cantidad debe ser un número entero positivo. Cantidad de productos: ")

cantidad_productos = int(cantidad_productos)

total_sin_descuento = 0
total_con_descuento = 0

for productos in range(cantidad_productos):
  precio = input(f"Producto {productos + 1} - Precio: ")

  while not precio.isdigit() or int(precio) == 0:
    precio = input("El precio debe ser un número entero positivo. Precio: ")
  
  precio = int(precio)

  tiene_descuento = input(f"Producto {productos + 1} - Precio: ${precio} - Descuento (S/N): ").strip().upper()

  while tiene_descuento not in ("S", "N"):
    tiene_descuento = input("""Respuesta inválida. Elija una de las siguientes opciones:
    S - El producto tiene descuento
    N - El producto no tiene descuento
    Descuento: """).strip().upper()

  total_sin_descuento += precio  
  total_con_descuento += precio * 0.9 if tiene_descuento == "S" else precio

ahorro = total_sin_descuento - total_con_descuento
promedio_producto = total_con_descuento / cantidad_productos

print(f"Cliente: {nombre}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio_producto:.2f}")