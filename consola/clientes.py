# clientes.py
# Permite registrar, editar, eliminar, buscar y ver historial de servicios de clientes.

import data  # Accedemos a la lista de clientes
import utils

def menu_clientes():
    """Menú de opciones para clientes"""
    while True:
        print("\n--- GESTIÓN DE CLIENTES ---")
        print("1. Registrar cliente")
        print("2. Editar cliente")
        print("3. Eliminar cliente")
        print("4. Buscar cliente")
        print("5. Ver historial de servicios")
        print("6. Volver al menú principal")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_cliente()
        elif opcion == "2":
            editar_cliente()
        elif opcion == "3":
            eliminar_cliente()
        elif opcion == "4":
            buscar_cliente()
        elif opcion == "5":
            ver_historial()
        elif opcion == "6":
            break
        else:
            print("Opción no válida.")

def registrar_cliente():
    """Solicita datos y agrega un nuevo cliente a la lista"""
    print("\n--- Registrar Cliente ---")
    cedula = input("Cédula: ")
    nombre = input("Nombre completo: ")
    telefono = input("Teléfono: ")
    email = input("Email: ")

    # Validar que la cédula no esté repetida
    for c in data.clientes:
        if c["cedula"] == cedula:
            print("Error: Ya existe un cliente con esa cédula.")
            return

    # Crear diccionario con datos del cliente
    cliente = {
        "cedula": cedula,
        "nombre": nombre,
        "telefono": telefono,
        "email": email
    }

    data.clientes.append(cliente)
    print("Cliente registrado exitosamente.")

def editar_cliente():
    """Busca un cliente por cédula y permite editar sus datos"""
    print("\n--- Editar Cliente ---")
    cedula = input("Ingrese la cédula del cliente a editar: ")

    for cliente in data.clientes:
        if cliente["cedula"] == cedula:
            print("Datos actuales:", cliente)
            cliente["nombre"] = input("Nuevo nombre (Enter para dejar igual): ") or cliente["nombre"]
            cliente["telefono"] = input("Nuevo teléfono: ") or cliente["telefono"]
            cliente["email"] = input("Nuevo email: ") or cliente["email"]
            print("Cliente actualizado.")
            return

    print("Cliente no encontrado.")

def eliminar_cliente():
    """Elimina un cliente por cédula"""
    print("\n--- Eliminar Cliente ---")
    cedula = input("Ingrese la cédula del cliente a eliminar: ")

    for i, cliente in enumerate(data.clientes):
        if cliente["cedula"] == cedula:
            confirm = input(f"¿Eliminar a {cliente['nombre']}? (s/n): ")
            if confirm.lower() == "s":
                del data.clientes[i]
                print("Cliente eliminado.")
            return

    print("Cliente no encontrado.")

def buscar_cliente():
    """Busca y muestra datos de un cliente por cédula o nombre"""
    print("\n--- Buscar Cliente ---")
    criterio = input("Buscar por cédula o nombre: ").lower()

    resultados = []
    for c in data.clientes:
        if criterio in c["cedula"].lower() or criterio in c["nombre"].lower():
            resultados.append(c)

    if resultados:
        for c in resultados:
            print(f"{c['cedula']} - {c['nombre']} - {c['telefono']} - {c['email']}")
    else:
        print("No se encontraron clientes.")

def ver_historial():
    """Muestra las órdenes de servicio de un cliente"""
    print("\n--- Historial de Servicios ---")
    cedula = input("Ingrese la cédula del cliente: ")

    # Buscamos órdenes asociadas a ese cliente
    ordenes_cliente = [o for o in data.ordenes if o["cliente_cedula"] == cedula]

    if not ordenes_cliente:
        print("El cliente no tiene órdenes registradas.")
        return

    for o in ordenes_cliente:
        print(f"Orden #{o['id']} - Fecha: {o['fecha']} - Estado: {o['estado']} - Total: {o['total']}")