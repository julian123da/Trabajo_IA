from validaciones import validar_menu
from gestionar_prestamo import guardar_prestamo, listar_prestamo
from logs import historial

def menu_prestamo_residente() -> None:
    """
    Muestra el menú de gestión de préstamos para residentes y ejecuta las acciones seleccionadas.
    """
    while True:
        op_herramienta = validar_menu('''
                        __________________________________________
                        /                                          \\
                        |       ÁREA RESIDENTE: MIS PRÉSTAMOS      |
                        |__________________________________________/
                        
                        ¿En qué podemos ayudarte hoy?
                        
                            [1]  Solicitar un nuevo préstamo
                            [2]  Consultar el estado de mis préstamos
                            [3]  Volver al menú anterior
                            
                        __________________________________________
                        >>> Selecciona una opción (1-3):''', 1, 3)
        match op_herramienta:
            case 1:
                if guardar_prestamo():
                    historial('Un residente ha solicitado un nuevo préstamo.')
            case 2:
                listar_prestamo()
            case 3:
                print('Volviendo al menú anterior...')
                break