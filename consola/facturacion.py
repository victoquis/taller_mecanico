# facturacion.py
# Genera facturas, calcula impuestos, registra métodos de pago y permite consultar/imprimir facturas.

import data
from datetime import datetime

def menu_facturacion():
    """Menú de facturación"""
    while True:
        print("\n--- FACTURACIÓN ---")
        print("1. Generar factura")
        print("2. Calcular impuestos")
        print("3. Registrar método de pago")
        print("4. Consultar facturas")
        print("5. Imprimir factura")
        print("6. Volver")

        opcion = input("Seleccione: ")

        if opcion == "1":
            generar_factura()
        elif opcion == "2":
            calcular_impuestos()
        elif opcion == "3":
            registrar_metodo_pago()
        elif opcion == "4":
            consultar_facturas()
        elif opcion == "5":
            imprimir_factura()
        elif opcion == "6":
            break
        else:
            print("Opción no válida.")

def generar_factura():
    """Genera una factura a partir de una orden completada"""
    print("\n--- Generar Factura ---")
    id_orden = int(input("ID de la orden a facturar: "))

    # Buscar la orden
    orden_encontrada = None
    for o in data.ordenes:
        if o["id"] == id_orden:
            orden_encontrada = o
            break

    if not orden_encontrada:
        print("Orden no encontrada.")
        return

    if orden_encontrada["estado"] != "Completada":
        print("Solo se pueden facturar órdenes completadas.")
        return

    # Verificar que no esté ya facturada
    for f in data.facturas:
        if f["id_orden"] == id_orden:
            print("Esta orden ya fue facturada.")
            return

    # Crear factura
    factura = {
        "numero": len(data.facturas) + 1,
        "id_orden": id_orden,
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "subtotal": orden_encontrada["total"],
        "impuestos": 0,  # Se calculará después
        "total": orden_encontrada["total"],
        "metodo_pago": None,
        "cliente": orden_encontrada["cliente_cedula"],
        "vehiculo": orden_encontrada["vehiculo_placa"]
    }

    data.facturas.append(factura)
    print(f"Factura #{factura['numero']} generada. Subtotal: ${factura['subtotal']:.2f}")

def calcular_impuestos():
    """Calcula impuestos sobre una factura (ejemplo: 19% IVA)"""
    print("\n--- Calcular Impuestos ---")
    num_factura = int(input("Número de factura: "))

    for f in data.facturas:
        if f["numero"] == num_factura:
            if f["impuestos"] > 0:
                print("Los impuestos ya fueron calculados.")
                return

            iva = f["subtotal"] * 0.19  # 19% de IVA
            f["impuestos"] = iva
            f["total"] = f["subtotal"] + iva
            print(f"IVA calculado: ${iva:.2f}")
            print(f"Nuevo total: ${f['total']:.2f}")
            return

    print("Factura no encontrada.")

def registrar_metodo_pago():
    """Registra el método de pago de una factura"""
    print("\n--- Registrar Método de Pago ---")
    num_factura = int(input("Número de factura: "))

    for f in data.facturas:
        if f["numero"] == num_factura:
            print("Métodos disponibles: Efectivo, Tarjeta, Transferencia")
            metodo = input("Método de pago: ")
            f["metodo_pago"] = metodo
            print("Método de pago registrado.")
            return

    print("Factura no encontrada.")

def consultar_facturas():
    """Muestra todas las facturas generadas"""
    print("\n--- Consultar Facturas ---")
    if not data.facturas:
        print("No hay facturas generadas.")
        return

    for f in data.facturas:
        print(f"Factura #{f['numero']} - Fecha: {f['fecha']} - Total: ${f['total']:.2f} - Pago: {f['metodo_pago']}")

def imprimir_factura():
    """Muestra el detalle completo de una factura"""
    print("\n--- Imprimir Factura ---")
    num_factura = int(input("Número de factura: "))

    for f in data.facturas:
        if f["numero"] == num_factura:
            print("\n" + "="*40)
            print("           FACTURA")
            print("="*40)
            print(f"Número: {f['numero']}")
            print(f"Fecha: {f['fecha']}")
            print(f"Cliente: {f['cliente']}")
            print(f"Vehículo: {f['vehiculo']}")
            print("-"*40)
            print(f"Subtotal: ${f['subtotal']:.2f}")
            print(f"Impuestos: ${f['impuestos']:.2f}")
            print(f"TOTAL: ${f['total']:.2f}")
            print(f"Método de pago: {f['metodo_pago']}")
            print("="*40)
            return

    print("Factura no encontrada.")