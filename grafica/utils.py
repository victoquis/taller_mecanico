# utils.py
# Funciones auxiliares

def validar_cedula(cedula):
    """Valida que la cédula tenga entre 5 y 10 dígitos"""
    return cedula.isdigit() and 5 <= len(cedula) <= 10

def validar_telefono(telefono):
    """Valida que el teléfono tenga entre 7 y 15 dígitos"""
    return telefono.isdigit() and 7 <= len(telefono) <= 15

def validar_email(email):
    """Validación básica de email"""
    return "@" in email and "." in email

def formatear_moneda(valor):
    """Formatea un número como moneda"""
    return f"${valor:,.2f}"