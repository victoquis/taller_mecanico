# ordenes_gui.py
# Interfaz gráfica para la gestión de órdenes de servicio

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import data

class OrdenesGUI:
    def __init__(self, parent, actualizar_estado):
        self.parent = parent
        self.actualizar_estado = actualizar_estado
        self.crear_widgets()
        self.cargar_ordenes()
    
    def crear_widgets(self):
        """Crea los widgets para gestión de órdenes"""
        
        # Frame principal
        main_frame = ttk.Frame(self.parent)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Frame superior: Formulario y botones
        frame_superior = ttk.Frame(main_frame)
        frame_superior.pack(fill='x', pady=(0, 10))
        
        # Frame izquierdo: Datos básicos de la orden
        frame_datos = ttk.LabelFrame(frame_superior, text="Datos de la Orden", padding=10)
        frame_datos.pack(side='left', fill='both', expand=True, padx=(0, 5))
        
        # Campos del formulario (organizados en grid)
        ttk.Label(frame_datos, text="ID Orden:").grid(row=0, column=0, sticky='e', pady=5)
        self.label_id = ttk.Label(frame_datos, text="(Nuevo)", font=('Arial', 10, 'bold'))
        self.label_id.grid(row=0, column=1, sticky='w', padx=5, pady=5)
        
        ttk.Label(frame_datos, text="Cédula Cliente:").grid(row=1, column=0, sticky='e', pady=5)
        self.entry_cedula = ttk.Entry(frame_datos, width=20)
        self.entry_cedula.grid(row=1, column=1, padx=5, pady=5)
        ttk.Button(frame_datos, text="✓", command=self.verificar_cliente, width=3).grid(row=1, column=2)
        
        ttk.Label(frame_datos, text="Placa Vehículo:").grid(row=2, column=0, sticky='e', pady=5)
        self.entry_placa = ttk.Entry(frame_datos, width=20)
        self.entry_placa.grid(row=2, column=1, padx=5, pady=5)
        ttk.Button(frame_datos, text="✓", command=self.verificar_vehiculo, width=3).grid(row=2, column=2)
        
        ttk.Label(frame_datos, text="Fecha:").grid(row=3, column=0, sticky='e', pady=5)
        self.label_fecha = ttk.Label(frame_datos, text=datetime.now().strftime("%Y-%m-%d %H:%M"))
        self.label_fecha.grid(row=3, column=1, sticky='w', padx=5, pady=5)
        
        ttk.Label(frame_datos, text="Estado:").grid(row=4, column=0, sticky='e', pady=5)
        self.combo_estado = ttk.Combobox(frame_datos, values=['Pendiente', 'En progreso', 'Completada', 'Facturada'], width=17)
        self.combo_estado.grid(row=4, column=1, padx=5, pady=5)
        self.combo_estado.set('Pendiente')
        
        # Frame derecho: Diagnóstico
        frame_diagnostico = ttk.LabelFrame(frame_superior, text="Diagnóstico", padding=10)
        frame_diagnostico.pack(side='right', fill='both', expand=True, padx=(5, 0))
        
        self.text_diagnostico = tk.Text(frame_diagnostico, height=5, width=40)
        self.text_diagnostico.pack(fill='both', expand=True)
        
        # Frame de botones principales
        frame_botones = ttk.Frame(main_frame)
        frame_botones.pack(fill='x', pady=5)
        
        ttk.Button(frame_botones, text="📋 Nueva Orden", command=self.nueva_orden).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="💾 Guardar Orden", command=self.guardar_orden).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="🔧 Asignar Mecánico", command=self.asignar_mecanico).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="📝 Agregar Servicios", command=self.agregar_servicios).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="⚙️ Agregar Repuestos", command=self.agregar_repuestos).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="💰 Calcular Total", command=self.calcular_total).pack(side='left', padx=2)
        
        # Frame para mostrar servicios y repuestos
        frame_detalle = ttk.Frame(main_frame)
        frame_detalle.pack(fill='both', expand=True, pady=5)
        
        # Frame izquierdo: Servicios
        frame_servicios = ttk.LabelFrame(frame_detalle, text="Servicios Agregados", padding=5)
        frame_servicios.pack(side='left', fill='both', expand=True, padx=(0, 5))
        
        # Treeview para servicios
        columnas_serv = ('servicio', 'precio')
        self.tree_servicios = ttk.Treeview(frame_servicios, columns=columnas_serv, show='headings', height=6)
        self.tree_servicios.heading('servicio', text='Servicio')
        self.tree_servicios.heading('precio', text='Precio')
        self.tree_servicios.column('servicio', width=150)
        self.tree_servicios.column('precio', width=80)
        self.tree_servicios.pack(fill='both', expand=True)
        
        # Frame derecho: Repuestos
        frame_repuestos = ttk.LabelFrame(frame_detalle, text="Repuestos Usados", padding=5)
        frame_repuestos.pack(side='right', fill='both', expand=True, padx=(5, 0))
        
        # Treeview para repuestos
        columnas_rep = ('repuesto', 'cantidad', 'precio_unit', 'subtotal')
        self.tree_repuestos = ttk.Treeview(frame_repuestos, columns=columnas_rep, show='headings', height=6)
        self.tree_repuestos.heading('repuesto', text='Repuesto')
        self.tree_repuestos.heading('cantidad', text='Cant')
        self.tree_repuestos.heading('precio_unit', text='P.Unit')
        self.tree_repuestos.heading('subtotal', text='Subtotal')
        self.tree_repuestos.column('repuesto', width=120)
        self.tree_repuestos.column('cantidad', width=50)
        self.tree_repuestos.column('precio_unit', width=70)
        self.tree_repuestos.column('subtotal', width=80)
        self.tree_repuestos.pack(fill='both', expand=True)
        
        # Frame inferior: Lista de órdenes
        frame_lista = ttk.LabelFrame(main_frame, text="Órdenes de Servicio", padding=5)
        frame_lista.pack(fill='both', expand=True, pady=5)
        
        # Treeview para órdenes
        columnas = ('id', 'cliente', 'vehiculo', 'fecha', 'estado', 'mecanico', 'total')
        self.tree_ordenes = ttk.Treeview(frame_lista, columns=columnas, show='headings', height=8)
        
        self.tree_ordenes.heading('id', text='ID')
        self.tree_ordenes.heading('cliente', text='Cliente')
        self.tree_ordenes.heading('vehiculo', text='Vehículo')
        self.tree_ordenes.heading('fecha', text='Fecha')
        self.tree_ordenes.heading('estado', text='Estado')
        self.tree_ordenes.heading('mecanico', text='Mecánico')
        self.tree_ordenes.heading('total', text='Total')
        
        self.tree_ordenes.column('id', width=40)
        self.tree_ordenes.column('cliente', width=80)
        self.tree_ordenes.column('vehiculo', width=70)
        self.tree_ordenes.column('fecha', width=120)
        self.tree_ordenes.column('estado', width=80)
        self.tree_ordenes.column('mecanico', width=100)
        self.tree_ordenes.column('total', width=80)
        
        scrollbar = ttk.Scrollbar(frame_lista, orient='vertical', command=self.tree_ordenes.yview)
        self.tree_ordenes.configure(yscrollcommand=scrollbar.set)
        
        self.tree_ordenes.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Bind selección
        self.tree_ordenes.bind('<<TreeviewSelect>>', self.on_orden_select)
        
        # Variable para almacenar la orden actual
        self.orden_actual = None
        self.servicios_temp = []
        self.repuestos_temp = []
    
    def cargar_ordenes(self):
        """Carga todas las órdenes en el treeview"""
        for item in self.tree_ordenes.get_children():
            self.tree_ordenes.delete(item)
        
        for o in data.ordenes:
            self.tree_ordenes.insert('', 'end', values=(
                o['id'],
                o['cliente_cedula'],
                o['vehiculo_placa'],
                o['fecha'],
                o['estado'],
                o['mecanico_asignado'] or 'Sin asignar',
                f"${o['total']:.2f}"
            ))
        
        self.actualizar_estado(f"Total de órdenes: {len(data.ordenes)}")
    
    def nueva_orden(self):
        """Limpia el formulario para nueva orden"""
        self.orden_actual = None
        self.label_id.config(text="(Nuevo)")
        self.entry_cedula.delete(0, tk.END)
        self.entry_placa.delete(0, tk.END)
        self.label_fecha.config(text=datetime.now().strftime("%Y-%m-%d %H:%M"))
        self.combo_estado.set('Pendiente')
        self.text_diagnostico.delete(1.0, tk.END)
        
        # Limpiar servicios y repuestos temporales
        self.servicios_temp = []
        self.repuestos_temp = []
        self.actualizar_tablas_detalle()
    
    def guardar_orden(self):
        """Guarda una orden nueva o actualiza existente"""
        cedula = self.entry_cedula.get().strip()
        placa = self.entry_placa.get().strip().upper()
        diagnostico = self.text_diagnostico.get(1.0, tk.END).strip()
        estado = self.combo_estado.get()
        
        if not cedula or not placa:
            messagebox.showerror("Error", "La cédula del cliente y la placa son obligatorias")
            return
        
        # Verificar que cliente existe
        cliente_existe = False
        for c in data.clientes:
            if c['cedula'] == cedula:
                cliente_existe = True
                break
        
        if not cliente_existe:
            messagebox.showerror("Error", "No existe cliente con esa cédula")
            return
        
        # Verificar que vehículo existe
        vehiculo_existe = False
        for v in data.vehiculos:
            if v['placa'] == placa:
                vehiculo_existe = True
                break
        
        if not vehiculo_existe:
            messagebox.showerror("Error", "No existe vehículo con esa placa")
            return
        
        if self.orden_actual:
            # Actualizar orden existente
            for o in data.ordenes:
                if o['id'] == self.orden_actual['id']:
                    o['diagnostico'] = diagnostico
                    o['estado'] = estado
                    o['servicios'] = self.servicios_temp
                    o['repuestos'] = self.repuestos_temp
                    # Recalcular total
                    total_servicios = sum(s['precio'] for s in self.servicios_temp)
                    total_repuestos = sum(r['cantidad'] * r['precio_unitario'] for r in self.repuestos_temp)
                    o['total'] = total_servicios + total_repuestos
                    break
            messagebox.showinfo("Éxito", "Orden actualizada correctamente")
        else:
            # Crear nueva orden
            id_orden = len(data.ordenes) + 1
            
            orden = {
                'id': id_orden,
                'cliente_cedula': cedula,
                'vehiculo_placa': placa,
                'fecha': datetime.now().strftime("%Y-%m-%d %H:%M"),
                'estado': estado,
                'diagnostico': diagnostico,
                'mecanico_asignado': None,
                'servicios': self.servicios_temp,
                'repuestos': self.repuestos_temp,
                'total': 0
            }
            
            # Calcular total
            total_servicios = sum(s['precio'] for s in self.servicios_temp)
            total_repuestos = sum(r['cantidad'] * r['precio_unitario'] for r in self.repuestos_temp)
            orden['total'] = total_servicios + total_repuestos
            
            data.ordenes.append(orden)
            messagebox.showinfo("Éxito", f"Orden #{id_orden} creada correctamente")
        
        self.cargar_ordenes()
        self.nueva_orden()
    
    def verificar_cliente(self):
        """Verifica si existe un cliente con la cédula ingresada"""
        cedula = self.entry_cedula.get().strip()
        if not cedula:
            messagebox.showerror("Error", "Ingrese una cédula")
            return
        
        for c in data.clientes:
            if c['cedula'] == cedula:
                messagebox.showinfo("Cliente encontrado", f"Cliente: {c['nombre']}")
                return
        
        messagebox.showerror("Error", "Cliente no encontrado")
    
    def verificar_vehiculo(self):
        """Verifica si existe un vehículo con la placa ingresada"""
        placa = self.entry_placa.get().strip().upper()
        if not placa:
            messagebox.showerror("Error", "Ingrese una placa")
            return
        
        for v in data.vehiculos:
            if v['placa'] == placa:
                messagebox.showinfo("Vehículo encontrado", f"Vehículo: {v['marca']} {v['modelo']} {v['año']}")
                return
        
        messagebox.showerror("Error", "Vehículo no encontrado")
    
    def asignar_mecanico(self):
        """Abre ventana para asignar mecánico a la orden"""
        if not self.orden_actual:
            messagebox.showerror("Error", "Seleccione una orden primero")
            return
        
        # Crear ventana emergente
        ventana = tk.Toplevel(self.parent)
        ventana.title("Asignar Mecánico")
        ventana.geometry("300x400")
        ventana.transient(self.parent)
        ventana.grab_set()
        
        ttk.Label(ventana, text="Seleccione un mecánico:", font=('Arial', 10, 'bold')).pack(pady=10)
        
        # Lista de mecánicos
        frame_lista = ttk.Frame(ventana)
        frame_lista.pack(fill='both', expand=True, padx=10)
        
        # Treeview para mecánicos
        columnas = ('id', 'nombre', 'disponible')
        tree = ttk.Treeview(frame_lista, columns=columnas, show='headings', height=10)
        tree.heading('id', text='ID')
        tree.heading('nombre', text='Nombre')
        tree.heading('disponible', text='Estado')
        
        tree.column('id', width=40)
        tree.column('nombre', width=150)
        tree.column('disponible', width=70)
        
        scrollbar = ttk.Scrollbar(frame_lista, orient='vertical', command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Cargar mecánicos
        for m in data.mecanicos:
            estado = "Disponible" if m['disponible'] else "Ocupado"
            tree.insert('', 'end', values=(m['id'], m['nombre'], estado))
        
        def asignar():
            seleccion = tree.selection()
            if not seleccion:
                messagebox.showerror("Error", "Seleccione un mecánico")
                return
            
            item = tree.item(seleccion[0])
            id_mecanico = item['values'][0]
            nombre_mecanico = item['values'][1]
            estado = item['values'][2]
            
            if estado != "Disponible":
                messagebox.showerror("Error", "El mecánico no está disponible")
                return
            
            # Asignar mecánico a la orden
            for o in data.ordenes:
                if o['id'] == self.orden_actual['id']:
                    o['mecanico_asignado'] = nombre_mecanico
                    # Marcar mecánico como ocupado
                    for m in data.mecanicos:
                        if m['id'] == id_mecanico:
                            m['disponible'] = False
                            break
                    break
            
            self.orden_actual['mecanico_asignado'] = nombre_mecanico
            self.cargar_ordenes()
            ventana.destroy()
            messagebox.showinfo("Éxito", f"Mecánico {nombre_mecanico} asignado")
        
        ttk.Button(ventana, text="Asignar", command=asignar).pack(pady=10)
    
    def agregar_servicios(self):
        """Abre ventana para agregar servicios a la orden"""
        if not self.orden_actual and not self.label_id.cget("text") == "(Nuevo)":
            messagebox.showerror("Error", "Debe guardar la orden primero o crear una nueva")
            return
        
        ventana = tk.Toplevel(self.parent)
        ventana.title("Agregar Servicio")
        ventana.geometry("350x200")
        ventana.transient(self.parent)
        ventana.grab_set()
        
        ttk.Label(ventana, text="Nombre del servicio:").pack(pady=5)
        entry_servicio = ttk.Entry(ventana, width=30)
        entry_servicio.pack(pady=5)
        
        ttk.Label(ventana, text="Precio:").pack(pady=5)
        entry_precio = ttk.Entry(ventana, width=30)
        entry_precio.pack(pady=5)
        
        def agregar():
            nombre = entry_servicio.get().strip()
            precio = entry_precio.get().strip()
            
            if not nombre or not precio:
                messagebox.showerror("Error", "Todos los campos son obligatorios")
                return
            
            try:
                precio = float(precio)
            except ValueError:
                messagebox.showerror("Error", "El precio debe ser un número")
                return
            
            servicio = {
                'nombre': nombre,
                'precio': precio
            }
            
            self.servicios_temp.append(servicio)
            self.actualizar_tablas_detalle()
            ventana.destroy()
            messagebox.showinfo("Éxito", "Servicio agregado")
        
        ttk.Button(ventana, text="Agregar", command=agregar).pack(pady=10)
    
    def agregar_repuestos(self):
        """Abre ventana para agregar repuestos a la orden"""
        if not self.orden_actual and not self.label_id.cget("text") == "(Nuevo)":
            messagebox.showerror("Error", "Debe guardar la orden primero o crear una nueva")
            return
        
        ventana = tk.Toplevel(self.parent)
        ventana.title("Agregar Repuesto")
        ventana.geometry("350x250")
        ventana.transient(self.parent)
        ventana.grab_set()
        
        ttk.Label(ventana, text="Nombre del repuesto:").pack(pady=5)
        entry_repuesto = ttk.Entry(ventana, width=30)
        entry_repuesto.pack(pady=5)
        
        ttk.Label(ventana, text="Cantidad:").pack(pady=5)
        entry_cantidad = ttk.Entry(ventana, width=30)
        entry_cantidad.pack(pady=5)
        
        ttk.Label(ventana, text="Precio unitario:").pack(pady=5)
        entry_precio = ttk.Entry(ventana, width=30)
        entry_precio.pack(pady=5)
        
        def agregar():
            nombre = entry_repuesto.get().strip()
            cantidad = entry_cantidad.get().strip()
            precio = entry_precio.get().strip()
            
            if not nombre or not cantidad or not precio:
                messagebox.showerror("Error", "Todos los campos son obligatorios")
                return
            
            try:
                cantidad = int(cantidad)
                precio = float(precio)
            except ValueError:
                messagebox.showerror("Error", "Cantidad debe ser entero y precio número")
                return
            
            repuesto = {
                'nombre': nombre,
                'cantidad': cantidad,
                'precio_unitario': precio
            }
            
            self.repuestos_temp.append(repuesto)
            self.actualizar_tablas_detalle()
            ventana.destroy()
            messagebox.showinfo("Éxito", "Repuesto agregado")
        
        ttk.Button(ventana, text="Agregar", command=agregar).pack(pady=10)
    
    def calcular_total(self):
        """Calcula y muestra el total de la orden"""
        total_servicios = sum(s['precio'] for s in self.servicios_temp)
        total_repuestos = sum(r['cantidad'] * r['precio_unitario'] for r in self.repuestos_temp)
        total = total_servicios + total_repuestos
        
        messagebox.showinfo("Total Calculado", 
                          f"Total servicios: ${total_servicios:.2f}\n"
                          f"Total repuestos: ${total_repuestos:.2f}\n"
                          f"TOTAL GENERAL: ${total:.2f}")
    
    def actualizar_tablas_detalle(self):
        """Actualiza las tablas de servicios y repuestos"""
        # Limpiar tablas
        for item in self.tree_servicios.get_children():
            self.tree_servicios.delete(item)
        
        for item in self.tree_repuestos.get_children():
            self.tree_repuestos.delete(item)
        
        # Cargar servicios
        for s in self.servicios_temp:
            self.tree_servicios.insert('', 'end', values=(s['nombre'], f"${s['precio']:.2f}"))
        
        # Cargar repuestos
        for r in self.repuestos_temp:
            subtotal = r['cantidad'] * r['precio_unitario']
            self.tree_repuestos.insert('', 'end', values=(
                r['nombre'],
                r['cantidad'],
                f"${r['precio_unitario']:.2f}",
                f"${subtotal:.2f}"
            ))
    
    def on_orden_select(self, event):
        """Carga los datos de la orden seleccionada"""
        seleccion = self.tree_ordenes.selection()
        if not seleccion:
            return
        
        item = self.tree_ordenes.item(seleccion[0])
        id_orden = item['values'][0]
        
        # Buscar la orden completa
        for o in data.ordenes:
            if o['id'] == id_orden:
                self.orden_actual = o
                self.label_id.config(text=str(o['id']))
                self.entry_cedula.delete(0, tk.END)
                self.entry_cedula.insert(0, o['cliente_cedula'])
                self.entry_placa.delete(0, tk.END)
                self.entry_placa.insert(0, o['vehiculo_placa'])
                self.label_fecha.config(text=o['fecha'])
                self.combo_estado.set(o['estado'])
                self.text_diagnostico.delete(1.0, tk.END)
                self.text_diagnostico.insert(1.0, o['diagnostico'])
                
                # Cargar servicios y repuestos
                self.servicios_temp = o['servicios'].copy() if o['servicios'] else []
                self.repuestos_temp = o['repuestos'].copy() if o['repuestos'] else []
                self.actualizar_tablas_detalle()
                break

def crear_gui(parent, actualizar_estado):
    """Función principal para crear la GUI de órdenes"""
    return OrdenesGUI(parent, actualizar_estado)