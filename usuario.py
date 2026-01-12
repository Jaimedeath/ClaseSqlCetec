# usuario.py
# Este archivo sirve para definir cómo es un usuario
# NO ejecuta nada por sí solo, solo define la estructura

# Definición de la clase Usuario
class Usuario:
    # Una clase es como un molde o plantilla
    # A partir de este molde se crean usuarios reales

    def __init__(self, nombre, correo):
        # Este método se llama constructor
        # Se ejecuta automáticamente cuando se crea un usuario
        
        # Guarda el nombre recibido dentro del usuario
        self.nombre = nombre
        
        # Guarda el correo recibido dentro del usuario
        self.correo = correo