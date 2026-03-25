# ordenes.py
# Permite crear órdenes, asignar mecánicos, registrar diagnósticos, agregar servicios/repuestos y calcular total.

import data
from datetime import datetime

def menu_ordenes():
    """Menú de órdenes de servicio"""
    while True:
        print("\n--- ÓRDENES DE SERVICIO ---")
        print("1. Crear orden")
        print("2. Asignar mecánico")
        print("3. Registrar diagnóstico")
        print("4. Cambiar estado")
        print("5. Agregar servicios y repuestos")
        print("6. Calcular costo total")
        print("7. Cerrar orden")
        print("8. Volver")

        opcion = input("Seleccione: ")

        if opcion == "1":
            crear_orden()
        elif opcion == "2":
            asignar_mecanico()
        elif opcion == "3":
            registrar_diagnostico()
        elif opcion == "4":
            cambiar_estado()
        elif opcion == "5":
            agregar_servicios_repuestos()
        elif opcion == "6":
            calcular_costo()
        elif opcion == "7":
            cerrar_orden()
        elif opcion == "8":
            break
        else:
            print("Opción no válida.")

def crear_orden():
    """Crea una nueva orden de servicio"""
    print("\n--- Crear Orden de Servicio ---")

    # Generar ID único (simplificado)
    id_orden = len(data.ordenes) + 1

    cedula_cliente = input("Cédula del cliente: ")
    placa_vehiculo = input("Placa del vehículo: ")

    # Validar cliente y vehículo (simplificado - deberías verificar que existan)
    orden = {
        "id": id_orden,
        "cliente_cedula": cedula_cliente,
        "vehiculo_placa": placa_vehiculo,
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "estado": "Pendiente",
        "diagnostico": "",
        "mecanico_asignado": None,
        "servicios": [],  # Lista de servicios realizados
        "repuestos": [],  # Lista de repuestos usados
        "total": 0
    }

    data.ordenes.append(orden)
    print(f"Orden #{id_orden} creada exitosamente.")

def asignar_mecanico():
    """Asigna un mecánico a una orden"""
    print("\n--- Asignar Mecánico ---")
    id_orden = int(input("ID de la orden: "))

    for o in data.ordenes:
        if o["id"] == id_orden:
            # Mostrar mecánicos disponibles
            print("Mecánicos disponibles:")
            for m in data.mecanicos:
                if m["disponible"]:
                    print(f"{m['id']} - {m['nombre']}")

            id_mecanico = int(input("ID del mecánico a asignar: "))
            for m in data.mecanicos:
                if m["id"] == id_mecanico:
                    o["mecanico_asignado"] = m["nombre"]
                    m["disponible"] = False  # Lo marcamos como ocupado
                    print("Mecánico asignado.")
                    return

            print("Mecánico no encontrado.")
            return

    print("Orden no encontrada.")

def registrar_diagnostico():
    """Registra el diagnóstico de una orden"""
    print("\n--- Registrar Diagnóstico ---")
    id_orden = int(input("ID de la orden: "))

    for o in data.ordenes:
        if o["id"] == id_orden:
            o["diagnostico"] = input("Ingrese el diagnóstico: ")
            print("Diagnóstico registrado.")
            return

    print("Orden no encontrada.")

def cambiar_estado():
    """Cambia el estado de una orden"""
    print("\n--- Cambiar Estado de Orden ---")
    id_orden = int(input("ID de la orden: "))

    for o in data.ordenes:
        if o["id"] == id_orden:
            print("Estados disponibles: Pendiente, En progreso, Completada, Facturada")
            nuevo_estado = input("Nuevo estado: ")
            o["estado"] = nuevo_estado
            print("Estado actualizado.")
            return

    print("Orden no encontrada.")

def agregar_servicios_repuestos():
    """Agrega servicios y repuestos a una orden"""
    print("\n--- Agregar Servicios y Repuestos ---")
    id_orden = int(input("ID de la orden: "))

    for o in data.ordenes:
        if o["id"] == id_orden:
            while True:
                print("\n1. Agregar servicio")
                print("2. Agregar repuesto")
                print("3. Terminar")
                subop = input("Seleccione: ")

                if subop == "1":
                    servicio = input("Nombre del servicio: ")
                    precio = float(input("Precio del servicio: "))
                    o["servicios"].append({"nombre": servicio, "precio": precio})
                    print("Servicio agregado.")
                elif subop == "2":
                    repuesto = input("Nombre del repuesto: ")
                    cantidad = int(input("Cantidad: "))
                    precio_unitario = float(input("Precio unitario: "))

                    # Verificar stock (simplificado)
                    o["repuestos"].append({
                        "nombre": repuesto,
                        "cantidad": cantidad,
                        "precio_unitario": precio_unitario
                    })
                    print("Repuesto agregado.")
                elif subop == "3":
                    break
            return

    print("Orden no encontrada.")

def calcular_costo():
    """Calcula el costo total de una orden"""
    print("\n--- Calcular Costo Total ---")
    id_orden = int(input("ID de la orden: "))

    for o in data.ordenes:
        if o["id"] == id_orden:
            total_servicios = sum(s["precio"] for s in o["servicios"])
            total_repuestos = sum(r["cantidad"] * r["precio_unitario"] for r in o["repuestos"])
            o["total"] = total_servicios + total_repuestos
            print(f"Total calculado: ${o['total']:.2f}")
            return

    print("Orden no encontrada.")

def cerrar_orden():
    """Marca una orden como cerrada"""
    print("\n--- Cerrar Orden ---")
    id_orden = int(input("ID de la orden: "))

    for o in data.ordenes:
        if o["id"] == id_orden:
            o["estado"] = "Completada"
            print("Orden cerrada exitosamente.")
            return

    print("Orden no encontrada.")