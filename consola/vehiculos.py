# vehiculos.py
# Permite registrar vehículos, asociarlos a clientes, consultar por placa y ver historial.

import data

def menu_vehiculos():
    """Menú de opciones para vehículos"""
    while True:
        print("\n--- GESTIÓN DE VEHÍCULOS ---")
        print("1. Registrar vehículo")
        print("2. Editar vehículo")
        print("3. Consultar por placa")
        print("4. Ver historial de reparaciones")
        print("5. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_vehiculo()
        elif opcion == "2":
            editar_vehiculo()
        elif opcion == "3":
            consultar_por_placa()
        elif opcion == "4":
            ver_historial_reparaciones()
        elif opcion == "5":
            break
        else:
            print("Opción no válida.")

def registrar_vehiculo():
    """Registra un nuevo vehículo y lo asocia a un cliente por cédula"""
    print("\n--- Registrar Vehículo ---")
    placa = input("Placa: ")

    # Validar placa única
    for v in data.vehiculos:
        if v["placa"] == placa:
            print("Error: Ya existe un vehículo con esa placa.")
            return

    cedula_propietario = input("Cédula del propietario: ")

    # Verificar que el cliente exista
    cliente_existe = False
    for c in data.clientes:
        if c["cedula"] == cedula_propietario:
            cliente_existe = True
            break

    if not cliente_existe:
        print("Error: No existe un cliente con esa cédula.")
        return

    marca = input("Marca: ")
    modelo = input("Modelo: ")
    año = input("Año: ")

    vehiculo = {
        "placa": placa,
        "cedula_propietario": cedula_propietario,
        "marca": marca,
        "modelo": modelo,
        "año": año
    }

    data.vehiculos.append(vehiculo)
    print("Vehículo registrado exitosamente.")

def editar_vehiculo():
    """Edita datos de un vehículo existente"""
    print("\n--- Editar Vehículo ---")
    placa = input("Ingrese la placa del vehículo a editar: ")

    for v in data.vehiculos:
        if v["placa"] == placa:
            print("Datos actuales:", v)
            v["marca"] = input("Nueva marca: ") or v["marca"]
            v["modelo"] = input("Nuevo modelo: ") or v["modelo"]
            v["año"] = input("Nuevo año: ") or v["año"]
            print("Vehículo actualizado.")
            return

    print("Vehículo no encontrado.")

def consultar_por_placa():
    """Busca un vehículo por placa y muestra sus datos"""
    print("\n--- Consultar por Placa ---")
    placa = input("Ingrese la placa: ")

    for v in data.vehiculos:
        if v["placa"] == placa:
            print(f"Placa: {v['placa']}")
            print(f"Propietario: {v['cedula_propietario']}")
            print(f"Marca: {v['marca']}")
            print(f"Modelo: {v['modelo']}")
            print(f"Año: {v['año']}")
            return

    print("Vehículo no encontrado.")

def ver_historial_reparaciones():
    """Muestra las órdenes de servicio asociadas a un vehículo"""
    print("\n--- Historial de Reparaciones ---")
    placa = input("Ingrese la placa del vehículo: ")

    ordenes_vehiculo = [o for o in data.ordenes if o["vehiculo_placa"] == placa]

    if not ordenes_vehiculo:
        print("El vehículo no tiene reparaciones registradas.")
        return

    for o in ordenes_vehiculo:
        print(f"Orden #{o['id']} - Diagnóstico: {o['diagnostico']} - Total: {o['total']}")