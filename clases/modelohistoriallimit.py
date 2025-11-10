import google.generativeai as genai

# ¡¡CUIDADO!! Esta es tu API key. 
# La vi en tu captura. NO compartas esta clave con nadie.
API_KEY_GEMINI = "AIzaSyCAos_TMUplUd1tC68-B8C8o_qy6NXWOw0" 
MAX_HISTORIAL = 10 # Límite de 10 mensajes (5 de ida, 5 de vuelta)

class ModeloHistorialLimit:
    def __init__(self):
        print("Inicializando ModeloHistorialLimit (con Gemini)...")
        try:
            genai.configure(api_key=API_KEY_GEMINI)
            model = genai.GenerativeModel('gemini-2.5-flash')
            
            # Inicia una sesión de chat para manejar el historial
            self.chat = model.start_chat(history=[])
            print("Cliente Gemini y chat creados.")
            
        except Exception as e:
            print(f"Error al inicializar Gemini: {e}")
            self.chat = None

    def get_response(self, prompt_usuario):
        """
        Esta función recibe un prompt de la UI, lo envía a Gemini,
        y devuelve solo la respuesta de texto.
        """
        if not self.chat:
            return "Error: El cliente Gemini no está inicializado."
        
        print(f"Recibido prompt (gemini-limit): {prompt_usuario}")
        
        try:
            # 1. Envía el mensaje al chat
            response = self.chat.send_message(prompt_usuario)
            
            respuesta = response.text
            
            # 2. APLICAR EL LÍMITE
            # El historial 'self.chat.history' se actualiza solo
            # con el mensaje del usuario y la respuesta del modelo.
            while len(self.chat.history) > MAX_HISTORIAL:
                # Borra el mensaje de usuario más antiguo (índice 0)
                self.chat.history.pop(0) 
                # Borra el mensaje de asistente más antiguo (ahora índice 0)
                self.chat.history.pop(0)
            
            print(f"Respuesta generada (gemini-limit): {respuesta[:50]}...")
            return respuesta
        
        except Exception as e:
            print(f"Error en la llamada a la API de Gemini: {e}")
            return f"Error de API: {e}"