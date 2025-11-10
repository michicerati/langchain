from PyQt5 import QtWidgets, uic, QtCore
from PyQt5.QtCore import QPropertyAnimation

# ⬇️ 1. IMPORTAMOS LAS CLASES, NO LAS FUNCIONES 'run...'
from clases.modelomaingui import ModeloGroq
# Asumo que las otras clases se llaman así:
from clases.modelohistorial import ModeloHistorial
from clases.modelohistoriallimit import ModeloHistorialLimit


class load_ventana_modelos_basicos(QtWidgets.QDialog):
    def __init__(self):
        print("Ventana de modelos básicos cargada")
        super().__init__()

        uic.loadUi("interfaces/ventana_modelos_basicos.ui", self)
        
        # ⬇️ 2. CREAMOS INSTANCIAS DE TUS MODELOS
        # Ahora la ventana "posee" los modelos y puede usarlos cuando quiera
        try:
            self.modelo_gui = ModeloGroq()
            self.modelo_historial = ModeloHistorial()
            self.modelo_historial_limit = ModeloHistorialLimit()
            print("Modelos de IA cargados correctamente.")
        except Exception as e:
            print(f"Error al cargar modelos: {e}")
            # Si falla, mostramos el error en *todos* los campos de respuesta
            self.output_response.setText(f"Error al cargar modelo: {e}")
            self.output_response_2.setText(f"Error al cargar modelo: {e}")
            self.output_response_3.setText(f"Error al cargar modelo: {e}")


        # Configuración visual
        self.setWindowFlag(QtCore.Qt.FramelessWindowHint)
        self.setWindowOpacity(1)

        # Botón cerrar
        self.boton_cerrar.clicked.connect(lambda: self.close())

        # Mover ventana
        self.frame_superior.mouseMoveEvent = self.mover_ventana

        # Menú lateral
        self.boton_menu.clicked.connect(self.mover_menu)

        # Cambiar páginas (Esto estaba perfecto)
        self.boton_prompt.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_prompt))
        self.boton_memoria.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_memoria))
        self.boton_chat.clicked.connect(lambda: self.stackedWidget.setCurrentWidget(self.page_chat))

        # ⬇️ 3. CONECTAMOS A LAS NUEVAS FUNCIONES DE LA CLASE
        # Usando los nombres de tu captura de Designer
        
        # Page Chat -> boton_enviar_3, input_prompt_3, output_response_3
        self.boton_enviar_3.clicked.connect(self.ejecutar_chat_gui) 
        
        # Page Memoria -> boton_enviar, input_prompt, output_response
        self.boton_enviar.clicked.connect(self.ejecutar_chat_historial) 
        
        # Page Prompt -> boton_enviar_2, input_prompt_2, output_response_2
        self.boton_enviar_2.clicked.connect(self.ejecutar_chat_historial_limit)


    # ---------- FUNCIONES DE LÓGICA INTEGRADAS ----------
    
    def ejecutar_chat_gui(self):
        # 1. Obtenemos el texto del input de la página "Chat"
        texto_usuario = self.input_prompt_3.text()
        
        if not texto_usuario:
            self.output_response_3.setText("Por favor, escribe algo.")
            return

        try:
            # 2. Mostramos "Pensando..."
            self.output_response_3.setText("Pensando...")
            QtCore.QCoreApplication.processEvents() # Forzamos actualización de la UI

            # 3. Llamamos al modelo
            respuesta_modelo = self.modelo_gui.get_response(texto_usuario)
            
            # 4. Mostramos la respuesta
            self.output_response_3.setText(respuesta_modelo)
            
            # 5. Limpiamos el input
            self.input_prompt_3.clear()

        except Exception as e:
            self.output_response_3.setText(f"Error: {e}")

    
    def ejecutar_chat_historial(self):
        # 1. Obtenemos el texto del input de la página "Memoria"
        texto_usuario = self.input_prompt.text()
        
        if not texto_usuario:
            self.output_response.setText("Por favor, escribe algo.")
            return

        try:
            # 2. Mostramos "Pensando..."
            self.output_response.setText("Pensando...")
            QtCore.QCoreApplication.processEvents() 

            # 3. Llamamos al modelo
            respuesta_modelo = self.modelo_historial.get_response(texto_usuario)
            
            # 4. Mostramos la respuesta
            self.output_response.setText(respuesta_modelo)
            
            # 5. Limpiamos el input
            self.input_prompt.clear()

        except Exception as e:
            self.output_response.setText(f"Error: {e}")
    
    def ejecutar_chat_historial_limit(self):
        # 1. Obtenemos el texto del input de la página "Prompt"
        texto_usuario = self.input_prompt_2.text()
        
        if not texto_usuario:
            self.output_response_2.setText("Por favor, escribe algo.")
            return

        try:
            # 2. Mostramos "Pensando..."
            self.output_response_2.setText("Pensando...")
            QtCore.QCoreApplication.processEvents() 

            # 3. Llamamos al modelo
            respuesta_modelo = self.modelo_historial_limit.get_response(texto_usuario)
            
            # 4. Mostramos la respuesta
            self.output_response_2.setText(respuesta_modelo)
            
            # 5. Limpiamos el input
            self.input_prompt_2.clear()

        except Exception as e:
            self.output_response_2.setText(f"Error: {e}")


    # ---------- Mover ventana (Esto estaba perfecto) ----------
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


    # ---------- Animación menú (Esto estaba perfecto) ----------
    def mover_menu(self):
        width = self.frame_lateral.width()
        normal = 0
        if width == 0:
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
        
        self.animacionb = QPropertyAnimation(self.boton_menu, b'minimumWidth')
        self.animacionb.setStartValue(self.boton_menu.width())
        self.animacionb.setEndValue(extender)
        self.animacionb.setEasingCurve(QtCore.QEasingCurve.InOutQuart)
        self.animacionb.start()