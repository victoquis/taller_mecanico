# mecanicos.py
# Permite registrar, editar, consultar disponibilidad y asignar órdenes a mecánicos.

import data

def menu_mecanicos():
    """Menú de mecánicos"""
    while True:
        print("\n--- GESTIÓN DE MECÁNICOS ---")
        print("1. Registrar mecánico")
        print("2. Editar información")
        print("3. Consultar disponibilidad")
        print("4. Asignar órdenes")
        print("5. Volver")

        opcion = input("Seleccione: ")

        if opcion == "1":
            registrar_mecanico()
        elif opcion == "2":
            editar_mecanico()
        elif opcion == "3":
            consultar_disponibilidad()
        elif opcion == "4":
            asignar_ordenes()
        elif opcion == "5":
            break
        else:
            print("Opción no válida.")

def registrar_mecanico():
    """Registra un nuevo mecánico"""
    print("\n--- Registrar Mecánico ---")
    id_mecanico = len(data.mecanicos) + 1
    nombre = input("Nombre completo: ")
    especialidad = input("Especialidad: ")

    mecanico = {
        "id": id_mecanico,
        "nombre": nombre,
        "especialidad": especialidad,
        "disponible": True  # Por defecto está disponible
    }

    data.mecanicos.append(mecanico)
    print(f"Mecánico {nombre} registrado con ID {id_mecanico}.")

def editar_mecanico():
    """Edita datos de un mecánico"""
    print("\n--- Editar Mecánico ---")
    id_mecanico = int(input("ID del mecánico a editar: "))

    for m in data.mecanicos:
        if m["id"] == id_mecanico:
            print("Datos actuales:", m)
            m["nombre"] = input("Nuevo nombre: ") or m["nombre"]
            m["especialidad"] = input("Nueva especialidad: ") or m["especialidad"]
            print("Mecánico actualizado.")
            return

    print("Mecánico no encontrado.")

def consultar_disponibilidad():
    """Muestra todos los mecánicos y su estado de disponibilidad"""
    print("\n--- Disponibilidad de Mecánicos ---")
    for m in data.mecanicos:
        estado = "Disponible" if m["disponible"] else "Ocupado"
        print(f"ID: {m['id']} - {m['nombre']} - {estado}")

def asignar_ordenes():
    """Muestra las órdenes pendientes y permite asignar un mecánico"""
    print("\n--- Asignar Órdenes a Mecánicos ---")

    # Mostrar órdenes pendientes sin mecánico asignado
    pendientes = [o for o in data.ordenes if o["mecanico_asignado"] is None]

    if not pendientes:
        print("No hay órdenes pendientes por asignar.")
        return

    print("Órdenes pendientes:")
    for o in pendientes:
        print(f"Orden #{o['id']} - Cliente: {o['cliente_cedula']} - Vehículo: {o['vehiculo_placa']}")

    id_orden = int(input("ID de la orden a asignar: "))
    id_mecanico = int(input("ID del mecánico: "))

    # Buscar orden y mecánico
    orden_encontrada = None
    for o in data.ordenes:
        if o["id"] == id_orden:
            orden_encontrada = o
            break

    mecanico_encontrado = None
    for m in data.mecanicos:
        if m["id"] == id_mecanico:
            mecanico_encontrado = m
            break

    if orden_encontrada and mecanico_encontrado:
        if mecanico_encontrado["disponible"]:
            orden_encontrada["mecanico_asignado"] = mecanico_encontrado["nombre"]
            mecanico_encontrado["disponible"] = False
            print("Orden asignada correctamente.")
        else:
            print("El mecánico no está disponible.")
    else:
        print("Orden o mecánico no encontrado.")