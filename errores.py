# Este error ocurre cuando intentamos convertir un texto a un número.
try:
    numero = int("hola")
except ValueError:
    # Mostramos un mensaje cuando el valor no es válido.
    print("Error: Debes ingresar un número.")


# Este error ocurre cuando intentamos sumar un número con un texto.
try:
    resultado = 10 + "5"
except TypeError:
    # Mostramos un mensaje indicando que no se pueden sumar.
    print("Error: No puedes sumar un número y un texto.")


# En este ejemplo intentamos dividir un número entre cero.
try:
    resultado = 10 / 0
except ZeroDivisionError:
    # Mostramos un mensaje porque no se puede dividir entre cero.
    print("Error: No se puede dividir entre cero.")


# Creamos una lista con tres números.
try:
    numeros = [10, 20, 30]
    # Intentamos acceder a una posición que no existe.
    print(numeros[5])
except IndexError:
    print("Error: La posición no existe.")


# Creamos un diccionario con los datos de un estudiante.
try:
    estudiante = {"nombre": "Juan", "edad": 20}
    # Intentamos buscar un dato que no está en el diccionario.
    print(estudiante["calificacion"])
except KeyError:
    print("Error: La clave no existe.")