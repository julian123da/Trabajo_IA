from validaciones import validar_menu
from gestionar_consultas import (
    stock_minimo,
    activos_completados,
    historial_usuarios,
    herramienta_mas_usada,
    usuario_mas_usado
)

def menu_reportes() -> None:
    """
    Muestra el menú de reportes y consultas generales, y ejecuta las acciones seleccionadas por el usuario.
    """
    while True:
        op_herramienta = validar_menu('''
            __________________________________________
            /                                          \\
            |       REPORTE Y CONSULTAS GENERALES      |
            |__________________________________________/
            
            Filtros de información disponibles:
            
                [1]  Stock mínimo (Baja disponibilidad)
                [2]  Solicitudes en proceso / completadas
                [3]  Buscar solicitudes por usuario
                [4]  Herramientas más usadas
                [5]  Usuarios con más préstamos
                [6]  Volver al menú anterior
                
            __________________________________________
            >>> Selecciona el reporte a generar (1-6):''', 1, 6)

        match op_herramienta:
            case 1:
                print('Generando reporte de herramientas con stock mínimo...')
                stock_minimo()
            case 2:
                print('Generando reporte de solicitudes en proceso o completadas...')
                activos_completados()
            case 3:
                print('Generando historial de solicitudes por usuario...')
                historial_usuarios()
            case 4:
                print('Generando reporte de herramientas más usadas...')
                herramienta_mas_usada()
            case 5:
                print('Generando reporte de usuarios con más préstamos...')
                usuario_mas_usado()
            case 6:
                print('Volviendo al menú anterior...')
                break