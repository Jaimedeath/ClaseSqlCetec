# Importa la función conectar desde el archivo db.py
# Esta función se encarga de abrir la conexión a la base de datos
from db import conectar


# Definición de la clase UsuarioDB
# Esta clase se encarga SOLO de hablar con la base de datos
class UsuarioDB:
    
    # Método para guardar un usuario en la base de datos
    # Recibe un objeto usuario (con nombre y correo)
    def guardar(self, usuario):
        
        # Abre una conexión con la base de datos
        conexion = conectar()
        
        # Crea un cursor
        # El cursor es el que ejecuta las instrucciones SQL
        cursor = conexion.cursor()
        
        # Instrucción SQL para insertar un nuevo registro
        # %s son espacios reservados para los datos
        sql = "INSERT INTO usuarios (nombre, correo) VALUES (%s, %s)"
        
        # Valores que se van a insertar en la tabla
        # Se toman del objeto usuario
        valores = (usuario.nombre, usuario.correo)
        
        # Ejecuta la instrucción SQL con los valores indicados
        cursor.execute(sql, valores)
        
        # Guarda los cambios definitivamente en la base de datos
        conexion.commit()
        
        # Cierra la conexión para liberar recursos
        conexion.close()


    # Método para obtener todos los usuarios de la base de datos
    def obtener_todos(self):
        
        # Abre una nueva conexión con la base de datos
        conexion = conectar()
        
        # Crea un cursor para ejecutar la consulta
        cursor = conexion.cursor()
        
        # Ejecuta la consulta SQL para obtener todos los usuarios
        cursor.execute("SELECT nombre, correo FROM usuarios")
        
        # Obtiene todos los registros encontrados
        # Se guardan como una lista de tuplas
        usuarios = cursor.fetchall()
        
        # Cierra la conexión con la base de datos
        conexion.close()
        
        # Regresa la lista de usuarios al programa principal
        return usuarios
