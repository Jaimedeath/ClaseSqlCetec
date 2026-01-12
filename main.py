# Importa las herramientas necesarias de Flask
# Flask: crea la aplicación web
# render_template: muestra páginas HTML
# request: recibe datos enviados desde formularios
# redirect: redirige a otra página
from flask import Flask, render_template, request, redirect

# Importa la clase Usuario (el molde del usuario)
from usuario import Usuario

# Importa la clase UsuarioDB (manejo de base de datos)
from usuario_db import UsuarioDB


# Crea la aplicación Flask
# __name__ le dice a Flask dónde inicia el programa
app = Flask(__name__)

# Crea un objeto para manejar la base de datos
db = UsuarioDB()


# Ruta principal del sitio web
# Esta ruta se ejecuta cuando alguien entra a http://localhost:5000/
@app.route("/")
def index():
    
    # Obtiene todos los usuarios guardados en la base de datos
    usuarios = db.obtener_todos()
    
    # Envía la lista de usuarios al archivo HTML (clase.html)
    return render_template("clase.html", usuarios=usuarios)


# Ruta para guardar un usuario
# Solo acepta datos enviados por formulario (POST)
@app.route("/guardar", methods=["POST"])
def guardar():
    
    # Obtiene el nombre enviado desde el formulario HTML
    nombre = request.form["nombre"]
    
    # Obtiene el correo enviado desde el formulario HTML
    correo = request.form["correo"]

    # Crea un objeto Usuario con los datos recibidos
    usuario = Usuario(nombre, correo)

    # Guarda el usuario en la base de datos
    db.guardar(usuario)

    # Redirige al usuario nuevamente a la página principal
    return redirect("/")


# Este bloque asegura que el programa se ejecute correctamente
# Solo se ejecuta si este archivo es el principal
if __name__ == "__main__":
    
    # Inicia el servidor web
    # debug=True permite ver errores fácilmente mientras se aprende
    app.run(debug=True)
