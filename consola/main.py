# main.py
# Punto de entrada del programa. Muestra el menú principal y redirige a cada módulo.

import clientes
import vehiculos
import ordenes
import mecanicos
import repuestos
import facturacion
import reportes
import data  # Importamos los datos compartidos

def mostrar_menu():
    """Muestra las opciones principales del sistema"""
    print("\n===== TALLER MECÁNICO =====")
    print("1. Gestión de Clientes")
    print("2. Gestión de Vehículos")
    print("3. Gestión de Órdenes de Servicio")
    print("4. Gestión de Mecánicos")
    print("5. Gestión de Repuestos")
    print("6. Facturación")
    print("7. Reportes")
    print("8. Salir")

def ejecutar():
    """Bucle principal del programa"""
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            clientes.menu_clientes()
        elif opcion == "2":
            vehiculos.menu_vehiculos()
        elif opcion == "3":
            ordenes.menu_ordenes()
        elif opcion == "4":
            mecanicos.menu_mecanicos()
        elif opcion == "5":
            repuestos.menu_repuestos()
        elif opcion == "6":
            facturacion.menu_facturacion()
        elif opcion == "7":
            reportes.menu_reportes()
        elif opcion == "8":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente de nuevo.")

# Iniciamos el programa
if __name__ == "__main__":
    ejecutar()