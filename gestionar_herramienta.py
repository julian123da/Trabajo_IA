from gestionar_json import cargar, guardar, generar_id
from validaciones import validar_menu, validar_entero, validar_texto
from gestionar_categoria import validar_categoria, listar_categoria
from transformaciones import transformar_estado
from typing import List, Dict, Optional

# Constante para el archivo de herramientas
NOMBRE_ARCHIVO = 'herramientas.json'

def guardar_herramienta() -> bool:
    """
    Guarda una nueva herramienta en el archivo JSON.

    Retorno:
        bool: True si se guardó correctamente, False en caso de error.
    """
    try:
        registros = cargar(NOMBRE_ARCHIVO)
        diccionario = {
            'id': generar_id(registros),
            'nombre': validar_texto('Ingrese el nombre: ', 1, 20),
            'categoria': _seleccionar_categoria(),
            'cantidad': validar_entero('Selecciona la cantidad disponible de esta herramienta: '),
            'estado': transformar_estado(
                validar_menu('''
                    Seleccione una de las opciones del estado de la herramienta:
                    1. Activa
                    2. Fuera de servicio
                    3. Reparación
                ''', 1, 3)
            ),
            'precio': validar_entero('Ingrese el valor que le costó la herramienta: ')
        }
        registros.append(diccionario)
        guardar(NOMBRE_ARCHIVO, registros)
        print('DATOS GUARDADOS CORRECTAMENTE!')
        return True
    except Exception as e:
        print(f'Error al guardar la herramienta: {e}')
        return False

def listar_herramienta() -> List[Dict]:
    """
    Lista todas las herramientas almacenadas en el archivo JSON.

    Retorno:
        List[Dict]: Lista de herramientas.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No hay herramientas registradas.')
        return []

    for herramienta in registros:
        _imprimir_herramienta(herramienta)
    return registros

def validar_herramienta(id_herramienta: int) -> Optional[Dict]:
    """
    Valida si una herramienta existe por su ID.

    Parámetros:
        id_herramienta (int): ID de la herramienta a validar.

    Retorno:
        Optional[Dict]: Diccionario con los datos de la herramienta si se encuentra, None en caso contrario.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    for herramienta in registros:
        if herramienta['id'] == id_herramienta:
            return herramienta
    return None

def buscar_herramienta() -> Optional[Dict]:
    """
    Busca una herramienta por su ID.

    Retorno:
        Optional[Dict]: Diccionario con los datos de la herramienta si se encuentra, None en caso contrario.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede buscar porque no hay registros.')
        return None

    id_herramienta = validar_entero('Ingrese el ID a buscar: ')
    herramienta = validar_herramienta(id_herramienta)
    if herramienta:
        _imprimir_herramienta(herramienta)
        return herramienta

    print(f'NO SE ENCONTRÓ EL ID: {id_herramienta}')
    return None

def actualizar_herramienta() -> bool:
    """
    Actualiza los datos de una herramienta existente.

    Retorno:
        bool: True si se actualizó correctamente, False en caso de error.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede actualizar porque no hay registros.')
        return False

    listar_herramienta()
    id_herramienta = validar_entero('Ingrese el ID a actualizar: ')
    for herramienta in registros:
        if herramienta['id'] == id_herramienta:
            opcion = validar_menu('''
                1. Nombre
                2. Categoría
                3. Estado
                4. Precio
                5. Cantidad
                6. Cancelar
            ''', 1, 6)
            if opcion == 1:
                herramienta['nombre'] = validar_texto('Ingrese el nuevo nombre: ', 1, 20)
            elif opcion == 2:
                herramienta['categoria'] = _seleccionar_categoria()
            elif opcion == 3:
                herramienta['estado'] = transformar_estado(
                    validar_menu('''
                        Seleccione una de las opciones del estado de la herramienta:
                        1. Activa
                        2. Fuera de servicio
                        3. Reparación
                    ''', 1, 3)
                )
            elif opcion == 4:
                herramienta['precio'] = validar_entero('Ingrese el nuevo precio: ')
            elif opcion == 5:
                herramienta['cantidad'] = validar_entero('Ingrese la nueva cantidad: ')
            elif opcion == 6:
                print('Operación cancelada.')
                return False

            guardar(NOMBRE_ARCHIVO, registros)
            print('DATO ACTUALIZADO!')
            return True

    print(f'NO SE ENCONTRÓ EL ID: {id_herramienta}')
    return False

def eliminar_herramienta() -> bool:
    """
    Elimina una herramienta existente por su ID.

    Retorno:
        bool: True si se eliminó correctamente, False en caso de error.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede eliminar porque no hay registros.')
        return False

    listar_herramienta()
    id_herramienta = validar_entero('Ingrese el ID a eliminar: ')
    for herramienta in registros:
        if herramienta['id'] == id_herramienta:
            print(f'{herramienta["nombre"]} ha sido eliminada.')
            registros.remove(herramienta)
            guardar(NOMBRE_ARCHIVO, registros)
            return True

    print(f'NO SE ENCONTRÓ EL ID: {id_herramienta}')
    return False

# Funciones auxiliares
def _imprimir_herramienta(herramienta: Dict) -> None:
    """
    Imprime los detalles de una herramienta.

    Parámetros:
        herramienta (Dict): Diccionario con los datos de la herramienta.
    """
    print(f'''
        ****************************
        ID:             {herramienta['id']}
        Nombre:         {herramienta['nombre']}
        Categoría:      {herramienta['categoria']['categoria']}
        Cantidad:       {herramienta['cantidad']}
        Estado:         {herramienta['estado']}
        Precio:         {herramienta['precio']}
    ''')

def _seleccionar_categoria() -> Dict:
    """
    Permite seleccionar una categoría válida.

    Retorno:
        Dict: Diccionario con los datos de la categoría seleccionada.
    """
    listar_categoria()
    id_categoria = validar_entero('Ingrese el ID de la categoría: ')
    while not validar_categoria(id_categoria):
        id_categoria = validar_entero('Error, categoría no encontrada. Intente nuevamente: ')
    return validar_categoria(id_categoria)