# reportes_gui.py
# Interfaz gráfica para generar reportes

import tkinter as tk
from tkinter import ttk, messagebox
import data
from collections import Counter

class ReportesGUI:
    def __init__(self, parent, actualizar_estado):
        self.parent = parent
        self.actualizar_estado = actualizar_estado
        self.crear_widgets()
    
    def crear_widgets(self):
        """Crea los widgets para reportes"""
        
        # Frame principal
        main_frame = ttk.Frame(self.parent)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Frame de botones de reportes
        frame_botones = ttk.LabelFrame(main_frame, text="Seleccionar Reporte", padding=10)
        frame_botones.pack(fill='x', pady=(0, 10))
        
        ttk.Button(frame_botones, text="📊 Ingresos", command=self.reporte_ingresos, width=20).pack(side='left', padx=5)
        ttk.Button(frame_botones, text="🔧 Servicios", command=self.reporte_servicios, width=20).pack(side='left', padx=5)
        ttk.Button(frame_botones, text="👨‍🔧 Mecánicos", command=self.reporte_mecanicos, width=20).pack(side='left', padx=5)
        ttk.Button(frame_botones, text="⚙️ Repuestos", command=self.reporte_repuestos, width=20).pack(side='left', padx=5)
        
        # Frame para mostrar resultados
        frame_resultados = ttk.LabelFrame(main_frame, text="Resultados", padding=10)
        frame_resultados.pack(fill='both', expand=True)
        
        # Área de texto para resultados
        self.text_resultados = tk.Text(frame_resultados, wrap='word', height=20)
        self.text_resultados.pack(side='left', fill='both', expand=True)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_resultados, orient='vertical', command=self.text_resultados.yview)
        scrollbar.pack(side='right', fill='y')
        self.text_resultados.configure(yscrollcommand=scrollbar.set)
        
        # Configurar fuente
        self.text_resultados.configure(font=('Courier', 10))
    
    def reporte_ingresos(self):
        """Muestra reporte de ingresos"""
        self.text_resultados.delete(1.0, tk.END)
        
        total = sum(f['total'] for f in data.facturas)
        
        self.text_resultados.insert(tk.END, "="*50 + "\n")
        self.text_resultados.insert(tk.END, "     REPORTE DE INGRESOS\n")
        self.text_resultados.insert(tk.END, "="*50 + "\n\n")
        
        if not data.facturas:
            self.text_resultados.insert(tk.END, "No hay facturas registradas.\n")
            return
        
        for f in data.facturas:
            self.text_resultados.insert(tk.END, f"Factura #{f['numero']}: ${f['total']:,.2f}\n")
        
        self.text_resultados.insert(tk.END, "-"*50 + "\n")
        self.text_resultados.insert(tk.END, f"TOTAL INGRESOS: ${total:,.2f}\n")
        
        self.actualizar_estado("Reporte de ingresos generado")
    
    def reporte_servicios(self):
        """Muestra servicios más solicitados"""
        self.text_resultados.delete(1.0, tk.END)
        
        servicios = []
        for o in data.ordenes:
            for s in o['servicios']:
                servicios.append(s['nombre'])
        
        self.text_resultados.insert(tk.END, "="*50 + "\n")
        self.text_resultados.insert(tk.END, "  SERVICIOS MÁS SOLICITADOS\n")
        self.text_resultados.insert(tk.END, "="*50 + "\n\n")
        
        if not servicios:
            self.text_resultados.insert(tk.END, "No hay servicios registrados.\n")
            return
        
        contador = Counter(servicios)
        for servicio, cantidad in contador.most_common():
            self.text_resultados.insert(tk.END, f"{servicio:<30} {cantidad:>3} veces\n")
        
        self.actualizar_estado("Reporte de servicios generado")
    
    def reporte_mecanicos(self):
        """Muestra mecánicos productivos"""
        self.text_resultados.delete(1.0, tk.END)
        
        conteo = {}
        for o in data.ordenes:
            if o['mecanico_asignado']:
                mecanico = o['mecanico_asignado']
                conteo[mecanico] = conteo.get(mecanico, 0) + 1
        
        self.text_resultados.insert(tk.END, "="*50 + "\n")
        self.text_resultados.insert(tk.END, "    MECÁNICOS PRODUCTIVOS\n")
        self.text_resultados.insert(tk.END, "="*50 + "\n\n")
        
        if not conteo:
            self.text_resultados.insert(tk.END, "No hay órdenes asignadas a mecánicos.\n")
            return
        
        for mecanico, cantidad in sorted(conteo.items(), key=lambda x: x[1], reverse=True):
            self.text_resultados.insert(tk.END, f"{mecanico:<30} {cantidad:>3} órdenes\n")
        
        self.actualizar_estado("Reporte de mecánicos generado")
    
    def reporte_repuestos(self):
        """Muestra repuestos más usados"""
        self.text_resultados.delete(1.0, tk.END)
        
        repuestos = []
        for o in data.ordenes:
            for r in o['repuestos']:
                repuestos.append(r['nombre'])
        
        self.text_resultados.insert(tk.END, "="*50 + "\n")
        self.text_resultados.insert(tk.END, "     REPUESTOS MÁS USADOS\n")
        self.text_resultados.insert(tk.END, "="*50 + "\n\n")
        
        if not repuestos:
            self.text_resultados.insert(tk.END, "No hay repuestos usados.\n")
            return
        
        contador = Counter(repuestos)
        for repuesto, cantidad in contador.most_common():
            self.text_resultados.insert(tk.END, f"{repuesto:<30} {cantidad:>3} veces\n")
        
        self.actualizar_estado("Reporte de repuestos generado")

def crear_gui(parent, actualizar_estado):
    return ReportesGUI(parent, actualizar_estado)