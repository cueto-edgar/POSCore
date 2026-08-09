from datetime import datetime

from .venta import Venta
from .pago import PagoEfectivo, PagoTarjeta


class CorteDeCaja:
    def __init__(self, fecha_inicio: datetime, fecha_fin: datetime):
        self.fecha_inicio = fecha_inicio
        self.fecha_fin = fecha_fin
        self.total_efectivo = 0
        self.total_tarjeta = 0
        self.total_general = 0
        self.numero_de_ventas = 0

    def __repr__(self) -> str:
        return (
            f"<Corte {self.fecha_inicio.strftime('%Y-%m-%d')} a {self.fecha_fin.strftime('%Y-%m-%d')} | "
            f"Ventas: {self.numero_de_ventas} | Efectivo: ${self.total_efectivo:.2f} | "
            f"Tarjeta: ${self.total_tarjeta:.2f} | Total: ${self.total_general:.2f}>"
        )

class Caja:
    def __init__(self, fondo_inicial: float = 0):
        self.fondo_inicial = fondo_inicial
        self.fecha_apertura = datetime.now()
        self.estado = "abierta"
        self.ventas = []

    def registrar_venta(self, venta: Venta) -> None:
        if venta.estado != "cerrada":
            raise ValueError(f"La venta {venta.id_venta} no esta cerrada, no se puede registrar")
        self.ventas.append(venta)

    def total_efectivo(self) -> float:
        return sum(v.calcular_total() for v in self.ventas if isinstance(v.metodo_pago, PagoEfectivo))

    def total_tarjeta(self) -> float:
        return sum(v.calcular_total() for v in self.ventas if isinstance(v.metodo_pago, PagoTarjeta))

    def corte(self) -> CorteDeCaja:
        c = CorteDeCaja(self.fecha_apertura, datetime.now())
        c.total_efectivo = self.total_efectivo()
        c.total_tarjeta = self.total_tarjeta()
        c.total_general = c.total_efectivo + c.total_tarjeta
        c.numero_de_ventas = len(self.ventas)
        return c
