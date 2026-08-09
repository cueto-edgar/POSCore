from enum import Enum


class UnidadMedida(Enum):
    """Tipo de unidad en la que se vende el producto."""
    PIEZA = "pza"
    KILOGRAMO = "kg"
    LITRO = "litro"


class Producto:
    def __init__(
        self,
        id_producto: str,
        nombre: str,
        precio_compra: float,
        precio_venta: float,
        stock_actual: float,
        stock_minimo: float,
        unidad: UnidadMedida = UnidadMedida.PIEZA,
    ):

        if stock_minimo < 0:
            raise ValueError("el stock no puede ser negativo")

        self.id_producto = id_producto
        self.nombre = nombre
        self.stock_minimo = stock_minimo
        self.unidad = unidad
        self.precio_compra = precio_compra
        self.precio_venta = precio_venta
        self.stock_actual = stock_actual 

    @property
    def precio_compra(self) -> float:
        return self._precio_compra

    @precio_compra.setter
    def precio_compra(self, nuevo_valor: float):
        if nuevo_valor < 0:
            raise ValueError(
                f"precio de compra invalido para '{self.nombre}': {nuevo_valor}"
            )
        self._precio_compra = nuevo_valor

    @property
    def precio_venta(self) -> float:
        return self._precio_venta

    @precio_venta.setter
    def precio_venta(self, nuevo_valor: float):
        if nuevo_valor < 0:
            raise ValueError(
                f"Precio de venta invalido para '{self.nombre}': {nuevo_valor}"
            )
        self._precio_venta = nuevo_valor


    @property
    def stock_actual(self) -> float:
        return self._stock_actual

    @stock_actual.setter
    def stock_actual(self, nuevo_valor: float) -> None:
        if nuevo_valor < 0:
            raise ValueError(
                f"Stock invalido para '{self.nombre}': no puede quedar en {nuevo_valor}"
            )
        self._stock_actual = nuevo_valor


    def necesita_reabasto(self) -> bool:
        return self.stock_actual <= self.stock_minimo
    
    def calcular_margen(self) -> float:
        return self.precio_venta - self.precio_compra

    def __repr__(self) -> str:
        return (
            f"<producto {self.nombre} | stock: {self.stock_actual}{self.unidad.value} "
            f"| venta: ${self.precio_venta:.2f}>"
        )
