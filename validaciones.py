def validar_entero(mensaje: str) -> int:
    """
    Solicita al usuario un número entero positivo.

    Parámetros:
        mensaje (str): Mensaje que se muestra al usuario.

    Retorno:
        int: Número entero positivo ingresado por el usuario.
    """
    while True:
        try:
            dato = int(input(mensaje))
            while dato <= 0:
                dato = int(input('Error. Ingrese un número entero positivo: '))
            return dato
        except ValueError:
            print('Error, solo se admiten números enteros.')

def validar_decimales(mensaje: str) -> float:
    """
    Solicita al usuario un número decimal positivo.

    Parámetros:
        mensaje (str): Mensaje que se muestra al usuario.

    Retorno:
        float: Número decimal positivo ingresado por el usuario.
    """
    while True:
        try:
            dato = float(input(mensaje))
            while dato <= 0:
                dato = float(input('Error. Ingrese un número decimal positivo: '))
            return dato
        except ValueError:
            print('Error, solo se admiten números decimales.')

def validar_texto(mensaje: str, cantidad_minima: int, cantidad_maxima: int) -> str:
    """
    Solicita al usuario una cadena de texto dentro de un rango de longitud.

    Parámetros:
        mensaje (str): Mensaje que se muestra al usuario.
        cantidad_minima (int): Longitud mínima permitida para el texto.
        cantidad_maxima (int): Longitud máxima permitida para el texto.

    Retorno:
        str: Cadena de texto válida ingresada por el usuario.
    """
    while True:
        try:
            dato = input(mensaje).strip()
            caracteres = len(dato)
            if cantidad_minima <= caracteres <= cantidad_maxima:
                return dato
            else:
                print(f'Error. El texto debe tener entre {cantidad_minima} y {cantidad_maxima} caracteres.')
        except Exception:
            print('Error, solo se admite texto.')

def validar_menu(mensaje: str, minimo: int, maximo: int) -> int:
    """
    Solicita al usuario una opción dentro de un rango válido.

    Parámetros:
        mensaje (str): Mensaje que se muestra al usuario.
        minimo (int): Valor mínimo permitido.
        maximo (int): Valor máximo permitido.

    Retorno:
        int: Opción válida seleccionada por el usuario.
    """
    while True:
        try:
            op = validar_entero(mensaje)
            if minimo <= op <= maximo:
                return op
            else:
                print(f'Error. Seleccione una opción entre {minimo} y {maximo}.')
        except Exception:
            print('Error al validar la opción del menú.')