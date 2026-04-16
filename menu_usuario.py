from validaciones import validar_menu
from gestionar_usuario import (
    guardar_usuario,
    actualizar_usuario,
    listar_usuario,
    buscar_usuario,
    eliminar_usuario
)
from logs import historial

def menu_usuario() -> None:
    """
    Muestra el menú de gestión de usuarios y ejecuta las acciones seleccionadas.
    """
    while True:
        op_herramienta = validar_menu('''
                    __________________________________________
                    /                                          \\
                    |       DIRECTORIO: GESTIÓN DE USUARIOS     |
                    |__________________________________________/
                    
                    Administración de Miembros del Vecindario:
                    
                        [1]  Registrar nuevo usuario
                        [2]  Actualizar datos existentes
                        [3]  Listar todos los residentes
                        [4]  Buscar usuario específico
                        [5]  Eliminar del sistema
                        [6]  Volver al menú anterior
                        
                    __________________________________________
                    >>> Selecciona una gestión (1-6):''', 1, 6)
        match op_herramienta:
            case 1:
                if guardar_usuario():
                    historial('Se ha creado un nuevo usuario.')
            case 2:
                if actualizar_usuario():
                    historial('Se ha actualizado un usuario.')
            case 3:
                listar_usuario()
            case 4:
                buscar_usuario()
            case 5:
                if eliminar_usuario():
                    historial('Se ha eliminado un usuario.')
            case 6:
                print('Volviendo al menú anterior...')
                break