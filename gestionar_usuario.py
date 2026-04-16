from gestionar_json import cargar, guardar, generar_id
from validaciones import validar_entero, validar_texto, validar_menu
from transformaciones import transformar_tipo
from typing import List, Dict, Optional

NOMBRE_ARCHIVO = 'usuarios.json'

def guardar_usuario() -> bool:
    """
    Guarda un nuevo usuario en el archivo JSON.

    Retorno:
        bool: True si se guardó correctamente, False en caso de error.
    """
    try:
        registros = cargar(NOMBRE_ARCHIVO)
        diccionario = {
            'id': generar_id(registros),
            'nombre': validar_texto('Ingrese el nombre de la persona: ', 1, 30),
            'apellido': validar_texto('Ingrese el apellido de la persona: ', 1, 30),
            'telefono': validar_entero('Ingrese su número de teléfono: '),
            'direccion': validar_texto('Ingrese la dirección de residencia del usuario: ', 1, 50),
            'tipo': transformar_tipo(
                validar_menu('''
                    Seleccione el tipo de usuario:
                    1. Residente
                    2. Administrador
                ''', 1, 2)
            )
        }
        registros.append(diccionario)
        guardar(NOMBRE_ARCHIVO, registros)
        print('DATOS GUARDADOS CORRECTAMENTE!')
        return True
    except Exception as e:
        print(f'Error al guardar el usuario: {e}')
        return False

def listar_usuario() -> List[Dict]:
    """
    Lista todos los usuarios almacenados en el archivo JSON.

    Retorno:
        List[Dict]: Lista de usuarios.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No hay usuarios registrados.')
        return []

    for elemento in registros:
        _imprimir_usuario(elemento)
    return registros

def buscar_usuario() -> Optional[Dict]:
    """
    Busca un usuario por su ID.

    Retorno:
        Optional[Dict]: Diccionario con los datos del usuario si se encuentra, None en caso contrario.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede buscar porque no hay registros.')
        return None

    id_usuario = validar_entero('Ingrese el ID a buscar: ')
    for elemento in registros:
        if elemento['id'] == id_usuario:
            _imprimir_usuario(elemento)
            return elemento

    print(f'NO SE ENCONTRÓ EL ID: {id_usuario}')
    return None

def validar_usuario(id_usuario: int) -> Optional[Dict]:
    """
    Valida si un usuario existe por su ID.

    Parámetros:
        id_usuario (int): ID del usuario a validar.

    Retorno:
        Optional[Dict]: Diccionario con los datos del usuario si se encuentra, None en caso contrario.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    for elemento in registros:
        if elemento['id'] == id_usuario:
            return elemento
    return None

def actualizar_usuario() -> bool:
    """
    Actualiza los datos de un usuario existente.

    Retorno:
        bool: True si se actualizó correctamente, False en caso de error.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede actualizar porque no hay registros.')
        return False

    listar_usuario()
    id_usuario = validar_entero('Ingrese el ID a actualizar: ')
    for elemento in registros:
        if elemento['id'] == id_usuario:
            opcion = validar_menu('''
                1. Nombre
                2. Apellido
                3. Teléfono
                4. Dirección
                5. Tipo de usuario
                6. Cancelar
            ''', 1, 6)
            if opcion == 1:
                elemento['nombre'] = validar_texto('Ingrese el nuevo nombre: ', 1, 30)
            elif opcion == 2:
                elemento['apellido'] = validar_texto('Ingrese el nuevo apellido: ', 1, 30)
            elif opcion == 3:
                elemento['telefono'] = validar_entero('Ingrese el nuevo número de teléfono: ')
            elif opcion == 4:
                elemento['direccion'] = validar_texto('Ingrese la nueva dirección: ', 1, 50)
            elif opcion == 5:
                elemento['tipo'] = transformar_tipo(
                    validar_menu('''
                        Seleccione el nuevo tipo de usuario:
                        1. Residente
                        2. Administrador
                    ''', 1, 2)
                )
            elif opcion == 6:
                print('Operación cancelada.')
                return False

            guardar(NOMBRE_ARCHIVO, registros)
            print('DATO ACTUALIZADO!')
            return True

    print(f'NO SE ENCONTRÓ EL ID: {id_usuario}')
    return False

def eliminar_usuario() -> bool:
    """
    Elimina un usuario existente por su ID.

    Retorno:
        bool: True si se eliminó correctamente, False en caso de error.
    """
    registros = cargar(NOMBRE_ARCHIVO)
    if not registros:
        print('No se puede eliminar porque no hay registros.')
        return False

    listar_usuario()
    id_usuario = validar_entero('Ingrese el ID a eliminar: ')
    for elemento in registros:
        if elemento['id'] == id_usuario:
            print(f'{elemento["nombre"]} ya no está entre nosotros.')
            registros.remove(elemento)
            guardar(NOMBRE_ARCHIVO, registros)
            return True

    print(f'NO SE ENCONTRÓ EL ID: {id_usuario}')
    return False

# Funciones auxiliares
def _imprimir_usuario(usuario: Dict) -> None:
    """
    Imprime los detalles de un usuario.

    Parámetros:
        usuario (Dict): Diccionario con los datos del usuario.
    """
    print(f'''
        ****************************
        ID:             {usuario['id']}
        Nombre:         {usuario['nombre']}
        Apellido:       {usuario['apellido']}
        Teléfono:       {usuario['telefono']}
        Dirección:      {usuario['direccion']}
        Tipo Usuario:   {usuario['tipo']}
    ''')