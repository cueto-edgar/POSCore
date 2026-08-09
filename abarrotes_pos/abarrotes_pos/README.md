# Abarrotes POS

Grocery store management system built in Python with OOP — not just a
point of sale. It handles sales, inventory tracking (stock in/out),
cash register reconciliation, and low-stock alerts. Designed so the
final UI can be extremely simple to use, even for someone with no
prior training. All business logic lives in `models/`, completely
decoupled from any interface.

**Current version: V0.0.1** — backend complete and tested end to end.
No user interface yet; everything runs from the console via `main.py`.

## Features implemented so far

- **Product catalog** (`Producto`) — purchase/sale price, current and
  minimum stock, unit of measure (piece, kg, liter). Fully encapsulated
  with validated setters (no negative prices or stock, ever).
- **Inventory control** (`Inventario`) — stock in/out with a full audit
  log (`MovimientoInventario`) recording what happened, when, and why.
  Stock-out is blocked if there isn't enough inventory.
- **Payments** (`MetodoPago`) — abstract base class with `PagoEfectivo`
  (cash, with change calculation) and `PagoTarjeta` (card) as concrete
  implementations. New payment methods can be added without touching
  any code that already uses `MetodoPago`.
- **Sales** (`Venta`) — a sale is built up line by line (`LineaVenta`,
  which freezes the unit price at the time of sale) and only commits to
  inventory once payment has been successfully processed. A failed
  payment never touches stock.
- **Cash register** (`Caja`) — accumulates closed sales for a shift and
  produces a `CorteDeCaja` (reconciliation) separating cash vs. card
  totals, for any period (day, week, month).
- **Low-stock alerts** (`Alerta`) — scans the inventory and flags any
  product at or below its minimum stock threshold.

## Project structure
abarrotes_pos/
├── main.py # full day-of-operation simulation (console demo)
├── models/
│ ├── producto.py # Producto, UnidadMedida
│ ├── inventario.py # Inventario, MovimientoInventario, TipoMovimiento
│ ├── venta.py # Venta, LineaVenta
│ ├── pago.py # MetodoPago (abstract), PagoEfectivo, PagoTarjeta
│ ├── caja.py # Caja, CorteDeCaja
│ └── alertas.py # Alerta, generar_alertas_de_stock

## How classes relate to each other

- A `Producto` lives inside an `Inventario`.
- A `Venta` holds several `LineaVenta` objects (each pointing to a
  `Producto` and locking in its sale price at that moment).
- Closing a `Venta` uses a `MetodoPago` (polymorphism: cash and card
  process differently but are called the same way) and, only if the
  payment succeeds, deducts stock from the `Inventario`.
- `Caja` accumulates closed `Venta`s for a shift and builds a
  `CorteDeCaja` on demand, splitting totals by payment type via
  `isinstance()`.
- `alertas.py` reads the `Inventario` and reuses
  `Producto.necesita_reabasto()` to flag low stock.

## Running it

```bash
python3 main.py
```

This runs a simulated day: catalog setup, a supplier delivery,
opening the register, three sales (cash, card, and one rejected for
insufficient cash), a register reconciliation, stock alerts, and the
full inventory movement log.

## Requirements

Python 3.9+. Standard library only — no external dependencies.

## Roadmap

- [x] Core domain classes (Producto, Inventario, Pago, Venta, Caja, Alertas)
- [x] End-to-end console flow (`main.py`)
- [ ] Simplified user interface (elder-friendly, minimal training required)
- [ ] Data persistence (currently everything is in-memory only)
- [ ] Supplier / purchasing module
- [ ] Reporting (margins, best sellers, etc.)