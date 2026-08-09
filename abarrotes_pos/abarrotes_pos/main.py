from models.producto import Producto, UnidadMedida
from models.inventario import Inventario
from models.venta import Venta
from models.pago import PagoEfectivo, PagoTarjeta
from models.caja import Caja
from models.alertas import generar_alertas_de_stock

def separador(titulo: str) -> None:
    print(f"\n{'=' * 50}")
    print(titulo)
    print("=" * 50)

def main():
    # Dar de Alta catalago
    separador("1. Alta de catalogo")
    inventario = Inventario()

    productos = [
        Producto("P001", "Coca-Cola 600ml", precio_compra = 12, precio_venta = 18,
                 stock_actual = 20, stock_minimo = 5, unidad = UnidadMedida.PIEZA),
        Producto("P002", "Pan Bimbo", precio_compra = 30, precio_venta = 42,
                 stock_actual = 8, stock_minimo = 5, unidad = UnidadMedida.PIEZA),
        Producto("P003", "Jitomate", precio_compra = 15, precio_venta = 22,
                 stock_actual = 10, stock_minimo = 4, unidad = UnidadMedida.KILOGRAMO)
    ]

    for p in productos:
        inventario.agregar_producto(p)
        print(f" dado de alta: {p}")

    # Llega mercancia del proveedor
    separador("2. Entrada de mercancia")
    inventario.registrar_entrada("P002", 15, referencia="Proveedor Bimbo")
    print(f" Pan Bimbo repuesto -> stock actual: {inventario.obtener_producto('P002').stock_actual}")

    separador("3. Apertura de caja")
    caja = Caja(fondo_inicial = 500)
    print(f" Caja abierta con fondo inicial: ${caja.fondo_inicial:.2f}")

    separador("4. Registrando ventas")

    venta1 = Venta("V001")
    venta1.agregar_producto(inventario.obtener_producto("P001"), cantidad = 3)
    venta1.agregar_producto(inventario.obtener_producto("P003"), cantidad = 2)
    pago1 = PagoEfectivo(monto_recibido = 100)
    if venta1.cerrar_venta(pago1, inventario):
        caja.registrar_venta(venta1)
        print(f" {venta1} | pago con ${pago1.monto_recibido:.2f}, cambio: ${pago1.cambio:.2f}")

    else:
        print(f" Venta {venta1.id_venta} rechazada: pago insuficiente")

    venta2 = Venta("V002")
    venta2.agregar_producto(inventario.obtener_producto("P002"), cantidad = 10)
    pago2 = PagoTarjeta(referencia_autorizacion="AUTH-9921")
    if venta2.cerrar_venta(pago2, inventario):
        caja.registrar_venta(venta2)
        print(f" {venta2} | pago con {pago2.nombre()}")
    else:
        print(f" Venta {venta2.id_venta} rechazada")

    venta3 = Venta("V003")
    venta3.agregar_producto(inventario.obtener_producto("P001"), cantidad = 10)
    pago3 = PagoEfectivo(monto_recibido = 20)
    if venta3.cerrar_venta(pago3, inventario):
        caja.registrar_venta(venta3)
        print(f" {venta3}")
    else:
        print(f" Venta {venta3.id_venta} rechazada: efectivo insuficiente "
              f"(entrego ${pago3.monto_recibido:.2f}, total ${venta3.calcular_total():.2f})")

    separador("5. Corte de caja")
    print(f" {caja.corte()}")

    separador("6. Alertas de stock")
    alertas = generar_alertas_de_stock(inventario)
    if alertas:
        for alerta in alertas:
            print(f" ⚠ {alerta}")

    else:
        print(" Sin alertas, todo el stock esta por encima del minimo.")

    separador("7. Bitacora de inventario")
    for movimiento in inventario.movimientos:
        print(f" {movimiento}")


if __name__ == "__main__":
    main()
