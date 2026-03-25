# clientes_gui.py
# Interfaz gráfica para la gestión de clientes

import tkinter as tk
from tkinter import ttk, messagebox
import data
import utils

class ClientesGUI:
    def __init__(self, parent, actualizar_estado):
        self.parent = parent
        self.actualizar_estado = actualizar_estado
        self.crear_widgets()
        self.cargar_clientes()
    
    def crear_widgets(self):
        """Crea todos los widgets de la interfaz de clientes"""
        
        # Frame principal dividido en dos partes
        main_frame = ttk.Frame(self.parent)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Frame izquierdo: Formulario
        frame_form = ttk.LabelFrame(main_frame, text="Datos del Cliente", padding=10)
        frame_form.pack(side='left', fill='y', padx=(0, 10))
        
        # Campos del formulario
        ttk.Label(frame_form, text="Cédula:").grid(row=0, column=0, sticky='e', pady=5)
        self.entry_cedula = ttk.Entry(frame_form, width=25)
        self.entry_cedula.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Nombre:").grid(row=1, column=0, sticky='e', pady=5)
        self.entry_nombre = ttk.Entry(frame_form, width=25)
        self.entry_nombre.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Teléfono:").grid(row=2, column=0, sticky='e', pady=5)
        self.entry_telefono = ttk.Entry(frame_form, width=25)
        self.entry_telefono.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Email:").grid(row=3, column=0, sticky='e', pady=5)
        self.entry_email = ttk.Entry(frame_form, width=25)
        self.entry_email.grid(row=3, column=1, padx=5, pady=5)
        
        # Botones del formulario
        frame_botones = ttk.Frame(frame_form)
        frame_botones.grid(row=4, column=0, columnspan=2, pady=10)
        
        ttk.Button(frame_botones, text="Registrar", command=self.registrar_cliente).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="Actualizar", command=self.actualizar_cliente).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="Eliminar", command=self.eliminar_cliente).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="Limpiar", command=self.limpiar_formulario).pack(side='left', padx=2)
        
        # Frame de búsqueda
        frame_busqueda = ttk.LabelFrame(frame_form, text="Buscar Cliente", padding=10)
        frame_busqueda.grid(row=5, column=0, columnspan=2, pady=10, sticky='ew')
        
        ttk.Label(frame_busqueda, text="Buscar:").pack(side='left')
        self.entry_buscar = ttk.Entry(frame_busqueda, width=20)
        self.entry_buscar.pack(side='left', padx=5)
        ttk.Button(frame_busqueda, text="🔍", command=self.buscar_cliente, width=3).pack(side='left')
        ttk.Button(frame_busqueda, text="Ver todos", command=self.cargar_clientes).pack(side='left', padx=5)
        
        # Frame derecho: Lista de clientes
        frame_lista = ttk.LabelFrame(main_frame, text="Lista de Clientes", padding=10)
        frame_lista.pack(side='right', fill='both', expand=True)
        
        # Treeview para mostrar clientes
        columnas = ('cedula', 'nombre', 'telefono', 'email')
        self.tree = ttk.Treeview(frame_lista, columns=columnas, show='headings', height=15)
        
        # Definir encabezados
        self.tree.heading('cedula', text='Cédula')
        self.tree.heading('nombre', text='Nombre')
        self.tree.heading('telefono', text='Teléfono')
        self.tree.heading('email', text='Email')
        
        # Definir anchos de columna
        self.tree.column('cedula', width=100)
        self.tree.column('nombre', width=200)
        self.tree.column('telefono', width=100)
        self.tree.column('email', width=150)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_lista, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar tree y scrollbar
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Bind selección del tree
        self.tree.bind('<<TreeviewSelect>>', self.on_tree_select)
    
    def cargar_clientes(self):
        """Carga todos los clientes en el treeview"""
        # Limpiar tree
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Cargar clientes
        for cliente in data.clientes:
            self.tree.insert('', 'end', values=(
                cliente['cedula'],
                cliente['nombre'],
                cliente['telefono'],
                cliente['email']
            ))
        
        self.actualizar_estado(f"Total de clientes: {len(data.clientes)}")
    
    def registrar_cliente(self):
        """Registra un nuevo cliente"""
        # Obtener datos del formulario
        cedula = self.entry_cedula.get().strip()
        nombre = self.entry_nombre.get().strip()
        telefono = self.entry_telefono.get().strip()
        email = self.entry_email.get().strip()
        
        # Validaciones
        if not all([cedula, nombre, telefono, email]):
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return
        
        if not utils.validar_cedula(cedula):
            messagebox.showerror("Error", "Cédula inválida (debe tener 5-10 dígitos)")
            return
        
        # Verificar cédula única
        for c in data.clientes:
            if c['cedula'] == cedula:
                messagebox.showerror("Error", "Ya existe un cliente con esa cédula")
                return
        
        # Crear cliente
        cliente = {
            'cedula': cedula,
            'nombre': nombre,
            'telefono': telefono,
            'email': email
        }
        
        data.clientes.append(cliente)
        self.cargar_clientes()
        self.limpiar_formulario()
        self.actualizar_estado(f"Cliente {nombre} registrado exitosamente")
        messagebox.showinfo("Éxito", "Cliente registrado correctamente")
    
    def actualizar_cliente(self):
        """Actualiza un cliente existente"""
        # Verificar que haya un cliente seleccionado
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showerror("Error", "Debe seleccionar un cliente de la lista")
            return
        
        # Obtener datos del formulario
        cedula = self.entry_cedula.get().strip()
        nombre = self.entry_nombre.get().strip()
        telefono = self.entry_telefono.get().strip()
        email = self.entry_email.get().strip()
        
        if not all([cedula, nombre, telefono, email]):
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return
        
        # Buscar y actualizar cliente
        for cliente in data.clientes:
            if cliente['cedula'] == cedula:
                cliente['nombre'] = nombre
                cliente['telefono'] = telefono
                cliente['email'] = email
                break
        
        self.cargar_clientes()
        self.limpiar_formulario()
        self.actualizar_estado(f"Cliente {nombre} actualizado")
        messagebox.showinfo("Éxito", "Cliente actualizado correctamente")
    
    def eliminar_cliente(self):
        """Elimina un cliente"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showerror("Error", "Debe seleccionar un cliente de la lista")
            return
        
        # Obtener cédula del cliente seleccionado
        item = self.tree.item(seleccion[0])
        cedula = item['values'][0]
        nombre = item['values'][1]
        
        # Confirmar eliminación
        if messagebox.askyesno("Confirmar", f"¿Está seguro de eliminar a {nombre}?"):
            # Buscar y eliminar
            for i, cliente in enumerate(data.clientes):
                if cliente['cedula'] == cedula:
                    del data.clientes[i]
                    break
            
            self.cargar_clientes()
            self.limpiar_formulario()
            self.actualizar_estado(f"Cliente {nombre} eliminado")
            messagebox.showinfo("Éxito", "Cliente eliminado correctamente")
    
    def buscar_cliente(self):
        """Busca clientes por criterio"""
        criterio = self.entry_buscar.get().strip().lower()
        
        if not criterio:
            self.cargar_clientes()
            return
        
        # Limpiar tree
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Buscar clientes
        resultados = 0
        for cliente in data.clientes:
            if (criterio in cliente['cedula'].lower() or 
                criterio in cliente['nombre'].lower()):
                self.tree.insert('', 'end', values=(
                    cliente['cedula'],
                    cliente['nombre'],
                    cliente['telefono'],
                    cliente['email']
                ))
                resultados += 1
        
        self.actualizar_estado(f"Se encontraron {resultados} clientes")
    
    def on_tree_select(self, event):
        """Evento al seleccionar un cliente en el tree"""
        seleccion = self.tree.selection()
        if seleccion:
            item = self.tree.item(seleccion[0])
            valores = item['values']
            
            # Cargar datos en el formulario
            self.entry_cedula.delete(0, tk.END)
            self.entry_cedula.insert(0, valores[0])
            
            self.entry_nombre.delete(0, tk.END)
            self.entry_nombre.insert(0, valores[1])
            
            self.entry_telefono.delete(0, tk.END)
            self.entry_telefono.insert(0, valores[2])
            
            self.entry_email.delete(0, tk.END)
            self.entry_email.insert(0, valores[3])
    
    def limpiar_formulario(self):
        """Limpia todos los campos del formulario"""
        self.entry_cedula.delete(0, tk.END)
        self.entry_nombre.delete(0, tk.END)
        self.entry_telefono.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        
        # Quitar selección del tree
        for item in self.tree.selection():
            self.tree.selection_remove(item)

def crear_gui(parent, actualizar_estado):
    """Función principal para crear la GUI de clientes"""
    return ClientesGUI(parent, actualizar_estado)