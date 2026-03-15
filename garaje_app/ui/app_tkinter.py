# Importación de la biblioteca Tkinter para crear la interfaz gráfica
import tkinter as tk
# Importación de ttk para utilizar la tabla (Treeview)
from tkinter import ttk
# Importación del servicio que gestiona los vehículos
from servicios.garaje_servicio import GarajeServicio

# Creación de la clase principal de la interfaz gráfica
class GarajeApp:

    def __init__(self, root):

        self.root = root
        self.root.title("Sistema de Gestión de Garaje")

        self.servicio = GarajeServicio()

        # Campos
        # Creación de los campos de entrada de datos del vehículo

        tk.Label(root, text="Placa").grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.placa = tk.Entry(root, width=25)
        self.placa.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(root, text="Marca").grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.marca = tk.Entry(root, width=25)
        self.marca.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(root, text="Propietario").grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.propietario = tk.Entry(root, width=25)
        self.propietario.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(root, text="Hora ingreso").grid(row=3, column=0, padx=5, pady=5, sticky="e")
        self.hora_ingreso = tk.Entry(root, width=25)
        self.hora_ingreso.grid(row=3, column=1, padx=5, pady=5)

        tk.Label(root, text="Hora salida").grid(row=4, column=0, padx=5, pady=5, sticky="e")
        self.hora_salida = tk.Entry(root, width=25)
        self.hora_salida.grid(row=4, column=1, padx=5, pady=5)


        # Botones
        # Creación de los botones para interactuar con la aplicación
        # Permiten agregar un vehículo, registrar la salida y limpiar los campos

        tk.Button(
            root,
            text="Agregar Vehículo",
            command=self.agregar_vehiculo,
            bg="lightgreen",
            fg="black",
            width=18
        ).grid(row=5, column=0, padx=10, pady=10)

        tk.Button(
            root,
            text="Registrar salida",
            command=self.registrar_salida,
            bg="lightgreen",
            fg="black",
            width=18
        ).grid(row=5, column=1, padx=10, pady=10)

        tk.Button(
            root,
            text="Limpiar",
            command=self.limpiar_campos,
            bg="yellow",
            fg="black",
            width=18
        ).grid(row=5, column=2, padx=10, pady=10)

        # Tabla
        # Creación de la tabla donde se mostrarán los vehículos registrados
        self.tabla = ttk.Treeview(root)

        self.tabla["columns"] = ("Nro", "Placa", "Marca",
                                 "Propietario", "Ingreso", "Salida")

        self.tabla.column("#0", width=0, stretch=tk.NO)

        for col in self.tabla["columns"]:
            self.tabla.column(col, anchor=tk.CENTER)
            self.tabla.heading(col, text=col)

        self.tabla.grid(row=6, column=0, columnspan=3)

        # Función que se ejecuta al presionar el botón "Agregar Vehículo"
    def agregar_vehiculo(self):

        placa = self.placa.get()
        marca = self.marca.get()
        propietario = self.propietario.get()
        hora_ingreso = self.hora_ingreso.get()

        self.servicio.agregar_vehiculo(
            placa,
            marca,
            propietario,
            hora_ingreso
        )

        self.actualizar_tabla()
        self.limpiar_campos()

        # Función que registra la hora de salida del vehículo seleccionado
    def registrar_salida(self):

        seleccionado = self.tabla.selection()

        if seleccionado:

            valores = self.tabla.item(seleccionado)["values"]

            numero = valores[0]

            hora_salida = self.hora_salida.get()

            self.servicio.registrar_salida(numero, hora_salida)

            self.actualizar_tabla()

        # Función que actualiza la tabla mostrando los vehículos registrados
    def actualizar_tabla(self):

        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        for v in self.servicio.listar_vehiculos():
            self.tabla.insert("", tk.END, values=v.to_list())

        # Función que limpia los campos del formulario
    def limpiar_campos(self):

        self.placa.delete(0, tk.END)
        self.marca.delete(0, tk.END)
        self.propietario.delete(0, tk.END)
        self.hora_ingreso.delete(0, tk.END)
        self.hora_salida.delete(0, tk.END)
