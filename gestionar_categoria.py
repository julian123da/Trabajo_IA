from validaciones import validar_menu, validar_texto, validar_entero
from gestionar_json import cargar, guardar, generar_id
from pathlib import Path
from typing import Optional, Dict, List

# Constante para el archivo de categorías
NOMBRE_ARCHIVO = Path('categorias.json')

def guardar_categoria() -> bool:
    """
    Guarda una nueva categoría en el archivo JSON.

    Retorno:
        bool: True si se guardó correctamente, False en caso de error.
    """
    try:
        registros = cargar(NOMBRE_ARCHIVO)
        diccionario = {
            'id': generar_id(registros),
            'nombre': validar_texto('Ingrese la categoría de la herramienta: ', 1, 30)
        }
        registros.append(diccionario)
        guardar(NOMBRE_ARCHIVO, registros)
        print('DATOS GUARDADOS CORRECTAMENTE!')
        return True
    except Exception as e:
        print(f'Error al guardar la categoría: {e}')
        return False

def listar_categoria() -> List[Dict]:
    """
    Lista todas las categorías almacenadas en el archivo JSON.

    Retorno:
        List[Dict]: Lista de categorías.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No hay categorías registradas.')
        return []
    
    for elemento in registros:
        _imprimir_categoria(elemento)
    return registros

def buscar_categoria() -> Optional[Dict]:
    """
    Busca una categoría por su ID.

    Retorno:
        Optional[Dict]: Diccionario con los datos de la categoría si se encuentra, None en caso contrario.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede buscar porque no hay registros.')
        return None

    id_categoria = validar_entero('Ingrese el ID a buscar: ')
    for elemento in registros:
        if elemento['id'] == id_categoria:
            _imprimir_categoria(elemento)
            return elemento

    print(f'NO SE ENCONTRÓ EL ID: {id_categoria}')
    return None

def validar_categoria(id_categoria: int) -> Optional[Dict]:
    """
    Valida si una categoría existe por su ID.

    Parámetros:
        id_categoria (int): ID de la categoría a validar.

    Retorno:
        Optional[Dict]: Diccionario con los datos de la categoría si se encuentra, None en caso contrario.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    for elemento in registros:
        if elemento['id'] == id_categoria:
            return elemento
    return None

def actualizar_categoria() -> bool:
    """
    Actualiza los datos de una categoría existente.

    Retorno:
        bool: True si se actualizó correctamente, False en caso de error.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede actualizar porque no hay registros.')
        return False

    listar_categoria()
    id_categoria = validar_entero('Ingrese el ID a actualizar: ')
    for elemento in registros:
        if elemento['id'] == id_categoria:
            opcion = validar_menu('''
                1. Nombre Categoría.
                2. Cancelar.
            ''', 1, 2)
            if opcion == 1:
                elemento['nombre'] = validar_texto('Ingrese el nuevo nombre de la categoría: ', 1, 30)
                guardar(NOMBRE_ARCHIVO, registros)
                print('DATO ACTUALIZADO!')
                return True
            elif opcion == 2:
                print('Operación cancelada.')
                return False

    print(f'NO SE ENCONTRÓ EL ID: {id_categoria}')
    return False

def eliminar_categoria() -> bool:
    """
    Elimina una categoría existente por su ID.

    Retorno:
        bool: True si se eliminó correctamente, False en caso de error.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede eliminar porque no hay registros.')
        return False

    listar_categoria()
    id_categoria = validar_entero('Ingrese el ID a eliminar: ')
    for elemento in registros:
        if elemento['id'] == id_categoria:
            print(f'{elemento["nombre"]} ya no está entre nosotros.')
            registros.remove(elemento)
            guardar(NOMBRE_ARCHIVO, registros)
            return True

    print(f'NO SE ENCONTRÓ EL ID: {id_categoria}')
    return False

def _imprimir_categoria(categoria: Dict) -> None:
    """
    Imprime los detalles de una categoría.

    Parámetros:
        categoria (Dict): Diccionario con los datos de la categoría.
    """
    print(f'''
        *********************************************************
        ID:             {categoria['id']}
        Categoría:      {categoria['nombre']}
    ''')