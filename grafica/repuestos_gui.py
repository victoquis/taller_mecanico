# repuestos_gui.py
# Interfaz gráfica para la gestión de repuestos

import tkinter as tk
from tkinter import ttk, messagebox
import data

class RepuestosGUI:
    def __init__(self, parent, actualizar_estado):
        self.parent = parent
        self.actualizar_estado = actualizar_estado
        self.crear_widgets()
        self.cargar_repuestos()
    
    def crear_widgets(self):
        """Crea los widgets para gestión de repuestos"""
        
        # Frame principal
        main_frame = ttk.Frame(self.parent)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Frame izquierdo: Formulario
        frame_form = ttk.LabelFrame(main_frame, text="Datos del Repuesto", padding=10)
        frame_form.pack(side='left', fill='y', padx=(0, 10))
        
        # Campos del formulario
        ttk.Label(frame_form, text="Código:").grid(row=0, column=0, sticky='e', pady=5)
        self.entry_codigo = ttk.Entry(frame_form, width=25)
        self.entry_codigo.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Nombre:").grid(row=1, column=0, sticky='e', pady=5)
        self.entry_nombre = ttk.Entry(frame_form, width=25)
        self.entry_nombre.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Descripción:").grid(row=2, column=0, sticky='e', pady=5)
        self.entry_descripcion = ttk.Entry(frame_form, width=25)
        self.entry_descripcion.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Cantidad:").grid(row=3, column=0, sticky='e', pady=5)
        self.entry_cantidad = ttk.Entry(frame_form, width=25)
        self.entry_cantidad.grid(row=3, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Precio Unitario:").grid(row=4, column=0, sticky='e', pady=5)
        self.entry_precio = ttk.Entry(frame_form, width=25)
        self.entry_precio.grid(row=4, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Stock Mínimo:").grid(row=5, column=0, sticky='e', pady=5)
        self.entry_stock_min = ttk.Entry(frame_form, width=25)
        self.entry_stock_min.grid(row=5, column=1, padx=5, pady=5)
        
        # Botones del formulario
        frame_botones = ttk.Frame(frame_form)
        frame_botones.grid(row=6, column=0, columnspan=2, pady=10)
        
        ttk.Button(frame_botones, text="Registrar", command=self.registrar_repuesto).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="Actualizar", command=self.actualizar_repuesto).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="Eliminar", command=self.eliminar_repuesto).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="Limpiar", command=self.limpiar_formulario).pack(side='left', padx=2)
        
        # Frame para actualizar stock
        frame_stock = ttk.LabelFrame(frame_form, text="Actualizar Stock", padding=10)
        frame_stock.grid(row=7, column=0, columnspan=2, pady=10, sticky='ew')
        
        ttk.Label(frame_stock, text="Cantidad:").pack(side='left', padx=5)
        self.entry_stock_cant = ttk.Entry(frame_stock, width=10)
        self.entry_stock_cant.pack(side='left', padx=5)
        
        ttk.Button(frame_stock, text="➕ Entrada", command=self.entrada_stock, width=10).pack(side='left', padx=2)
        ttk.Button(frame_stock, text="➖ Salida", command=self.salida_stock, width=10).pack(side='left', padx=2)
        
        # Botón para alertas
        ttk.Button(frame_form, text="⚠️ Alertar Stock Bajo", command=self.alertar_stock_bajo).grid(row=8, column=0, columnspan=2, pady=5)
        
        # Frame derecho: Lista de repuestos
        frame_lista = ttk.LabelFrame(main_frame, text="Inventario de Repuestos", padding=10)
        frame_lista.pack(side='right', fill='both', expand=True)
        
        # Treeview para mostrar repuestos
        columnas = ('codigo', 'nombre', 'descripcion', 'cantidad', 'precio', 'stock_min', 'valor_total')
        self.tree = ttk.Treeview(frame_lista, columns=columnas, show='headings', height=15)
        
        # Definir encabezados
        self.tree.heading('codigo', text='Código')
        self.tree.heading('nombre', text='Nombre')
        self.tree.heading('descripcion', text='Descripción')
        self.tree.heading('cantidad', text='Stock')
        self.tree.heading('precio', text='Precio')
        self.tree.heading('stock_min', text='Stock Mín')
        self.tree.heading('valor_total', text='Valor Total')
        
        # Definir anchos de columna
        self.tree.column('codigo', width=80)
        self.tree.column('nombre', width=120)
        self.tree.column('descripcion', width=150)
        self.tree.column('cantidad', width=60)
        self.tree.column('precio', width=80)
        self.tree.column('stock_min', width=70)
        self.tree.column('valor_total', width=90)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_lista, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar tree y scrollbar
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Bind selección del tree
        self.tree.bind('<<TreeviewSelect>>', self.on_tree_select)
    
    def cargar_repuestos(self):
        """Carga todos los repuestos en el treeview"""
        # Limpiar tree
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Cargar repuestos
        valor_total_inventario = 0
        for r in data.repuestos:
            valor_total = r['cantidad'] * r['precio']
            valor_total_inventario += valor_total
            
            # Color de fondo si stock bajo
            tag = 'bajo' if r['cantidad'] <= r['stock_minimo'] else 'normal'
            
            self.tree.insert('', 'end', values=(
                r['codigo'],
                r['nombre'],
                r.get('descripcion', ''),
                r['cantidad'],
                f"${r['precio']:.2f}",
                r['stock_minimo'],
                f"${valor_total:.2f}"
            ), tags=(tag,))
        
        # Configurar colores para stock bajo
        self.tree.tag_configure('bajo', background='#ffcccc')  # Rojo claro
        
        self.actualizar_estado(f"Total repuestos: {len(data.repuestos)} - Valor inventario: ${valor_total_inventario:.2f}")
    
    def registrar_repuesto(self):
        """Registra un nuevo repuesto"""
        codigo = self.entry_codigo.get().strip().upper()
        nombre = self.entry_nombre.get().strip()
        descripcion = self.entry_descripcion.get().strip()
        cantidad = self.entry_cantidad.get().strip()
        precio = self.entry_precio.get().strip()
        stock_min = self.entry_stock_min.get().strip()
        
        # Validaciones
        if not all([codigo, nombre, cantidad, precio, stock_min]):
            messagebox.showerror("Error", "Código, nombre, cantidad, precio y stock mínimo son obligatorios")
            return
        
        # Validar código único
        for r in data.repuestos:
            if r['codigo'] == codigo:
                messagebox.showerror("Error", "Ya existe un repuesto con ese código")
                return
        
        try:
            cantidad = int(cantidad)
            precio = float(precio)
            stock_min = int(stock_min)
        except ValueError:
            messagebox.showerror("Error", "Cantidad y stock mínimo deben ser números enteros, precio debe ser número")
            return
        
        # Crear repuesto
        repuesto = {
            'codigo': codigo,
            'nombre': nombre,
            'descripcion': descripcion,
            'cantidad': cantidad,
            'precio': precio,
            'stock_minimo': stock_min
        }
        
        data.repuestos.append(repuesto)
        self.cargar_repuestos()
        self.limpiar_formulario()
        self.actualizar_estado(f"Repuesto {nombre} registrado")
        messagebox.showinfo("Éxito", "Repuesto registrado correctamente")
    
    def actualizar_repuesto(self):
        """Actualiza un repuesto existente"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showerror("Error", "Debe seleccionar un repuesto de la lista")
            return
        
        # Obtener datos del formulario
        codigo = self.entry_codigo.get().strip().upper()
        nombre = self.entry_nombre.get().strip()
        descripcion = self.entry_descripcion.get().strip()
        cantidad = self.entry_cantidad.get().strip()
        precio = self.entry_precio.get().strip()
        stock_min = self.entry_stock_min.get().strip()
        
        if not all([codigo, nombre, cantidad, precio, stock_min]):
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return
        
        try:
            cantidad = int(cantidad)
            precio = float(precio)
            stock_min = int(stock_min)
        except ValueError:
            messagebox.showerror("Error", "Cantidad y stock mínimo deben ser números enteros, precio debe ser número")
            return
        
        # Buscar y actualizar repuesto
        for repuesto in data.repuestos:
            if repuesto['codigo'] == codigo:
                repuesto['nombre'] = nombre
                repuesto['descripcion'] = descripcion
                repuesto['cantidad'] = cantidad
                repuesto['precio'] = precio
                repuesto['stock_minimo'] = stock_min
                break
        
        self.cargar_repuestos()
        self.limpiar_formulario()
        self.actualizar_estado(f"Repuesto {nombre} actualizado")
        messagebox.showinfo("Éxito", "Repuesto actualizado correctamente")
    
    def eliminar_repuesto(self):
        """Elimina un repuesto"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showerror("Error", "Debe seleccionar un repuesto de la lista")
            return
        
        # Obtener código del repuesto seleccionado
        item = self.tree.item(seleccion[0])
        codigo = item['values'][0]
        nombre = item['values'][1]
        
        # Confirmar eliminación
        if messagebox.askyesno("Confirmar", f"¿Está seguro de eliminar el repuesto {nombre}?"):
            # Buscar y eliminar
            for i, repuesto in enumerate(data.repuestos):
                if repuesto['codigo'] == codigo:
                    del data.repuestos[i]
                    break
            
            self.cargar_repuestos()
            self.limpiar_formulario()
            self.actualizar_estado(f"Repuesto {nombre} eliminado")
            messagebox.showinfo("Éxito", "Repuesto eliminado correctamente")
    
    def entrada_stock(self):
        """Agrega stock a un repuesto"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showerror("Error", "Debe seleccionar un repuesto")
            return
        
        cantidad = self.entry_stock_cant.get().strip()
        if not cantidad:
            messagebox.showerror("Error", "Ingrese una cantidad")
            return
        
        try:
            cantidad = int(cantidad)
            if cantidad <= 0:
                messagebox.showerror("Error", "La cantidad debe ser positiva")
                return
        except ValueError:
            messagebox.showerror("Error", "La cantidad debe ser un número entero")
            return
        
        item = self.tree.item(seleccion[0])
        codigo = item['values'][0]
        
        for r in data.repuestos:
            if r['codigo'] == codigo:
                r['cantidad'] += cantidad
                break
        
        self.cargar_repuestos()
        self.entry_stock_cant.delete(0, tk.END)
        self.actualizar_estado(f"Stock actualizado: +{cantidad} unidades")
        messagebox.showinfo("Éxito", f"Se agregaron {cantidad} unidades al stock")
    
    def salida_stock(self):
        """Resta stock a un repuesto"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showerror("Error", "Debe seleccionar un repuesto")
            return
        
        cantidad = self.entry_stock_cant.get().strip()
        if not cantidad:
            messagebox.showerror("Error", "Ingrese una cantidad")
            return
        
        try:
            cantidad = int(cantidad)
            if cantidad <= 0:
                messagebox.showerror("Error", "La cantidad debe ser positiva")
                return
        except ValueError:
            messagebox.showerror("Error", "La cantidad debe ser un número entero")
            return
        
        item = self.tree.item(seleccion[0])
        codigo = item['values'][0]
        stock_actual = int(item['values'][3])
        
        if cantidad > stock_actual:
            messagebox.showerror("Error", f"Stock insuficiente. Disponible: {stock_actual}")
            return
        
        for r in data.repuestos:
            if r['codigo'] == codigo:
                r['cantidad'] -= cantidad
                break
        
        self.cargar_repuestos()
        self.entry_stock_cant.delete(0, tk.END)
        self.actualizar_estado(f"Stock actualizado: -{cantidad} unidades")
        messagebox.showinfo("Éxito", f"Se retiraron {cantidad} unidades del stock")
    
    def alertar_stock_bajo(self):
        """Muestra alerta de stock bajo"""
        bajos = [r for r in data.repuestos if r['cantidad'] <= r['stock_minimo']]
        
        if not bajos:
            messagebox.showinfo("Stock Normal", "No hay repuestos con stock bajo")
            return
        
        # Crear ventana de alertas
        ventana = tk.Toplevel(self.parent)
        ventana.title("⚠️ Alertas de Stock Bajo")
        ventana.geometry("500x300")
        ventana.transient(self.parent)
        
        ttk.Label(ventana, text="Repuestos con Stock Bajo:", font=('Arial', 12, 'bold')).pack(pady=10)
        
        # Treeview para mostrar alertas
        frame = ttk.Frame(ventana)
        frame.pack(fill='both', expand=True, padx=10)
        
        columnas = ('codigo', 'nombre', 'stock', 'minimo', 'faltante')
        tree = ttk.Treeview(frame, columns=columnas, show='headings', height=10)
        
        tree.heading('codigo', text='Código')
        tree.heading('nombre', text='Nombre')
        tree.heading('stock', text='Stock Actual')
        tree.heading('minimo', text='Stock Mínimo')
        tree.heading('faltante', text='Faltante')
        
        tree.column('codigo', width=80)
        tree.column('nombre', width=150)
        tree.column('stock', width=80)
        tree.column('minimo', width=80)
        tree.column('faltante', width=80)
        
        scrollbar = ttk.Scrollbar(frame, orient='vertical', command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        for r in bajos:
            faltante = r['stock_minimo'] - r['cantidad']
            tree.insert('', 'end', values=(
                r['codigo'],
                r['nombre'],
                r['cantidad'],
                r['stock_minimo'],
                faltante
            ), tags=('alerta',))
        
        tree.tag_configure('alerta', background='#ffcccc')
        
        ttk.Button(ventana, text="Cerrar", command=ventana.destroy).pack(pady=10)
    
    def on_tree_select(self, event):
        """Evento al seleccionar un repuesto en el tree"""
        seleccion = self.tree.selection()
        if seleccion:
            item = self.tree.item(seleccion[0])
            valores = item['values']
            
            # Cargar datos en el formulario
            self.entry_codigo.delete(0, tk.END)
            self.entry_codigo.insert(0, valores[0])
            
            self.entry_nombre.delete(0, tk.END)
            self.entry_nombre.insert(0, valores[1])
            
            self.entry_descripcion.delete(0, tk.END)
            self.entry_descripcion.insert(0, valores[2] if valores[2] else '')
            
            self.entry_cantidad.delete(0, tk.END)
            self.entry_cantidad.insert(0, valores[3])
            
            # Limpiar el símbolo $ y convertir a float
            precio = valores[4].replace('$', '')
            self.entry_precio.delete(0, tk.END)
            self.entry_precio.insert(0, precio)
            
            self.entry_stock_min.delete(0, tk.END)
            self.entry_stock_min.insert(0, valores[5])
    
    def limpiar_formulario(self):
        """Limpia todos los campos del formulario"""
        self.entry_codigo.delete(0, tk.END)
        self.entry_nombre.delete(0, tk.END)
        self.entry_descripcion.delete(0, tk.END)
        self.entry_cantidad.delete(0, tk.END)
        self.entry_precio.delete(0, tk.END)
        self.entry_stock_min.delete(0, tk.END)
        self.entry_stock_cant.delete(0, tk.END)
        
        # Quitar selección del tree
        for item in self.tree.selection():
            self.tree.selection_remove(item)

def crear_gui(parent, actualizar_estado):
    """Función principal para crear la GUI de repuestos"""
    return RepuestosGUI(parent, actualizar_estado)