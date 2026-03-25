# facturacion_gui.py
# Interfaz gráfica para la facturación

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import data

class FacturacionGUI:
    def __init__(self, parent, actualizar_estado):
        self.parent = parent
        self.actualizar_estado = actualizar_estado
        self.crear_widgets()
        self.cargar_facturas()
    
    def crear_widgets(self):
        """Crea los widgets para facturación"""
        
        # Frame principal
        main_frame = ttk.Frame(self.parent)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Frame superior: Acciones principales
        frame_acciones = ttk.LabelFrame(main_frame, text="Acciones de Facturación", padding=10)
        frame_acciones.pack(fill='x', pady=(0, 10))
        
        ttk.Button(frame_acciones, text="📄 Generar Factura", command=self.generar_factura, width=20).pack(side='left', padx=5)
        ttk.Button(frame_acciones, text="💰 Calcular Impuestos", command=self.calcular_impuestos, width=20).pack(side='left', padx=5)
        ttk.Button(frame_acciones, text="💳 Registrar Pago", command=self.registrar_pago, width=20).pack(side='left', padx=5)
        ttk.Button(frame_acciones, text="🖨️ Imprimir Factura", command=self.imprimir_factura, width=20).pack(side='left', padx=5)
        
        # Frame central: Detalle de factura seleccionada
        frame_detalle = ttk.LabelFrame(main_frame, text="Detalle de Factura", padding=10)
        frame_detalle.pack(fill='x', pady=(0, 10))
        
        # Campos de detalle (organizados en grid)
        ttk.Label(frame_detalle, text="Número:").grid(row=0, column=0, sticky='e', pady=5)
        self.label_numero = ttk.Label(frame_detalle, text="---", font=('Arial', 10, 'bold'))
        self.label_numero.grid(row=0, column=1, sticky='w', padx=5, pady=5)
        
        ttk.Label(frame_detalle, text="Orden #:").grid(row=0, column=2, sticky='e', pady=5)
        self.label_orden = ttk.Label(frame_detalle, text="---")
        self.label_orden.grid(row=0, column=3, sticky='w', padx=5, pady=5)
        
        ttk.Label(frame_detalle, text="Fecha:").grid(row=1, column=0, sticky='e', pady=5)
        self.label_fecha = ttk.Label(frame_detalle, text="---")
        self.label_fecha.grid(row=1, column=1, sticky='w', padx=5, pady=5)
        
        ttk.Label(frame_detalle, text="Cliente:").grid(row=1, column=2, sticky='e', pady=5)
        self.label_cliente = ttk.Label(frame_detalle, text="---")
        self.label_cliente.grid(row=1, column=3, sticky='w', padx=5, pady=5)
        
        ttk.Label(frame_detalle, text="Subtotal:").grid(row=2, column=0, sticky='e', pady=5)
        self.label_subtotal = ttk.Label(frame_detalle, text="$0.00", font=('Arial', 10))
        self.label_subtotal.grid(row=2, column=1, sticky='w', padx=5, pady=5)
        
        ttk.Label(frame_detalle, text="Impuestos:").grid(row=2, column=2, sticky='e', pady=5)
        self.label_impuestos = ttk.Label(frame_detalle, text="$0.00", font=('Arial', 10))
        self.label_impuestos.grid(row=2, column=3, sticky='w', padx=5, pady=5)
        
        ttk.Label(frame_detalle, text="TOTAL:").grid(row=3, column=0, sticky='e', pady=5)
        self.label_total = ttk.Label(frame_detalle, text="$0.00", font=('Arial', 12, 'bold'), foreground='green')
        self.label_total.grid(row=3, column=1, sticky='w', padx=5, pady=5)
        
        ttk.Label(frame_detalle, text="Método Pago:").grid(row=3, column=2, sticky='e', pady=5)
        self.label_pago = ttk.Label(frame_detalle, text="---")
        self.label_pago.grid(row=3, column=3, sticky='w', padx=5, pady=5)
        
        # Frame para lista de órdenes completadas
        frame_ordenes = ttk.LabelFrame(main_frame, text="Órdenes Completadas para Facturar", padding=5)
        frame_ordenes.pack(fill='both', expand=True, pady=5)
        
        # Treeview para órdenes completadas
        columnas_ord = ('id', 'cliente', 'vehiculo', 'fecha', 'total')
        self.tree_ordenes = ttk.Treeview(frame_ordenes, columns=columnas_ord, show='headings', height=5)
        
        self.tree_ordenes.heading('id', text='ID')
        self.tree_ordenes.heading('cliente', text='Cliente')
        self.tree_ordenes.heading('vehiculo', text='Vehículo')
        self.tree_ordenes.heading('fecha', text='Fecha')
        self.tree_ordenes.heading('total', text='Total')
        
        self.tree_ordenes.column('id', width=40)
        self.tree_ordenes.column('cliente', width=100)
        self.tree_ordenes.column('vehiculo', width=80)
        self.tree_ordenes.column('fecha', width=120)
        self.tree_ordenes.column('total', width=80)
        
        scrollbar_ord = ttk.Scrollbar(frame_ordenes, orient='vertical', command=self.tree_ordenes.yview)
        self.tree_ordenes.configure(yscrollcommand=scrollbar_ord.set)
        
        self.tree_ordenes.pack(side='left', fill='both', expand=True)
        scrollbar_ord.pack(side='right', fill='y')
        
        # Frame para lista de facturas
        frame_facturas = ttk.LabelFrame(main_frame, text="Facturas Generadas", padding=5)
        frame_facturas.pack(fill='both', expand=True, pady=5)
        
        # Treeview para facturas
        columnas_fac = ('numero', 'orden', 'fecha', 'cliente', 'subtotal', 'impuestos', 'total', 'pago')
        self.tree_facturas = ttk.Treeview(frame_facturas, columns=columnas_fac, show='headings', height=8)
        
        self.tree_facturas.heading('numero', text='N°')
        self.tree_facturas.heading('orden', text='Orden')
        self.tree_facturas.heading('fecha', text='Fecha')
        self.tree_facturas.heading('cliente', text='Cliente')
        self.tree_facturas.heading('subtotal', text='Subtotal')
        self.tree_facturas.heading('impuestos', text='Impuestos')
        self.tree_facturas.heading('total', text='Total')
        self.tree_facturas.heading('pago', text='Método Pago')
        
        self.tree_facturas.column('numero', width=40)
        self.tree_facturas.column('orden', width=50)
        self.tree_facturas.column('fecha', width=120)
        self.tree_facturas.column('cliente', width=80)
        self.tree_facturas.column('subtotal', width=70)
        self.tree_facturas.column('impuestos', width=70)
        self.tree_facturas.column('total', width=70)
        self.tree_facturas.column('pago', width=100)
        
        scrollbar_fac = ttk.Scrollbar(frame_facturas, orient='vertical', command=self.tree_facturas.yview)
        self.tree_facturas.configure(yscrollcommand=scrollbar_fac.set)
        
        self.tree_facturas.pack(side='left', fill='both', expand=True)
        scrollbar_fac.pack(side='right', fill='y')
        
        # Bind selección de facturas
        self.tree_facturas.bind('<<TreeviewSelect>>', self.on_factura_select)
        
        # Cargar órdenes completadas
        self.cargar_ordenes_completadas()
    
    def cargar_ordenes_completadas(self):
        """Carga las órdenes completadas no facturadas"""
        # Limpiar tree
        for item in self.tree_ordenes.get_children():
            self.tree_ordenes.delete(item)
        
        # Obtener IDs de órdenes ya facturadas
        facturadas = [f['id_orden'] for f in data.facturas]
        
        # Cargar órdenes completadas no facturadas
        for o in data.ordenes:
            if o['estado'] == 'Completada' and o['id'] not in facturadas:
                self.tree_ordenes.insert('', 'end', values=(
                    o['id'],
                    o['cliente_cedula'],
                    o['vehiculo_placa'],
                    o['fecha'],
                    f"${o['total']:.2f}"
                ))
    
    def cargar_facturas(self):
        """Carga todas las facturas en el treeview"""
        # Limpiar tree
        for item in self.tree_facturas.get_children():
            self.tree_facturas.delete(item)
        
        # Cargar facturas
        for f in data.facturas:
            self.tree_facturas.insert('', 'end', values=(
                f['numero'],
                f['id_orden'],
                f['fecha'],
                f['cliente'],
                f"${f['subtotal']:.2f}",
                f"${f['impuestos']:.2f}",
                f"${f['total']:.2f}",
                f['metodo_pago'] or 'Pendiente'
            ))
        
        # Calcular total de ingresos
        total_ingresos = sum(f['total'] for f in data.facturas)
        self.actualizar_estado(f"Total facturas: {len(data.facturas)} - Ingresos: ${total_ingresos:.2f}")
    
    def generar_factura(self):
        """Genera una factura a partir de una orden seleccionada"""
        seleccion = self.tree_ordenes.selection()
        if not seleccion:
            messagebox.showerror("Error", "Seleccione una orden completada")
            return
        
        item = self.tree_ordenes.item(seleccion[0])
        id_orden = item['values'][0]
        
        # Buscar la orden
        orden_encontrada = None
        for o in data.ordenes:
            if o['id'] == id_orden:
                orden_encontrada = o
                break
        
        if not orden_encontrada:
            messagebox.showerror("Error", "Orden no encontrada")
            return
        
        # Crear factura
        factura = {
            'numero': len(data.facturas) + 1,
            'id_orden': id_orden,
            'fecha': datetime.now().strftime("%Y-%m-%d %H:%M"),
            'subtotal': orden_encontrada['total'],
            'impuestos': 0,
            'total': orden_encontrada['total'],
            'metodo_pago': None,
            'cliente': orden_encontrada['cliente_cedula'],
            'vehiculo': orden_encontrada['vehiculo_placa']
        }
        
        data.facturas.append(factura)
        
        # Actualizar estado de la orden
        for o in data.ordenes:
            if o['id'] == id_orden:
                o['estado'] = 'Facturada'
                break
        
        self.cargar_ordenes_completadas()
        self.cargar_facturas()
        messagebox.showinfo("Éxito", f"Factura #{factura['numero']} generada")
    
    def calcular_impuestos(self):
        """Calcula impuestos para una factura (19% IVA)"""
        seleccion = self.tree_facturas.selection()
        if not seleccion:
            messagebox.showerror("Error", "Seleccione una factura")
            return
        
        item = self.tree_facturas.item(seleccion[0])
        num_factura = item['values'][0]
        
        for f in data.facturas:
            if f['numero'] == num_factura:
                if f['impuestos'] > 0:
                    messagebox.showinfo("Info", "Los impuestos ya fueron calculados")
                    return
                
                iva = f['subtotal'] * 0.19
                f['impuestos'] = iva
                f['total'] = f['subtotal'] + iva
                
                self.cargar_facturas()
                self.mostrar_detalle_factura(f)
                messagebox.showinfo("Éxito", f"Impuestos calculados: ${iva:.2f}")
                return
        
        messagebox.showerror("Error", "Factura no encontrada")
    
    def registrar_pago(self):
        """Registra el método de pago de una factura"""
        seleccion = self.tree_facturas.selection()
        if not seleccion:
            messagebox.showerror("Error", "Seleccione una factura")
            return
        
        item = self.tree_facturas.item(seleccion[0])
        num_factura = item['values'][0]
        
        # Crear ventana de método de pago
        ventana = tk.Toplevel(self.parent)
        ventana.title("Registrar Método de Pago")
        ventana.geometry("300x200")
        ventana.transient(self.parent)
        ventana.grab_set()
        
        ttk.Label(ventana, text="Seleccione método de pago:", font=('Arial', 10, 'bold')).pack(pady=10)
        
        metodos = ['Efectivo', 'Tarjeta de Crédito', 'Tarjeta de Débito', 'Transferencia', 'Cheque']
        
        metodo_var = tk.StringVar()
        
        for m in metodos:
            ttk.Radiobutton(ventana, text=m, variable=metodo_var, value=m).pack(anchor='w', padx=20, pady=2)
        
        def guardar():
            metodo = metodo_var.get()
            if not metodo:
                messagebox.showerror("Error", "Seleccione un método de pago")
                return
            
            for f in data.facturas:
                if f['numero'] == num_factura:
                    f['metodo_pago'] = metodo
                    break
            
            self.cargar_facturas()
            ventana.destroy()
            messagebox.showinfo("Éxito", f"Método de pago registrado: {metodo}")
        
        ttk.Button(ventana, text="Guardar", command=guardar).pack(pady=10)
    
    def imprimir_factura(self):
        """Muestra el detalle completo de una factura en ventana aparte"""
        seleccion = self.tree_facturas.selection()
        if not seleccion:
            messagebox.showerror("Error", "Seleccione una factura")
            return
        
        item = self.tree_facturas.item(seleccion[0])
        num_factura = item['values'][0]
        
        # Buscar factura
        factura = None
        for f in data.facturas:
            if f['numero'] == num_factura:
                factura = f
                break
        
        if not factura:
            messagebox.showerror("Error", "Factura no encontrada")
            return
        
        # Buscar orden para obtener detalles
        orden = None
        for o in data.ordenes:
            if o['id'] == factura['id_orden']:
                orden = o
                break
        
        # Crear ventana de impresión
        ventana = tk.Toplevel(self.parent)
        ventana.title(f"Factura #{factura['numero']}")
        ventana.geometry("500x600")
        ventana.transient(self.parent)
        
        # Frame para el contenido
        frame = ttk.Frame(ventana, padding=20)
        frame.pack(fill='both', expand=True)
        
        # Título
        ttk.Label(frame, text="TALLER MECÁNICO", font=('Arial', 16, 'bold')).pack()
        ttk.Label(frame, text="NIT: 123.456.789-0", font=('Arial', 10)).pack()
        ttk.Label(frame, text="FACTURA DE VENTA", font=('Arial', 14, 'bold')).pack(pady=10)
        
        # Línea separadora
        ttk.Separator(frame, orient='horizontal').pack(fill='x', pady=10)
        
        # Datos de la factura
        info_frame = ttk.Frame(frame)
        info_frame.pack(fill='x')
        
        ttk.Label(info_frame, text=f"Número: {factura['numero']}", font=('Arial', 10)).grid(row=0, column=0, sticky='w')
        ttk.Label(info_frame, text=f"Fecha: {factura['fecha']}", font=('Arial', 10)).grid(row=0, column=1, sticky='w', padx=20)
        
        ttk.Label(info_frame, text=f"Cliente: {factura['cliente']}", font=('Arial', 10)).grid(row=1, column=0, sticky='w')
        ttk.Label(info_frame, text=f"Vehículo: {factura['vehiculo']}", font=('Arial', 10)).grid(row=1, column=1, sticky='w', padx=20)
        
        ttk.Separator(frame, orient='horizontal').pack(fill='x', pady=10)
        
        # Detalle de servicios
        if orden and orden['servicios']:
            ttk.Label(frame, text="SERVICIOS:", font=('Arial', 10, 'bold')).pack(anchor='w')
            for s in orden['servicios']:
                ttk.Label(frame, text=f"  • {s['nombre']}: ${s['precio']:.2f}").pack(anchor='w')
        
        # Detalle de repuestos
        if orden and orden['repuestos']:
            ttk.Label(frame, text="\nREPUESTOS:", font=('Arial', 10, 'bold')).pack(anchor='w')
            for r in orden['repuestos']:
                subtotal = r['cantidad'] * r['precio_unitario']
                ttk.Label(frame, text=f"  • {r['nombre']} x{r['cantidad']} @ ${r['precio_unitario']:.2f} = ${subtotal:.2f}").pack(anchor='w')
        
        ttk.Separator(frame, orient='horizontal').pack(fill='x', pady=10)
        
        # Totales
        total_frame = ttk.Frame(frame)
        total_frame.pack(fill='x')
        
        ttk.Label(total_frame, text="Subtotal:", font=('Arial', 10)).pack(side='left')
        ttk.Label(total_frame, text=f"${factura['subtotal']:.2f}", font=('Arial', 10)).pack(side='right')
        
        ttk.Label(total_frame, text="Impuestos (19%):", font=('Arial', 10)).pack(side='left', pady=5)
        ttk.Label(total_frame, text=f"${factura['impuestos']:.2f}", font=('Arial', 10)).pack(side='right', pady=5)
        
        ttk.Label(total_frame, text="TOTAL:", font=('Arial', 12, 'bold')).pack(side='left', pady=5)
        ttk.Label(total_frame, text=f"${factura['total']:.2f}", font=('Arial', 12, 'bold'), foreground='green').pack(side='right', pady=5)
        
        ttk.Separator(frame, orient='horizontal').pack(fill='x', pady=10)
        
        # Método de pago
        ttk.Label(frame, text=f"Método de pago: {factura['metodo_pago'] or 'Pendiente'}", font=('Arial', 10, 'italic')).pack()
        
        # Botón de cerrar
        ttk.Button(frame, text="Cerrar", command=ventana.destroy).pack(pady=10)
    
    def on_factura_select(self, event):
        """Muestra detalle de la factura seleccionada"""
        seleccion = self.tree_facturas.selection()
        if seleccion:
            item = self.tree_facturas.item(seleccion[0])
            valores = item['values']
            
            # Buscar factura completa
            for f in data.facturas:
                if f['numero'] == valores[0]:
                    self.mostrar_detalle_factura(f)
                    break
    
    def mostrar_detalle_factura(self, factura):
        """Muestra el detalle de una factura en los labels"""
        self.label_numero.config(text=str(factura['numero']))
        self.label_orden.config(text=str(factura['id_orden']))
        self.label_fecha.config(text=factura['fecha'])
        self.label_cliente.config(text=factura['cliente'])
        self.label_subtotal.config(text=f"${factura['subtotal']:.2f}")
        self.label_impuestos.config(text=f"${factura['impuestos']:.2f}")
        self.label_total.config(text=f"${factura['total']:.2f}")
        self.label_pago.config(text=factura['metodo_pago'] or 'Pendiente')

def crear_gui(parent, actualizar_estado):
    """Función principal para crear la GUI de facturación"""
    return FacturacionGUI(parent, actualizar_estado)