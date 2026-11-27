# Creamos un error para cuando la edad es menor de 18.
class AgetooSmallError(Exception):
    def __init__(self, age, threshold=18):
        # Guardamos la edad ingresada y la edad mínima permitida.
        self.age = age
        self.threshold = threshold
        message = f"Age {age} is below the allowed threshold of {threshold}"
        super().__init__(message)


# Creamos otro error para cuando la edad es mayor de 120.
class AgeTooLargeError(Exception):
    def __init__(self, age):
        message = f"Age {age} is over 120"
        super().__init__(message)


def check_age(age):# Creamos una función para comprobar si la edad es válida.
    if age < 18:
        raise AgetooSmallError(age)# Si la edad es menor de 18, se genera el primer error.

    if age > 120:    # Si la edad es mayor de 120, se genera el segundo error.
        raise AgeTooLargeError(age)

    print("Access granted") # Si la edad es válida, se permite el acceso.


try:
    age = int(input("Enter your age: "))  # Le pedimos al usuario que ingrese su edad.

    check_age(age)# Llamamos a la función para comprobar la edad.

except AgetooSmallError as err:# Controlamos el error cuando la edad es menor de 18.
    print(f"Custom exception caught: {err}")

except AgeTooLargeError as err:# Controlamos el error cuando la edad es mayor de 120.
    print(f"Custom exception caught: {err}")

except ValueError:# Mostramos un mensaje si el usuario no ingresa un número entero.
    print("Error: Please enter a valid integer")

finally:# Este mensaje se muestra siempre, aunque ocurra un error.
    print("Code processing finished!")