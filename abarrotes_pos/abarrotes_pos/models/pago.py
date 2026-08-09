from abc import ABC, abstractmethod


class MetodoPago(ABC):
    """Clase base abstracta. Nadie debería instanciar esto directamente."""

    @abstractmethod
    def procesar(self, monto: float) -> bool:
        """
        TODO en cada subclase:
        Debe devolver True si el pago se procesó correctamente.
        """
        raise NotImplementedError

    @abstractmethod
    def nombre(self) -> str:
        """TODO: devolver un string identificando el método, ej 'Efectivo', 'Tarjeta'."""
        raise NotImplementedError


class PagoEfectivo(MetodoPago):
    def __init__(self, monto_recibido: float = 0):
        self.monto_recibido = monto_recibido
        self.cambio = 0

    def procesar(self, monto: float) -> bool:

        if self.monto_recibido < monto:
            return False

        self.cambio = self.monto_recibido - monto
        return True

    def nombre(self) -> str:
        return "Efectivo"


class PagoTarjeta(MetodoPago):
    def __init__(self, referencia_autorizacion: str = None):
        self.referencia_autorizacion = referencia_autorizacion

    def procesar(self, monto: float) -> bool:
        return True

    def nombre(self) -> str:
        return "Tarjeta"
