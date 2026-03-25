# mecanicos_gui.py
# Interfaz gráfica para la gestión de mecánicos

import tkinter as tk
from tkinter import ttk, messagebox
import data

class MecanicosGUI:
    def __init__(self, parent, actualizar_estado):
        self.parent = parent
        self.actualizar_estado = actualizar_estado
        self.crear_widgets()
        self.cargar_mecanicos()
    
    def crear_widgets(self):
        """Crea los widgets para gestión de mecánicos"""
        
        # Frame principal
        main_frame = ttk.Frame(self.parent)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Frame izquierdo: Formulario
        frame_form = ttk.LabelFrame(main_frame, text="Datos del Mecánico", padding=10)
        frame_form.pack(side='left', fill='y', padx=(0, 10))
        
        # Campos del formulario
        ttk.Label(frame_form, text="ID:").grid(row=0, column=0, sticky='e', pady=5)
        self.label_id = ttk.Label(frame_form, text="(Automático)", font=('Arial', 9, 'italic'))
        self.label_id.grid(row=0, column=1, sticky='w', padx=5, pady=5)
        
        ttk.Label(frame_form, text="Nombre:").grid(row=1, column=0, sticky='e', pady=5)
        self.entry_nombre = ttk.Entry(frame_form, width=30)
        self.entry_nombre.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Especialidad:").grid(row=2, column=0, sticky='e', pady=5)
        self.entry_especialidad = ttk.Entry(frame_form, width=30)
        self.entry_especialidad.grid(row=2, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Teléfono:").grid(row=3, column=0, sticky='e', pady=5)
        self.entry_telefono = ttk.Entry(frame_form, width=30)
        self.entry_telefono.grid(row=3, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Email:").grid(row=4, column=0, sticky='e', pady=5)
        self.entry_email = ttk.Entry(frame_form, width=30)
        self.entry_email.grid(row=4, column=1, padx=5, pady=5)
        
        # Estado del mecánico
        ttk.Label(frame_form, text="Estado:").grid(row=5, column=0, sticky='e', pady=5)
        self.var_disponible = tk.BooleanVar(value=True)
        ttk.Checkbutton(frame_form, text="Disponible", variable=self.var_disponible).grid(row=5, column=1, sticky='w', padx=5, pady=5)
        
        # Botones del formulario
        frame_botones = ttk.Frame(frame_form)
        frame_botones.grid(row=6, column=0, columnspan=2, pady=10)
        
        ttk.Button(frame_botones, text="Registrar", command=self.registrar_mecanico).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="Actualizar", command=self.actualizar_mecanico).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="Eliminar", command=self.eliminar_mecanico).pack(side='left', padx=2)
        ttk.Button(frame_botones, text="Limpiar", command=self.limpiar_formulario).pack(side='left', padx=2)
        
        # Frame de disponibilidad
        frame_disp = ttk.LabelFrame(frame_form, text="Consultar Disponibilidad", padding=10)
        frame_disp.grid(row=7, column=0, columnspan=2, pady=10, sticky='ew')
        
        ttk.Button(frame_disp, text="Ver Disponibles", command=self.ver_disponibles).pack(fill='x', pady=2)
        ttk.Button(frame_disp, text="Ver Ocupados", command=self.ver_ocupados).pack(fill='x', pady=2)
        ttk.Button(frame_disp, text="Ver Todos", command=self.cargar_mecanicos).pack(fill='x', pady=2)
        
        # Frame derecho: Lista de mecánicos
        frame_lista = ttk.LabelFrame(main_frame, text="Lista de Mecánicos", padding=10)
        frame_lista.pack(side='right', fill='both', expand=True)
        
        # Treeview para mostrar mecánicos
        columnas = ('id', 'nombre', 'especialidad', 'telefono', 'email', 'disponible')
        self.tree = ttk.Treeview(frame_lista, columns=columnas, show='headings', height=15)
        
        # Definir encabezados
        self.tree.heading('id', text='ID')
        self.tree.heading('nombre', text='Nombre')
        self.tree.heading('especialidad', text='Especialidad')
        self.tree.heading('telefono', text='Teléfono')
        self.tree.heading('email', text='Email')
        self.tree.heading('disponible', text='Disponible')
        
        # Definir anchos de columna
        self.tree.column('id', width=40)
        self.tree.column('nombre', width=150)
        self.tree.column('especialidad', width=120)
        self.tree.column('telefono', width=100)
        self.tree.column('email', width=150)
        self.tree.column('disponible', width=70)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_lista, orient='vertical', command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetar tree y scrollbar
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Bind selección del tree
        self.tree.bind('<<TreeviewSelect>>', self.on_tree_select)
    
    def cargar_mecanicos(self, filtro=None):
        """Carga los mecánicos en el treeview"""
        # Limpiar tree
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Cargar mecánicos
        for m in data.mecanicos:
            if filtro is None or (filtro == 'disponible' and m['disponible']) or (filtro == 'ocupado' and not m['disponible']):
                disponible = "Sí" if m['disponible'] else "No"
                self.tree.insert('', 'end', values=(
                    m['id'],
                    m['nombre'],
                    m['especialidad'],
                    m.get('telefono', ''),
                    m.get('email', ''),
                    disponible
                ))
        
        if filtro == 'disponible':
            self.actualizar_estado(f"Mecánicos disponibles: {len([m for m in data.mecanicos if m['disponible']])}")
        elif filtro == 'ocupado':
            self.actualizar_estado(f"Mecánicos ocupados: {len([m for m in data.mecanicos if not m['disponible']])}")
        else:
            self.actualizar_estado(f"Total de mecánicos: {len(data.mecanicos)}")
    
    def registrar_mecanico(self):
        """Registra un nuevo mecánico"""
        nombre = self.entry_nombre.get().strip()
        especialidad = self.entry_especialidad.get().strip()
        telefono = self.entry_telefono.get().strip()
        email = self.entry_email.get().strip()
        disponible = self.var_disponible.get()
        
        # Validaciones
        if not nombre or not especialidad:
            messagebox.showerror("Error", "Nombre y especialidad son obligatorios")
            return
        
        # Crear ID automático
        id_mecanico = len(data.mecanicos) + 1
        
        # Crear mecánico
        mecanico = {
            'id': id_mecanico,
            'nombre': nombre,
            'especialidad': especialidad,
            'telefono': telefono,
            'email': email,
            'disponible': disponible
        }
        
        data.mecanicos.append(mecanico)
        self.cargar_mecanicos()
        self.limpiar_formulario()
        self.actualizar_estado(f"Mecánico {nombre} registrado exitosamente")
        messagebox.showinfo("Éxito", "Mecánico registrado correctamente")
    
    def actualizar_mecanico(self):
        """Actualiza un mecánico existente"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showerror("Error", "Debe seleccionar un mecánico de la lista")
            return
        
        # Obtener datos del formulario
        item = self.tree.item(seleccion[0])
        id_mecanico = item['values'][0]
        
        nombre = self.entry_nombre.get().strip()
        especialidad = self.entry_especialidad.get().strip()
        telefono = self.entry_telefono.get().strip()
        email = self.entry_email.get().strip()
        disponible = self.var_disponible.get()
        
        if not nombre or not especialidad:
            messagebox.showerror("Error", "Nombre y especialidad son obligatorios")
            return
        
        # Buscar y actualizar mecánico
        for mecanico in data.mecanicos:
            if mecanico['id'] == id_mecanico:
                mecanico['nombre'] = nombre
                mecanico['especialidad'] = especialidad
                mecanico['telefono'] = telefono
                mecanico['email'] = email
                mecanico['disponible'] = disponible
                break
        
        self.cargar_mecanicos()
        self.limpiar_formulario()
        self.actualizar_estado(f"Mecánico {nombre} actualizado")
        messagebox.showinfo("Éxito", "Mecánico actualizado correctamente")
    
    def eliminar_mecanico(self):
        """Elimina un mecánico"""
        seleccion = self.tree.selection()
        if not seleccion:
            messagebox.showerror("Error", "Debe seleccionar un mecánico de la lista")
            return
        
        # Obtener datos del mecánico seleccionado
        item = self.tree.item(seleccion[0])
        id_mecanico = item['values'][0]
        nombre = item['values'][1]
        
        # Verificar si tiene órdenes asignadas
        tiene_ordenes = False
        for o in data.ordenes:
            if o.get('mecanico_asignado') == nombre:
                tiene_ordenes = True
                break
        
        if tiene_ordenes:
            messagebox.showerror("Error", "No se puede eliminar el mecánico porque tiene órdenes asignadas")
            return
        
        # Confirmar eliminación
        if messagebox.askyesno("Confirmar", f"¿Está seguro de eliminar a {nombre}?"):
            # Buscar y eliminar
            for i, mecanico in enumerate(data.mecanicos):
                if mecanico['id'] == id_mecanico:
                    del data.mecanicos[i]
                    break
            
            self.cargar_mecanicos()
            self.limpiar_formulario()
            self.actualizar_estado(f"Mecánico {nombre} eliminado")
            messagebox.showinfo("Éxito", "Mecánico eliminado correctamente")
    
    def ver_disponibles(self):
        """Muestra solo los mecánicos disponibles"""
        self.cargar_mecanicos(filtro='disponible')
    
    def ver_ocupados(self):
        """Muestra solo los mecánicos ocupados"""
        self.cargar_mecanicos(filtro='ocupado')
    
    def on_tree_select(self, event):
        """Evento al seleccionar un mecánico en el tree"""
        seleccion = self.tree.selection()
        if seleccion:
            item = self.tree.item(seleccion[0])
            valores = item['values']
            
            # Cargar datos en el formulario
            self.label_id.config(text=str(valores[0]))
            
            self.entry_nombre.delete(0, tk.END)
            self.entry_nombre.insert(0, valores[1])
            
            self.entry_especialidad.delete(0, tk.END)
            self.entry_especialidad.insert(0, valores[2])
            
            self.entry_telefono.delete(0, tk.END)
            self.entry_telefono.insert(0, valores[3] if valores[3] else '')
            
            self.entry_email.delete(0, tk.END)
            self.entry_email.insert(0, valores[4] if valores[4] else '')
            
            self.var_disponible.set(valores[5] == "Sí")
    
    def limpiar_formulario(self):
        """Limpia todos los campos del formulario"""
        self.label_id.config(text="(Automático)")
        self.entry_nombre.delete(0, tk.END)
        self.entry_especialidad.delete(0, tk.END)
        self.entry_telefono.delete(0, tk.END)
        self.entry_email.delete(0, tk.END)
        self.var_disponible.set(True)
        
        # Quitar selección del tree
        for item in self.tree.selection():
            self.tree.selection_remove(item)

def crear_gui(parent, actualizar_estado):
    """Función principal para crear la GUI de mecánicos"""
    return MecanicosGUI(parent, actualizar_estado)