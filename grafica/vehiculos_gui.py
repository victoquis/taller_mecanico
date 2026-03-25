# vehiculos_gui.py
# Interfaz gráfica para la gestión de vehículos

import tkinter as tk
from tkinter import ttk, messagebox
import data

class VehiculosGUI:
    def __init__(self, parent, actualizar_estado):
        self.parent = parent
        self.actualizar_estado = actualizar_estado
        self.crear_widgets()
        self.cargar_vehiculos()
    
    def crear_widgets(self):
        """Crea los widgets para gestión de vehículos"""
        
        # Frame principal
        main_frame = ttk.Frame(self.parent)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Frame izquierdo: Formulario
        frame_form = ttk.LabelFrame(main_frame, text="Datos del Vehículo", padding=10)
        frame_form.pack(side='left', fill='y', padx=(0, 10))
        
        # Campos
        ttk.Label(frame_form, text="Placa:").grid(row=0, column=0, sticky='e', pady=5)
        self.entry_placa = ttk.Entry(frame_form, width=20)
        self.entry_placa.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Cédula Propietario:").grid(row=1, column=0, sticky='e', pady=5)
        self.entry_cedula = ttk.Entry(frame_form, width=20)
        self.entry_cedula.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Marca:").grid(row=2, column=0, sticky='e', pady=5)
        self.entry_marca = ttk.Entry(frame_form, width=20)
        self.entry_marca.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Modelo:").grid(row=3, column=0, sticky='e', pady=5)
        self.entry_modelo = ttk.Entry(frame_form, width=20)
        self.entry_modelo.grid(row=3, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Año:").grid(row=4, column=0, sticky='e', pady=5)
        self.entry_año = ttk.Entry(frame_form, width=20)
        self.entry_año.grid(row=4, column=1, padx=5, pady=5)
        
        # Botones
        frame_botones = ttk.Frame(frame_form)
        frame_botones.grid(row=5, column=0, columnspan=2, pady=10)
        
        ttk.Button(frame_botones, text="Registrar", command=self.registrar_vehiculo).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="Actualizar", command=self.actualizar_vehiculo).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="Eliminar", command=self.eliminar_vehiculo).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="Limpiar", command=self.limpiar_formulario).pack(side='left', padx=2)
        
        # Frame derecho: Lista
        frame_lista = ttk.LabelFrame(main_frame, text="Lista de Vehículos", padding=10)
        frame_lista.pack(side='right', fill='both', expand=True)
        
        # Treeview
        columnas = ('placa', 'propietario', 'marca', 'modelo', 'año')
        self.tree = ttk.Treeview(frame_lista, columns=columnas, show='headings', height=15)
        
        self.tree.heading('placa', text='Placa')
        self.tree.heading('propietario', text='Propietario')
        self.tree.heading('marca', text='Marca')
        self.tree.heading('modelo', text='Modelo')
        self.tree.heading('año', text='Año')
        
        self.tree.column('placa', width=80)
        self.tree.column('propietario', width=100)
        self.tree.column('marca', width=100)
        self.tree.column('modelo', width=100)
        self.tree.column('año', width=60)
        
        scrollbar = ttk.Scrollbar(frame_lista, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.tree.bind('<<TreeviewSelect>>', self.on_tree_select)
    
    def cargar_vehiculos(self):
        """Carga todos los vehículos en el treeview"""
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        for v in data.vehiculos:
            self.tree.insert('', 'end', values=(
                v['placa'],
                v['cedula_propietario'],
                v['marca'],
                v['modelo'],
                v['año']
            ))
        
        self.actualizar_estado(f"Total de vehículos: {len(data.vehiculos)}")
    
    def registrar_vehiculo(self):
        """Registra un nuevo vehículo"""
        placa = self.entry_placa.get().strip().upper()
        cedula = self.entry_cedula.get().strip()
        marca = self.entry_marca.get().strip()
        modelo = self.entry_modelo.get().strip()
        año = self.entry_año.get().strip()
        
        # Validaciones básicas
        if not all([placa, cedula, marca, modelo, año]):
            messagebox.showerror("Error", "Todos los campos son obligatorios")
            return
        
        # Verificar placa única
        for v in data.vehiculos:
            if v['placa'] == placa:
                messagebox.showerror("Error", "Ya existe un vehículo con esa placa")
                return
        
        # Verificar que el cliente exista
        cliente_existe = False
        for c in data.clientes:
            if c['cedula'] == cedula:
                cliente_existe = True
                break
        
        if not cliente_existe:
            messagebox.showerror("Error", "No existe un cliente con esa cédula")
            return
        
        vehiculo = {
            'placa': placa,
            'cedula_propietario': cedula,
            'marca': marca,
            'modelo': modelo,
            'año': año
        }
        
        data.vehiculos.append(vehiculo)
        self.cargar_vehiculos()
        self.limpiar_formulario()
        messagebox.showinfo("Éxito", "Vehículo registrado correctamente")
    
    def actualizar_vehiculo(self):
        """Actualiza un vehículo existente"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showerror("Error", "Seleccione un vehículo")
            return
        
        placa = self.entry_placa.get().strip().upper()
        marca = self.entry_marca.get().strip()
        modelo = self.entry_modelo.get().strip()
        año = self.entry_año.get().strip()
        
        for v in data.vehiculos:
            if v['placa'] == placa:
                v['marca'] = marca
                v['modelo'] = modelo
                v['año'] = año
                break
        
        self.cargar_vehiculos()
        self.limpiar_formulario()
        messagebox.showinfo("Éxito", "Vehículo actualizado")
    
    def eliminar_vehiculo(self):
        """Elimina un vehículo"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showerror("Error", "Seleccione un vehículo")
            return
        
        item = self.tree.item(seleccion[0])
        placa = item['values'][0]
        
        if messagebox.askyesno("Confirmar", f"¿Eliminar vehículo {placa}?"):
            for i, v in enumerate(data.vehiculos):
                if v['placa'] == placa:
                    del data.vehiculos[i]
                    break
            
            self.cargar_vehiculos()
            self.limpiar_formulario()
            messagebox.showinfo("Éxito", "Vehículo eliminado")
    
    def on_tree_select(self, event):
        """Carga datos del vehículo seleccionado"""
        seleccion = self.tree.selection()
        if seleccion:
            item = self.tree.item(seleccion[0])
            valores = item['values']
            
            self.entry_placa.delete(0, tk.END)
            self.entry_placa.insert(0, valores[0])
            
            self.entry_cedula.delete(0, tk.END)
            self.entry_cedula.insert(0, valores[1])
            
            self.entry_marca.delete(0, tk.END)
            self.entry_marca.insert(0, valores[2])
            
            self.entry_modelo.delete(0, tk.END)
            self.entry_modelo.insert(0, valores[3])
            
            self.entry_año.delete(0, tk.END)
            self.entry_año.insert(0, valores[4])
    
    def limpiar_formulario(self):
        """Limpia el formulario"""
        self.entry_placa.delete(0, tk.END)
        self.entry_cedula.delete(0, tk.END)
        self.entry_marca.delete(0, tk.END)
        self.entry_modelo.delete(0, tk.END)
        self.entry_año.delete(0, tk.END)

def crear_gui(parent, actualizar_estado):
    return VehiculosGUI(parent, actualizar_estado)