from datetime import datetime
from enum import Enum

from .producto import Producto


class TipoMovimiento(Enum):
    ENTRADA = "entrada"
    SALIDA = "salida"


class MovimientoInventario:
    def __init__(
        self,
        producto: Producto,
        cantidad: float,
        tipo: TipoMovimiento,
        fecha: datetime = None,
        referencia: str = None,
    ):

        if fecha is None:
            fecha = datetime.now()
        
        self.producto = producto
        self.cantidad = cantidad
        self.tipo = tipo
        self.fecha = fecha
        self.referencia = referencia
        

    def __repr__(self) -> str:
        return (
            f"{self.tipo.value} {self.cantidad} x {self.producto.nombre} - {self.fecha.strftime('%Y-%m-%d %H:%M')}"
        )


class Inventario:
    def __init__(self):
        self.productos = {}
        self.movimientos = []

    def agregar_producto(self, producto: Producto) -> None:
        self.productos[producto.id_producto] = producto

    def obtener_producto(self, id_producto: str) -> Producto:
        if id_producto not in self.productos:
            raise ValueError(f"No existe un producto con id '{id_producto}'")
        return self.productos[id_producto]

    def registrar_entrada(self, id_producto: str, cantidad: float, referencia: str = None) -> None:
        producto = self.obtener_producto(id_producto)
        producto.stock_actual += cantidad

        movimiento = MovimientoInventario(
            producto = producto,
            cantidad = cantidad, 
            tipo = TipoMovimiento.ENTRADA,
            referencia = referencia,
        )

        self.movimientos.append(movimiento)

    def registrar_salida(self, id_producto: str, cantidad: float, referencia: str = None) -> None:
        producto = self.obtener_producto(id_producto)

        if cantidad > producto.stock_actual:
            raise ValueError(
                f"No hay suficiente stock de '{producto.nombre}'"
                f"disponible {producto.stock_actual}, solicitado {cantidad}"
            )

        producto.stock_actual -= cantidad

        movimiento = MovimientoInventario(
            producto = producto,
            cantidad = cantidad,
            tipo = TipoMovimiento.SALIDA,
            referencia = referencia,

        )

        self.movimientos.append(movimiento)

    def productos_bajos(self) -> list:
        return [p for p in self.productos.values() if p.necesita_reabasto()]
