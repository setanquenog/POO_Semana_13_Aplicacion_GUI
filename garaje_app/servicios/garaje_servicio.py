# Importación de la clase Vehiculo desde la carpeta modelos
from modelos.vehiculo import Vehiculo

# Clase que contiene la lógica del sistema de gestión del garaje
class GarajeServicio:

    # Constructor de la clase
    # Inicializa la lista de vehículos y el contador para el número progresivo
    def __init__(self):
        self.vehiculos = []
        self.contador = 1

    # Función que permite agregar un nuevo vehículo al garaje
    def agregar_vehiculo(self, placa, marca, propietario, hora_ingreso):

        vehiculo = Vehiculo(
            self.contador,
            placa,
            marca,
            propietario,
            hora_ingreso
        )

        self.vehiculos.append(vehiculo)
        self.contador += 1

    # Función que devuelve la lista de vehículos registrados
    def listar_vehiculos(self):
        return self.vehiculos

    # Función que registra la hora de salida de un vehículo
    def registrar_salida(self, numero, hora_salida):

        for v in self.vehiculos:
            if v.numero == numero:
                v.registrar_salida(hora_salida)
                break

