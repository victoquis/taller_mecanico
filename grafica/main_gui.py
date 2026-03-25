# main_gui.py 
# Ventana principal del sistema con pestañas para cada módulo

import tkinter as tk
from tkinter import ttk, messagebox
import data  # Importamos los datos compartidos

# Importamos los módulos GUI
import clientes_gui
import vehiculos_gui
import ordenes_gui
import mecanicos_gui
import repuestos_gui
import facturacion_gui
import reportes_gui

class TallerMecanicoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Taller Mecánico")
        self.root.geometry("900x600")
        self.root.resizable(True, True)
        
        # Configurar estilo
        self.style = ttk.Style()
        self.style.theme_use('clam')  # Tema más moderno
        
        # Crear PRIMERO la barra de estado (antes de usarla)
        self.barra_estado = ttk.Label(root, text="Sistema listo", relief='sunken', anchor='w')
        self.barra_estado.pack(side='bottom', fill='x')
        
        # Crear el notebook (pestañas) DESPUÉS de la barra de estado
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Crear las pestañas
        self.crear_pestanas()
        
        # Manejar cierre de ventana
        root.protocol("WM_DELETE_WINDOW", self.cerrar_app)
    
    def crear_pestanas(self):
        """Crea todas las pestañas del sistema"""
        
        # Pestaña: Clientes
        self.frame_clientes = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_clientes, text="👥 Clientes")
        clientes_gui.crear_gui(self.frame_clientes, self.actualizar_estado)
        
        # Pestaña: Vehículos
        self.frame_vehiculos = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_vehiculos, text="🚗 Vehículos")
        vehiculos_gui.crear_gui(self.frame_vehiculos, self.actualizar_estado)
        
        # Pestaña: Órdenes
        self.frame_ordenes = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_ordenes, text="📋 Órdenes")
        ordenes_gui.crear_gui(self.frame_ordenes, self.actualizar_estado)
        
        # Pestaña: Mecánicos
        self.frame_mecanicos = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_mecanicos, text="🔧 Mecánicos")
        mecanicos_gui.crear_gui(self.frame_mecanicos, self.actualizar_estado)
        
        # Pestaña: Repuestos
        self.frame_repuestos = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_repuestos, text="⚙️ Repuestos")
        repuestos_gui.crear_gui(self.frame_repuestos, self.actualizar_estado)
        
        # Pestaña: Facturación
        self.frame_facturacion = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_facturacion, text="💰 Facturación")
        facturacion_gui.crear_gui(self.frame_facturacion, self.actualizar_estado)
        
        # Pestaña: Reportes
        self.frame_reportes = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_reportes, text="📊 Reportes")
        reportes_gui.crear_gui(self.frame_reportes, self.actualizar_estado)
    
    def actualizar_estado(self, mensaje):
        """Actualiza la barra de estado"""
        self.barra_estado.config(text=f"  {mensaje}")
    
    def cerrar_app(self):
        """Confirma antes de cerrar"""
        if messagebox.askokcancel("Salir", "¿Está seguro que desea salir?"):
            self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = TallerMecanicoApp(root)
    root.mainloop()