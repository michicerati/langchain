import sys
from PyQt5 import QtWidgets

# Importa tu ventana de MENÚ (la que se abre primero)
from load.load_ventana_manu import Load_ventana_menu
#from load.load_ventana_principal import Load_ventana_principal # O esta, si es tu principal

# ❌ BORRAMOS LA IMPORTACIÓN DE 'ModeloGroq'
# from clases.modelomaingui import ModeloGroq


def main():
    app = QtWidgets.QApplication(sys.argv)
    
    # 1. Muestra tu ventana de menú principal
    # Asegúrate de que 'Load_ventana_menu' es la clase correcta
    ventana_menu = Load_ventana_menu() 
    ventana_menu.show()
    
    # ❌ BORRAMOS LAS LÍNEAS DE PRUEBA QUE CAUSAN EL ERROR
    # modelo = ModeloGroq()
    # modelo.get_response()

    # 2. Ejecuta la aplicación
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()