from gestionar_json import cargar, guardar, generar_id
from gestionar_usuario import listar_usuario, validar_usuario
from gestionar_herramienta import listar_herramienta, validar_herramienta
from validaciones import validar_entero, validar_menu
from transformaciones import solicitar_fecha_inicio, gestionar, rechazar
from datetime import timedelta
from typing import List, Dict, Optional

NOMBRE_ARCHIVO = 'prestamos.json'
ESTADO_EN_PROCESO = 'En proceso'
ESTADO_GESTIONADO = 'Gestionado'
ESTADO_RECHAZADO = 'Rechazado'

def guardar_prestamo() -> bool:
    """
    Guarda un nuevo préstamo en el archivo JSON.

    Retorno:
        bool: True si se guardó correctamente, False en caso de error.
    """
    try:
        registros = cargar(NOMBRE_ARCHIVO)
        diccionario = {
            'id': generar_id(registros),
            'usuario': _seleccionar_usuario(),
            'herramienta': _seleccionar_herramienta(),
            'cantidad': _validar_cantidad(),
            'fecha_inicio': str(solicitar_fecha_inicio()),
            'fecha_final': str(_calcular_fecha_final()),
            'estado': ESTADO_EN_PROCESO,
            'observaciones': 'Pendiente'
        }
        registros.append(diccionario)
        guardar(NOMBRE_ARCHIVO, registros)
        print('DATOS GUARDADOS CORRECTAMENTE!')
        print(f'SU ID ES {diccionario["id"]}, POR FAVOR GUARDELO PARA HACER SEGUIMIENTO')
        return True
    except Exception as e:
        print(f'Error al guardar el préstamo: {e}')
        return False

def listar_prestamo() -> List[Dict]:
    """
    Lista todos los préstamos almacenados en el archivo JSON.

    Retorno:
        List[Dict]: Lista de préstamos.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No hay préstamos registrados.')
        return []

    for elemento in registros:
        _imprimir_prestamo(elemento)
    return registros

def buscar_prestamo() -> Optional[Dict]:
    """
    Busca un préstamo por su ID.

    Retorno:
        Optional[Dict]: Diccionario con los datos del préstamo si se encuentra, None en caso contrario.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede buscar porque no hay registros.')
        return None

    id_prestamo = validar_entero('Ingrese el ID del préstamo a buscar: ')
    for elemento in registros:
        if elemento['id'] == id_prestamo:
            _imprimir_prestamo(elemento)
            return elemento

    print(f'NO SE ENCONTRÓ EL ID: {id_prestamo}')
    return None

def gestionar_prestamo() -> bool:
    """
    Gestiona un préstamo existente, permitiendo aceptarlo o rechazarlo.

    Retorno:
        bool: True si se gestionó correctamente, False en caso de error.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede gestionar porque no hay registros.')
        return False

    listar_prestamo()
    id_prestamo = validar_entero('Ingrese el ID del préstamo a gestionar: ')
    for elemento in registros:
        if elemento['id'] == id_prestamo:
            opcion = validar_menu('''
                Seleccione qué opción desea realizar con el préstamo:
                1. Gestionar
                2. Rechazar
            ''', 1, 2)
            if opcion == 1:
                gestionar(elemento['herramienta']['id'], elemento)
                elemento['estado'] = ESTADO_GESTIONADO
            elif opcion == 2:
                rechazar(elemento)
                elemento['estado'] = ESTADO_RECHAZADO
            guardar(NOMBRE_ARCHIVO, registros)
            print('Préstamo gestionado correctamente.')
            return True

    print(f'NO SE ENCONTRÓ EL ID: {id_prestamo}')
    return False

def eliminar_prestamo() -> bool:
    """
    Elimina un préstamo existente por su ID.

    Retorno:
        bool: True si se eliminó correctamente, False en caso de error.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede eliminar porque no hay registros.')
        return False

    listar_prestamo()
    id_prestamo = validar_entero('Ingrese el ID del préstamo a eliminar: ')
    for elemento in registros:
        if elemento['id'] == id_prestamo:
            registros.remove(elemento)
            guardar(NOMBRE_ARCHIVO, registros)
            print(f'Préstamo con ID {id_prestamo} eliminado correctamente.')
            return True

    print(f'NO SE ENCONTRÓ EL ID: {id_prestamo}')
    return False

# Funciones auxiliares
def _seleccionar_usuario() -> Dict:
    """
    Permite seleccionar un usuario válido.

    Retorno:
        Dict: Diccionario con los datos del usuario seleccionado.
    """
    listar_usuario()
    id_usuario = validar_entero('Ingrese el ID del usuario: ')
    while not validar_usuario(id_usuario):
        id_usuario = validar_entero('Error, usuario no encontrado. Intente nuevamente: ')
    return validar_usuario(id_usuario)

def _seleccionar_herramienta() -> Dict:
    """
    Permite seleccionar una herramienta válida.

    Retorno:
        Dict: Diccionario con los datos de la herramienta seleccionada.
    """
    listar_herramienta()
    id_herramienta = validar_entero('Ingrese el ID de la herramienta: ')
    while not validar_herramienta(id_herramienta):
        id_herramienta = validar_entero('Error, herramienta no encontrada. Intente nuevamente: ')
    return validar_herramienta(id_herramienta)

def _validar_cantidad() -> int:
    """
    Valida que la cantidad ingresada sea mayor a 0.

    Retorno:
        int: Cantidad validada.
    """
    cantidad = validar_entero('Ingrese la cantidad de herramientas a solicitar: ')
    while cantidad <= 0:
        cantidad = validar_entero('Error, la cantidad debe ser mayor a 0. Intente nuevamente: ')
    return cantidad

def _calcular_fecha_final() -> timedelta:
    """
    Calcula la fecha final del préstamo.

    Retorno:
        timedelta: Fecha final calculada.
    """
    dias = validar_entero('Ingrese la cantidad de días a usar la herramienta: ')
    return solicitar_fecha_inicio() + timedelta(days=dias)

def _imprimir_prestamo(prestamo: Dict) -> None:
    """
    Imprime los detalles de un préstamo.

    Parámetros:
        prestamo (Dict): Diccionario con los datos del préstamo.
    """
    print(f'''
        ****************************
        ID:             {prestamo['id']}
        Usuario:        {prestamo['usuario']['nombre']}
        Herramienta:    {prestamo['herramienta']['nombre']}
        Fecha Inicio:   {prestamo['fecha_inicio']}
        Fecha Entrega:  {prestamo['fecha_final']}
        Cantidad:       {prestamo['cantidad']}
        Estado:         {prestamo['estado']}
        Observaciones:  {prestamo['observaciones']}
    ''')