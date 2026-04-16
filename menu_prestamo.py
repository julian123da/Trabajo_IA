from validaciones import validar_menu
from gestionar_prestamo import (
    guardar_prestamo,
    gestionar_prestamo,
    consultar_prestamo,
    buscar_prestamo,
    listar_prestamo,
    eliminar_prestamo
)
from logs import historial

def menu_prestamo() -> None:
    """
    Muestra el menú de gestión de préstamos y ejecuta las acciones seleccionadas.
    """
    while True:
        op_herramienta = validar_menu('''
                        __________________________________________
                        /                                          \\
                        |         GESTIÓN DE PRÉSTAMOS             |
                        |__________________________________________/
                        
                        Panel de Control de Préstamos:
                        
                            [1] Registrar un nuevo préstamo
                            [2] Gestionar un préstamo existente
                            [3] Consultar tus préstamos
                            [4] Buscar una solicitud de préstamo
                            [5] Ver todas las solicitudes
                            [6] Eliminar solicitudes
                            [7] Salir
                            
                        __________________________________________
                        >>> Selecciona una opción (1-7):''', 1, 7)
        match op_herramienta:
            case 1:
                if guardar_prestamo():
                    historial('Se ha registrado un nuevo préstamo.')
            case 2:
                if gestionar_prestamo():
                    historial('Se ha gestionado un préstamo existente.')
            case 3:
                consultar_prestamo()
            case 4:
                buscar_prestamo()
            case 5:
                listar_prestamo()
            case 6:
                if eliminar_prestamo():
                    historial('Se ha eliminado una solicitud de préstamo.')
            case 7:
                print('Saliendo del menú de préstamos...')
                break