from modelo.producto import Producto


class Inventario:

    def __init__(self):
        self.__productos: dict[str, Producto] = {}

    def agregar_producto(self, producto: Producto) -> None:
        if producto.codigo in self.__productos:
            raise ValueError(
                f"Ya existe un producto con código '{producto.codigo}'."
            )
        self.__productos[producto.codigo] = producto
        print(f"Producto agregado: {producto}")

    def actualizar_stock(self, codigo: str, cantidad: int) -> None:
        producto = self.__buscar_producto(codigo)
        producto.modificar_stock(cantidad)

        if cantidad > 0:
            print(f"Ingreso de {cantidad} unidades -> {producto}")
        else:
            print(f"Despacho de {abs(cantidad)} unidades -> {producto}")

    def consultar_stock(self, codigo: str) -> int:
        return self.__buscar_producto(codigo).stock

    def __buscar_producto(self, codigo: str) -> Producto:
        if codigo not in self.__productos:
            raise KeyError(f"No se encontró producto con código '{codigo}'.")
        return self.__productos[codigo]

    def listar(self) -> None:
        print("\nINVENTARIO ACTUAL:")
        print("-" * 50)
        for producto in self.__productos.values():
            print(producto)
        print("-" * 50)