from PyQt5 import QtWidgets, uic

# --- 1. AÑADE LA IMPORTACIÓN DE LA VENTANA BÁSICOS ---
from load.load_ventana_modelos_basicos import load_ventana_modelos_basicos
# --- 1. AÑADE LA IMPORTACIÓN DE LA VENTANA LANGCHAIN (¡NUEVA!) ---
from load.load_ventana_langchain import load_ventana_langchain

class Load_ventana_menu(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Cargar la interfaz UI
        uic.loadUi("interfaces/ventana_principal.ui", self)
        # Maximizar la ventana
        self.showMaximized()
        
        # Crear las conexiones para los eventos del menu
        self.actionBasicos.triggered.connect(self.abrirVentanaBasicos)
        # --- 3. ESTA LÍNEA YA LA TENÍAS (¡Perfecto!) ---
        self.actionLanChanin.triggered.connect(self.abrirVentanaLangchain)
        self.actionSalir.triggered.connect(self.cerrarVentana)
        
    def abrirVentanaBasicos(self):
        # Esta ya la tenías, pero la ventana se cierra sola.
        # Es mejor guardarla en 'self'
        self.ventana_basicos = load_ventana_modelos_basicos()
        self.ventana_basicos.show() # Usamos .show() para dialogos, no .exec_()

    # --- 2. RELLENA ESTA FUNCIÓN (¡NUEVA!) ---
    def abrirVentanaLangchain(self):
        # Guardamos la ventana en 'self' para que no se cierre sola
        self.ventana_lc = load_ventana_langchain()
        self.ventana_lc.show()

    def cerrarVentana(self):
        self.close()