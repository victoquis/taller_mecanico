# data.py
# Datos compartidos (simula base de datos)

# Listas para almacenar datos
clientes = []
vehiculos = []
ordenes = []
mecanicos = []
repuestos = []
facturas = []

# Puedes agregar datos de ejemplo para probar
if __name__ == "__main__":
    # Agregar un cliente de ejemplo
    clientes.append({
        'cedula': '12345678',
        'nombre': 'Juan Pérez',
        'telefono': '3001234567',
        'email': 'juan@email.com'
    })
    
    # Agregar un mecánico de ejemplo
    mecanicos.append({
        'id': 1,
        'nombre': 'Carlos Gómez',
        'especialidad': 'Motores',
        'telefono': '3107654321',
        'email': 'carlos@taller.com',
        'disponible': True
    })
    
    print("Datos de ejemplo cargados")