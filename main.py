from modelo.producto import Producto
from modelo.inventario import Inventario



inventario = Inventario()

inventario.agregar_producto(Producto("P001", "Marcador de pizarra", 1.10, 110))
inventario.agregar_producto(Producto("P002", "Carpeta plastica", 1.70, 70))
inventario.agregar_producto(Producto("P003", "Tijera escolar", 0.80, 18))


print("\n----------------------------------")


# Aumentar el stock de uno
inventario.actualizar_stock("P001", 50)

# Reducir el stock de otro
inventario.actualizar_stock("P002", -10)

print("\n----------------------------------")

stock_final = inventario.consultar_stock("P003")
print(f"\nStock final de P003: {stock_final} unidades")

print("\n----------------------------------")

inventario.listar()

print("Intento de despacho invalido")
try:
    inventario.actualizar_stock("P003", -100)
except ValueError as e:
    print(f"\nError: {e}")

print("\n----------------------------------")

