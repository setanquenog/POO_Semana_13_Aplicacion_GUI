# Importación de la biblioteca Tkinter para crear la ventana principal
import tkinter as tk
# Importación de la clase que contiene la interfaz gráfica del sistema
from ui.app_tkinter import GarajeApp

# Función principal que inicia la aplicación
def main():
    # Creación de la ventana principal del programa
    root = tk.Tk()
    app = GarajeApp(root)
    root.mainloop()

# Verifica que el archivo se ejecute como programa principal
if __name__ == "__main__":
    main()

