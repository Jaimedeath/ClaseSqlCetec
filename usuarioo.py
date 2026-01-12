# Definición de la clase Usuario
# Una clase es un molde para crear objetos
class Usuario:
    
    # Constructor de la clase
    # __init__ se ejecuta automáticamente al crear un objeto
    def __init__(self, nombre, correo):
        
        # self.nombre guarda el nombre dentro del objeto
        self.nombre = nombre
        
        # self.correo guarda el correo dentro del objeto
        self.correo = correo

    # Método para mostrar la información del usuario
    # Un método es una función que pertenece a la clase
    def mostrar_info(self):
        
        # Imprime un título con salto de línea
        print("\n Información del usuario")
        
        # Muestra el nombre almacenado en el objeto
        print(f"Nombre : {self.nombre}")
        
        # Muestra el correo almacenado en el objeto
        print(f"Correo : {self.correo}")


# -------- PROGRAMA PRINCIPAL --------
# Aquí comienza la ejecución principal del programa

# Bucle infinito que permite repetir el proceso
# Se romperá solo cuando usemos break
while True:
    
    # Mensaje que indica el inicio del registro
    print("\n Crear nuevo usuario")

    # Solicita el nombre al usuario por teclado
    # input() recibe texto
    # .strip() elimina espacios al inicio y al final
    nombre = input("Ingresa el nombre: ").strip()
    
    # Solicita el correo al usuario
    # .strip() evita errores por espacios accidentales
    correo = input("Ingresa el correo: ").strip()

    # Validación básica de los datos ingresados
    # Verifica que ningún campo esté vacío
    if nombre == "" or correo == "":
        
        # Mensaje de error si falta algún dato
        print(" Error: El nombre y el correo no pueden estar vacíos")
    else:
        
        # Se crea un objeto Usuario usando la clase
        usuario = Usuario(nombre, correo)
        
        # Confirmación de creación exitosa
        print("\n Usuario creado correctamente")
        
        # Llamada al método del objeto para mostrar datos
        usuario.mostrar_info()

    # Pregunta al usuario si desea repetir el proceso
    continuar = input("\n¿Deseas agregar otro usuario? (s/n): ").strip().lower()
    # .lower() convierte la respuesta a minúsculas para evitar errores

    # Condición para salir del bucle
    # Si la respuesta no es "s", el programa termina
    if continuar != "s":
        
        # Mensaje de despedida
        print("\n Programa finalizado")
        
        # break rompe el ciclo while y finaliza el programa
        break
