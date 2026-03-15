# Clase que representa un vehículo dentro del sistema de gestión de garaje
# Define la estructura de los datos que tendrá cada vehículo registrado.
class Vehiculo:

    # Constructor de la clase
    # Inicializa los atributos principales del vehículo
    def __init__(self, numero, placa, marca, propietario, hora_ingreso):
        self.numero = numero
        self.placa = placa
        self.marca = marca
        self.propietario = propietario
        self.hora_ingreso = hora_ingreso
        self.hora_salida = ""

    # Función que registra la hora de salida del vehículo
    def registrar_salida(self, hora_salida):
        self.hora_salida = hora_salida

    # Función que convierte los datos del vehículo en una lista
    # Para poder mostrarlos en la tabla de la interfaz gráfica
    def to_list(self):
        return [
            self.numero,
            self.placa,
            self.marca,
            self.propietario,
            self.hora_ingreso,
            self.hora_salida
        ]
