from gestionar_json import cargar
from validaciones import validar_menu, validar_entero
from typing import List, Dict

# Constantes para los archivos JSON
HERRAMIENTAS_FILE = 'herramientas.json'
PRESTAMOS_FILE = 'prestamos.json'
USUARIOS_FILE = 'usuarios.json'

def stock_minimo() -> None:
    """
    Muestra herramientas con stock menor o igual al valor ingresado por el usuario.
    """
    try:
        registros = cargar(HERRAMIENTAS_FILE)
        if not registros:
            print('No se puede buscar porque no hay registros.')
            return

        stock = validar_entero('Ingrese la cantidad de stock mínimo: ')
        herramientas_filtradas = [herramienta for herramienta in registros if herramienta.get('cantidad', 0) <= stock]

        if herramientas_filtradas:
            for herramienta in herramientas_filtradas:
                _imprimir_herramienta(herramienta)
        else:
            print(f'No se encontró ninguna herramienta con stock menor o igual a {stock}.')
    except Exception as e:
        print(f'Error al buscar herramientas con stock mínimo: {e}')

def activos_completados() -> None:
    """
    Muestra préstamos en estado 'En proceso' o 'Completados'.
    """
    try:
        registros = cargar(PRESTAMOS_FILE)
        if not registros:
            print('No se puede buscar porque no hay registros.')
            return

        opcion = validar_menu('''
            1. En proceso
            2. Completados
        ''', 1, 2)

        estado_buscar = 'En proceso' if opcion == 1 else ['Aceptada', 'Rechazada']
        prestamos_filtrados = [
            prestamo for prestamo in registros
            if prestamo.get('estado') in (estado_buscar if isinstance(estado_buscar, list) else [estado_buscar])
        ]

        if prestamos_filtrados:
            for prestamo in prestamos_filtrados:
                _imprimir_prestamo(prestamo)
        else:
            estado_texto = 'En proceso' if opcion == 1 else 'Completados'
            print(f'No se encontraron préstamos en estado: {estado_texto}.')
    except Exception as e:
        print(f'Error al buscar préstamos: {e}')

def historial_usuarios() -> None:
    """
    Muestra el historial de préstamos de un usuario específico.
    """
    try:
        registros = cargar(PRESTAMOS_FILE)
        if not registros:
            print('No hay registros en este momento.')
            return

        id_usuario = validar_entero('Ingrese el ID del usuario: ')
        prestamos_usuario = [
            prestamo for prestamo in registros
            if prestamo.get('usuario', {}).get('id') == id_usuario
        ]

        if prestamos_usuario:
            for prestamo in prestamos_usuario:
                _imprimir_prestamo(prestamo)
        else:
            print(f'No se encontraron préstamos para el usuario con ID {id_usuario}.')
    except Exception as e:
        print(f'Error al buscar el historial de usuarios: {e}')

def herramienta_mas_usada() -> None:
    """
    Muestra la herramienta más utilizada en los préstamos.
    """
    try:
        herramientas = cargar(HERRAMIENTAS_FILE)
        prestamos = cargar(PRESTAMOS_FILE)
        if not herramientas or not prestamos:
            print('No hay registros suficientes para calcular la herramienta más usada.')
            return

        conteo_herramientas = {herramienta['id']: 0 for herramienta in herramientas}
        for prestamo in prestamos:
            herramienta_id = prestamo.get('herramienta', {}).get('id')
            if herramienta_id in conteo_herramientas:
                conteo_herramientas[herramienta_id] += 1

        herramientas_usadas = [
            (herramienta['id'], herramienta['nombre'], conteo_herramientas[herramienta['id']])
            for herramienta in herramientas if conteo_herramientas[herramienta['id']] > 0
        ]

        herramientas_usadas.sort(key=lambda x: x[2], reverse=True)
        for id_herramienta, nombre, cantidad in herramientas_usadas:
            print(f'{id_herramienta}, {nombre} = {cantidad}')
    except Exception as e:
        print(f'Error al calcular la herramienta más usada: {e}')

def usuario_mas_usado() -> None:
    """
    Muestra el usuario que más ha solicitado préstamos.
    """
    try:
        usuarios = cargar(USUARIOS_FILE)
        prestamos = cargar(PRESTAMOS_FILE)
        if not usuarios or not prestamos:
            print('No hay registros suficientes para calcular el usuario más activo.')
            return

        conteo_usuarios = {usuario['id']: 0 for usuario in usuarios}
        for prestamo in prestamos:
            usuario_id = prestamo.get('usuario', {}).get('id')
            if usuario_id in conteo_usuarios:
                conteo_usuarios[usuario_id] += 1

        usuarios_activos = [
            (usuario['id'], usuario['nombre'], usuario['apellido'], conteo_usuarios[usuario['id']])
            for usuario in usuarios if conteo_usuarios[usuario['id']] > 0
        ]

        usuarios_activos.sort(key=lambda x: x[3], reverse=True)
        for id_usuario, nombre, apellido, cantidad in usuarios_activos:
            print(f'{id_usuario}, {nombre} {apellido} = {cantidad}')
    except Exception as e:
        print(f'Error al calcular el usuario más activo: {e}')

# Funciones auxiliares
def _imprimir_herramienta(herramienta: Dict) -> None:
    """
    Imprime los detalles de una herramienta.
    """
    print(f'''
        ****************************
        ID:             {herramienta['id']}
        Nombre:         {herramienta['nombre']}
        Cantidad:       {herramienta['cantidad']}
        Estado:         {herramienta['estado']}
        Precio:         {herramienta['precio']}
    ''')

def _imprimir_prestamo(prestamo: Dict) -> None:
    """
    Imprime los detalles de un préstamo.
    """
    print(f'''
        ****************************
        ID:             {prestamo['id']}
        Usuario:        {prestamo['usuario']['nombre']}
        Herramienta:    {prestamo['herramienta']['nombre']}
        Fecha Inicio:   {prestamo['fecha_inicio']}
        Fecha Entrega:  {prestamo['fecha_final']}
        Estado:         {prestamo['estado']}
        Observaciones:  {prestamo['observaciones']}
    ''')