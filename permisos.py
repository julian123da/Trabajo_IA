from validaciones import validar_menu

def login() -> str:
    """
    Muestra el sistema de inicio de sesión y permite al usuario identificarse como administrador o residente.

    Retorno:
        str: 'admin' si el usuario es administrador, 'residente' si es residente.
    """
    while True:
        op = validar_menu('''
                    ******************************************
                    *                                        *
                    *        SISTEMA DE INICIO DE SESIÓN     *
                    *     "Tu Amigo del Vecindario"          *
                    *                                        *
                    ******************************************
                            [  ◢◤  SEGURIDAD  ◥◣  ]

                    Por favor, identifícate para continuar:

                        1. Ingresar como ADMINISTRADOR
                        2. Ingresar como RESIDENTE
                        3. SALIR DEL SISTEMA

                    ------------------------------------------
                    >>> Selecciona tu perfil (1-3): ''', 1, 3)
        match op:
            case 1:
                if _validar_contrasenia_admin():
                    return 'admin'
            case 2:
                if _validar_contrasenia_residente():
                    return 'residente'
            case 3:
                print('''
                    __________________________________________
                    /                                          \\
                    |     ¡HASTA LUEGO, VECINO!              |
                    |__________________________________________/
                    
                    La sesión se ha cerrado correctamente.
                    Gracias por cuidar de nuestra comunidad.
                    
                    [ ESTADO: SISTEMA FUERA DE LÍNEA ]
                    __________________________________________
                    ''')
                break

def _validar_contrasenia_admin() -> bool:
    """
    Valida la contraseña del administrador.

    Retorno:
        bool: True si la contraseña es correcta, False en caso contrario.
    """
    print("-" * 15)
    print("[ZONA DE ACCESO RESTRINGIDO: ADMIN]")
    print("-" * 15)
    contrasenia = input('Introduce la clave de seguridad para continuar: ')
    if contrasenia == 'admin123':
        print('Acceso concedido. Bienvenido, administrador.')
        return True
    else:
        print('Contraseña incorrecta. Será regresado al menú de ingreso.')
        return False

def _validar_contrasenia_residente() -> bool:
    """
    Valida la contraseña del residente.

    Retorno:
        bool: True si la contraseña es correcta, False en caso contrario.
    """
    print("-" * 15)
    print("[ ÁREA DE RESIDENTES: MI HOGAR ]")
    print("-" * 15)
    contrasenia = input('Introduce la clave de seguridad de residente: ')
    if contrasenia == 'residente123':
        print('Acceso concedido. Bienvenido, residente.')
        return True
    else:
        print('Contraseña incorrecta. Será regresado al menú de ingreso.')
        return False