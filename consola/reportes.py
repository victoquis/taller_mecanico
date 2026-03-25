# reportes.py
# Genera reportes de ingresos, servicios más solicitados, mecánicos productivos y repuestos usados.

import data
from collections import Counter

def menu_reportes():
    """Menú de reportes"""
    while True:
        print("\n--- REPORTES ---")
        print("1. Reporte de ingresos")
        print("2. Reporte de servicios más solicitados")
        print("3. Reporte de mecánicos productivos")
        print("4. Reporte de repuestos usados")
        print("5. Volver")

        opcion = input("Seleccione: ")

        if opcion == "1":
            reporte_ingresos()
        elif opcion == "2":
            reporte_servicios()
        elif opcion == "3":
            reporte_mecanicos()
        elif opcion == "4":
            reporte_repuestos()
        elif opcion == "5":
            break
        else:
            print("Opción no válida.")

def reporte_ingresos():
    """Muestra el total de ingresos facturados"""
    print("\n--- Reporte de Ingresos ---")
    total = sum(f["total"] for f in data.facturas)
    print(f"Ingresos totales: ${total:.2f}")

def reporte_servicios():
    """Muestra los servicios más realizados"""
    print("\n--- Servicios Más Solicitados ---")
    servicios = []

    for o in data.ordenes:
        for s in o["servicios"]:
            servicios.append(s["nombre"])

    if not servicios:
        print("No hay servicios registrados.")
        return

    contador = Counter(servicios)
    for servicio, cantidad in contador.most_common():
        print(f"{servicio}: {cantidad} veces")

def reporte_mecanicos():
    """Muestra los mecánicos con más órdenes completadas"""
    print("\n--- Mecánicos Productivos ---")
    conteo = {}

    for o in data.ordenes:
        if o["mecanico_asignado"]:
            mecanico = o["mecanico_asignado"]
            conteo[mecanico] = conteo.get(mecanico, 0) + 1

    if not conteo:
        print("No hay órdenes asignadas a mecánicos.")
        return

    # Ordenar de mayor a menor
    for mecanico, cantidad in sorted(conteo.items(), key=lambda x: x[1], reverse=True):
        print(f"{mecanico}: {cantidad} órdenes")

def reporte_repuestos():
    """Muestra los repuestos más utilizados"""
    print("\n--- Repuestos Usados ---")
    repuestos = []

    for o in data.ordenes:
        for r in o["repuestos"]:
            repuestos.append(r["nombre"])

    if not repuestos:
        print("No hay repuestos usados en órdenes.")
        return

    contador = Counter(repuestos)
    for repuesto, cantidad in contador.most_common():
        print(f"{repuesto}: {cantidad} veces")