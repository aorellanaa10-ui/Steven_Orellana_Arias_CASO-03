class Producto:
    def __init__(self, codigo: str, nombre: str, precio: float, stock: int):
        self.__codigo = codigo
        self.__nombre = nombre
        self.__precio = precio
        self.__stock = stock

    @property
    def codigo(self) -> str:
        return self.__codigo

    @property
    def nombre(self) -> str:
        return self.__nombre

    @property
    def precio(self) -> float:
        return self.__precio

    @property
    def stock(self) -> int:
        return self.__stock

    def hay_stock(self, cantidad: int) -> bool:
        return self.__stock >= cantidad

    def modificar_stock(self, cantidad: int) -> None:
        nuevo_stock = self.__stock + cantidad
        if nuevo_stock < 0:
            raise ValueError(
                f"Stock insuficiente para '{self.__nombre}'. "
                f"Stock actual: {self.__stock}, solicitado: {abs(cantidad)}."
            )
        self.__stock = nuevo_stock

    def __str__(self) -> str:
        return (
            f"[{self.__codigo}] {self.__nombre} "
            f"| Precio: ${self.__precio:.2f} "
            f"| Stock: {self.__stock} unidades"
        )