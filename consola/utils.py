# utils.py
# Funciones auxiliares para validaciones, formatos, etc.

def validar_cedula(cedula):
    """Validación básica de cédula (solo números y longitud entre 5 y 10 caracteres)"""
    return cedula.isdigit() and 5 <= len(cedula) <= 10

def validar_telefono(telefono):
    """Validación básica de teléfono (solo números y longitud entre 7 y 15 caracteres)"""
    return telefono.isdigit() and 7 <= len(telefono) <= 15

def validar_email(email):
    """Validación muy básica de email"""
    return "@" in email and "." in email

def formatear_moneda(valor):
    """Formatea un número como moneda"""
    return f"${valor:,.2f}"