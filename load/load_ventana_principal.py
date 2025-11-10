from PyQt5 import QtWidgets,uic

class load_ventana_principal(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        #Carga la interfaz gráfica
        uic.loadUi("interfaces/ventana_principal.ui",self)
        #Maximiza la ventana al iniciar
        self.showMaximized()

        self.actionBasicos.triggered.connect(self.cerrarVentana)
        self.actionSalir.triggered.connect(self.cerrarVentana)
    
    def cerrarVentana(self):
        self.close()
  