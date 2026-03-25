# repuestos.py
# Permite registrar repuestos, actualizar stock, consultar inventario y alertar stock bajo.

import data

def menu_repuestos():
    """Menú de repuestos"""
    while True:
        print("\n--- GESTIÓN DE REPUESTOS ---")
        print("1. Registrar repuesto")
        print("2. Actualizar stock")
        print("3. Consultar inventario")
        print("4. Alertar stock bajo")
        print("5. Volver")

        opcion = input("Seleccione: ")

        if opcion == "1":
            registrar_repuesto()
        elif opcion == "2":
            actualizar_stock()
        elif opcion == "3":
            consultar_inventario()
        elif opcion == "4":
            alertar_stock_bajo()
        elif opcion == "5":
            break
        else:
            print("Opción no válida.")

def registrar_repuesto():
    """Registra un nuevo repuesto en el inventario"""
    print("\n--- Registrar Repuesto ---")
    codigo = input("Código del repuesto: ")

    # Validar código único
    for r in data.repuestos:
        if r["codigo"] == codigo:
            print("Error: Ya existe un repuesto con ese código.")
            return

    nombre = input("Nombre del repuesto: ")
    cantidad = int(input("Cantidad inicial: "))
    precio = float(input("Precio unitario: "))
    stock_minimo = int(input("Stock mínimo para alerta: "))

    repuesto = {
        "codigo": codigo,
        "nombre": nombre,
        "cantidad": cantidad,
        "precio": precio,
        "stock_minimo": stock_minimo
    }

    data.repuestos.append(repuesto)
    print("Repuesto registrado exitosamente.")

def actualizar_stock():
    """Actualiza la cantidad de un repuesto (entrada o salida)"""
    print("\n--- Actualizar Stock ---")
    codigo = input("Código del repuesto: ")

    for r in data.repuestos:
        if r["codigo"] == codigo:
            print(f"Stock actual: {r['cantidad']}")
            operacion = input("¿Entrada o salida? (E/S): ").upper()
            cantidad = int(input("Cantidad: "))

            if operacion == "E":
                r["cantidad"] += cantidad
            elif operacion == "S":
                if r["cantidad"] >= cantidad:
                    r["cantidad"] -= cantidad
                else:
                    print("Error: Stock insuficiente.")
                    return
            else:
                print("Operación no válida.")
                return

            print(f"Nuevo stock: {r['cantidad']}")
            return

    print("Repuesto no encontrado.")

def consultar_inventario():
    """Muestra todos los repuestos en inventario"""
    print("\n--- Inventario de Repuestos ---")
    if not data.repuestos:
        print("No hay repuestos registrados.")
        return

    for r in data.repuestos:
        print(f"Código: {r['codigo']} - {r['nombre']} - Stock: {r['cantidad']} - Precio: ${r['precio']:.2f}")

def alertar_stock_bajo():
    """Muestra los repuestos con stock por debajo del mínimo"""
    print("\n--- Alertas de Stock Bajo ---")
    bajos = [r for r in data.repuestos if r["cantidad"] <= r["stock_minimo"]]

    if not bajos:
        print("No hay repuestos con stock bajo.")
        return

    for r in bajos:
        print(f"⚠️ {r['nombre']} - Stock: {r['cantidad']} (Mínimo: {r['stock_minimo']})")