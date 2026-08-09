from datetime import datetime

from .producto import Producto
from .pago import MetodoPago
from .inventario import Inventario


class LineaVenta:
    def __init__(self, producto: Producto, cantidad: float):
        self.producto = producto
        self.cantidad = cantidad
        self.precio_unitario = producto.precio_venta

    def subtotal(self) -> float:
        return self.cantidad * self.precio_unitario


class Venta:
    def __init__(self, id_venta: str, fecha: datetime = None):

        if fecha is None:
            fecha = datetime.now()
        self.id_venta = id_venta
        self.fecha = fecha
        self.lineas = []
        self.metodo_pago = None
        self.estado = "abierta"
        

    def agregar_producto(self, producto: Producto, cantidad: float) -> None:
        linea = LineaVenta(producto, cantidad)
        self.lineas.append(linea)

    def calcular_total(self) -> float:
        return sum(linea.subtotal() for linea in self.lineas)

    def cerrar_venta(self, metodo_pago: MetodoPago, inventario: Inventario) -> bool:
        total = self.calcular_total()

        if not metodo_pago.procesar(total):
            return False

        for linea in self.lineas:
            inventario.registrar_salida(
                linea.producto.id_producto,
                linea.cantidad,
                referencia = self.id_venta
            )

        self.metodo_pago = metodo_pago
        self.estado = "cerrada"
        return True

    def __repr__(self) -> str:
        return (
            f"<Venta {self.id_venta} | {len(self.lineas)} lineas | Total: ${self.calcular_total()} | {self.estado}>"
        )
