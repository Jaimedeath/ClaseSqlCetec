🔗 Descarga del proyecto
Descarguen el proyecto desde el siguiente repositorio de GitHub:
👉 https://github.com/Jaimedeath/ClaseSqlCetec
Pueden descargarlo como ZIP y descomprimirlo en su computadora.

 Instrucciones paso a paso
1️⃣ Leer el código con calma
Revisen todo el código del proyecto.
Incluye el primer ejercicio que hicimos como evaluación.
Se agregaron:
Observaciones para repetir el ciclo cuando termina de agregar un usuario.
Comentarios línea por línea explicando qué hace cada parte del código.
La idea es que comprendan la lógica, no solo que funcione.


2️⃣ Frontend y conexión ya incluidos
El proyecto ya incluye:
HTML
CSS
Conexión a la base de datos
Dentro del código encontrarán explicaciones detalladas para entender cómo se relaciona todo.




3️⃣ Instalar MySQL
Si aún no tienen MySQL instalado:
👉 Descárguenlo desde el sitio oficial:
https://dev.mysql.com/downloads/installer/
📌 Pasos generales:
Instalar MySQL
Configurar la contraseña del usuario root
Crear la base de datos del proyecto
Conectar la base de datos en el archivo correspondiente (db.py)
Codigo DB:
CREATE DATABASE sistemas;
USE sistemas;

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(50),
    correo VARCHAR(50)
);

INSERT INTO usuarios (nombre, correo)
VALUES ('Juan', 'juan@test.com');

SELECT * FROM usuarios;
🟢 Si no saben cómo hacerlo, no se preocupen
Con confianza mándenme mensaje y los apoyo durante la configuración.

4️⃣ Crear el entorno virtual (VENV)
Ubíquense en la carpeta donde descomprimieron el proyecto.
Ahí mismo creen y activen su entorno virtual (VENV).
Todo debe instalarse dentro del VENV, no fuera.
Crear entorno:
-python -m venv venv    
Ejecutar:
venv\Scripts\activate

5️⃣ Instalar Flask
Dentro del entorno virtual:
Instalen Flask
Verifiquen que no haya errores
Esto permitirá correr el backend del proyecto.
Dentro del entorno VENV ejecutas:
pip install flask
Ejecutar proyecto:
python main.py

6️⃣ Ejecutar el proyecto
Si todo está correctamente configurado:
Estar dentro del VENV
Ejecutar el comando:
python main.py
Abrir el navegador y entrar a:
👉 http://127.0.0.1:5000

✅ Resultado esperado
Verán la página funcionando en el navegador
Podrán:
Crear usuarios
Guardarlos en MySQL
Ver cómo la base de datos se actualiza en tiempo real

🎯 Objetivo de la actividad
Entender cómo se conecta:


Python


Flask


HTML/CSS


MySQL


Ver un flujo real de un sistema web


Perderle el miedo al backend 💪
