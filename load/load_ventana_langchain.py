from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtCore import QPropertyAnimation
from PyQt5.QtWidgets import QApplication

# --- ¡IMPORTANTE! ---
# Importa la clase desde tu archivo RE-NOMBRADO
try:
    # Asumo que renombraste '1_lmchain.py' a 'lc_1_simple.py'
    # y que está en la carpeta 'modelos'
    from modelos.lc_1_simple import ModeloLangChainSimple
except ImportError:
    print("Error: No se pudo importar 'ModeloLangChainSimple'")
    print("Asegúrate de renombrar '1_lmchain.py' a 'lc_1_simple.py' en la carpeta 'modelos'")
    ModeloLangChainSimple = None


class load_ventana_langchain(QtWidgets.QDialog):
    def __init__(self):
        print("Ventana de LangChain cargada") 
        super().__init__()

        # Le decimos que cargue la interfaz de LangChain
        uic.loadUi("interfaces/ventana_langchain.ui", self)

        # --- Configuración visual (idéntica) ---
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1)
        self.boton_cerrar.clicked.connect(lambda: self.close())
        self.frame_superior.mouseMoveEvent = self.mover_ventana
        self.boton_menu.clicked.connect(self.mover_menu)

        # --- Inicializa solo el primer modelo (que ya funciona) ---
        self.modelo_simple = None
        if ModeloLangChainSimple:
            try:
                self.modelo_simple = ModeloLangChainSimple()
            except Exception as e:
                print(f"Error al inicializar modelo LangChain simple: {e}")
        else:
            print("El modelo simple no se cargará por error de importación.")


        # --- Conecta los 8 BOTONES a las 8 PÁGINAS ---
        # (Esto funciona gracias a tu gran trabajo en Qt Designer)
        try:
            self.boton_lc_1_simple.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_lc_1_simple))
            self.boton_lc_2_sequential.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_lc_2_sequential))
            self.boton_lc_3_simple_seq.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_lc_3_simple_seq))
            self.boton_lc_4_parseo.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_lc_4_parseo))
            self.boton_lc_5_pasos.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_lc_5_pasos))
            self.boton_lc_6_memoria.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_lc_6_memoria))
            self.boton_lc_7_persistencia.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_lc_7_persistencia))
            self.boton_lc_8_rag.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_lc_8_rag))

        except AttributeError as e:
            print(f"ERROR DE CONEXIÓN: {e}")
            print("Asegúrate de que los 'objectName' en Qt Designer coincidan con el código.")
            print("No olvides guardar el archivo .ui")


        # --- Conecta la LÓGICA solo al primer botón "Enviar" ---
        
        # La primera página ('page_lc_1_simple') tiene los widgets
        # 'boton_enviar' y 'input_prompt'. ¡Usaremos esos!
        try:
            # Asumo que tu botón de enviar en la Pág 1 se llama 'boton_enviar'
            self.boton_enviar.clicked.connect(self.ejecutar_lc_1_simple) # <- Lógica del Botón 1
        except AttributeError as e:
             print(f"Error al conectar 'boton_enviar': {e}")
             print("Asegúrate que el botón de Enviar en la página 1 se llame 'boton_enviar'")


    # ---------- Función de LÓGICA (Solo para el botón 1) ----------
    
    def ejecutar_lc_1_simple(self):
        # Usamos los widgets de la *primera* página: 
        # input_prompt y output_response
        user_text = self.input_prompt.text() 
        if not user_text:
            self.output_response.setText("Por favor, escribe un prompt simple.")
            return
        
        if not self.modelo_simple:
            self.output_response.setText("Error: El modelo simple no está cargado. Revisa el renombrado de archivos.")
            return
            
        self.output_response.setText("Pensando con LangChain (Gemini)...")
        #QApplication.processEvents() # Forza la actualización de la UI
        
        try:
            respuesta = self.modelo_simple.get_response(user_text)
            self.output_response.setText(respuesta)
        except Exception as e:
            self.output_response.setText(f"Error en LangChain: {e}")


    # ---------- Mover ventana (Esto se queda igual) ----------
    def mousePressEvent(self, event):
        self.clickPosition = event.globalPos()

    def mover_ventana(self, event):
        if not self.isMaximized():
            if event.buttons() == QtCore.Qt.LeftButton:
                self.move(self.pos() + event.globalPos() - self.clickPosition)
                self.clickPosition = event.globalPos()
                event.accept()
        if event.globalPos().y() <= 20:
            self.showMaximized()
        else:
            self.showNormal()

    # ---------- Animación menú (Esto se queda igual) ----------
    def mover_menu(self):
        if True:
            width = self.frame_lateral.width()
            normal = 0
            if width==0:
                extender = 200
                self.boton_menu.setText("Menú")
            else:
                extender = normal
                self.boton_menu.setText("")
                
            self.animacion = QPropertyAnimation(self.frame_lateral, b'minimumWidth')
            self.animacion.setDuration(300)
            self.animacion.setStartValue(width)
            self.animacion.setEndValue(extender)
            self.animacion.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
            self.animacion.start()