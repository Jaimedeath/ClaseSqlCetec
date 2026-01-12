# Importa el módulo mysql.connector
# Este módulo permite que Python se conecte a una base de datos MySQL
import mysql.connector

# Definición de la función conectar
# Una función sirve para reutilizar código sin repetirlo
def conectar():
    
    # return significa "regresa algo"
    # En este caso, regresa una conexión a la base de datos
    return mysql.connector.connect(
        
        # Dirección del servidor de base de datos
        # "localhost" significa que la base de datos está en esta misma computadora
        host="localhost",
        
        # Usuario de MySQL con permisos para acceder a la base de datos
        user="root",
        
        # Contraseña del usuario de MySQL
        password="Adm50973",
        
        # Nombre de la base de datos a la que nos queremos conectar
        database="sistemas"
    )
