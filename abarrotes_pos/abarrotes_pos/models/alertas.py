from .inventario import Inventario


class Alerta:
    def __init__(self, mensaje: str, producto_id: str):
        self.mensaje = mensaje
        self.producto_id = producto_id

    def __repr__(self) -> str:
        return (
            f"{self.mensaje}"
        )


def generar_alertas_de_stock(inventario: Inventario) -> list:
    alertas = []

    for producto in inventario.productos_bajos():
        mensaje = f"Solo quedan {producto.stock_actual} piezas de {producto.nombre}"
        alerta = Alerta(mensaje, producto.id_producto)
        alertas.append(alerta)

    return alertas