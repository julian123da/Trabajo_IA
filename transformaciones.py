from validaciones import validar_entero, validar_texto
from datetime import date, timedelta
from gestionar_json import cargar, guardar
from logs import historial
from typing import Dict

def transformar_estado(estado: int) -> str:
    """
    Transforma un número en un estado de herramienta.

    Parámetros:
        estado (int): Número que representa el estado.

    Retorno:
        str: Estado transformado en texto.
    """
    estados = {1: 'Activo', 2: 'En reparación', 3: 'Inactiva'}
    return estados.get(estado, 'Estado desconocido')

def transformar_tipo(tipo: int) -> str:
    """
    Transforma un número en un tipo de usuario.

    Parámetros:
        tipo (int): Número que representa el tipo de usuario.

    Retorno:
        str: Tipo de usuario transformado en texto.
    """
    tipos = {1: 'Residente', 2: 'Administrador'}
    return tipos.get(tipo, 'Tipo desconocido')

def solicitar_fecha_inicio() -> date:
    """
    Solicita al usuario una fecha de inicio y la valida.

    Retorno:
        date: Fecha ingresada por el usuario.
    """
    try:
        anio = validar_entero('Ingrese el año de la solicitud: ')
        mes = validar_entero('Ingrese el mes de la solicitud: ')
        dia = validar_entero('Ingrese el día de la solicitud: ')
        return date(anio, mes, dia)
    except ValueError as e:
        print(f'Error al ingresar la fecha: {e}')
        return solicitar_fecha_inicio()

def gestionar(id: int, elemento: Dict) -> None:
    """
    Gestiona un préstamo verificando el stock de herramientas.

    Parámetros:
        id (int): ID de la herramienta.
        elemento (Dict): Diccionario con los datos del préstamo.
    """
    registros = cargar('herramientas.json')
    for herramienta in registros:
        if herramienta.get('id') == id:
            cantidad_herramienta = herramienta.get('cantidad', 0)
            cantidad_prestamo = elemento.get('cantidad', 0)

            if cantidad_herramienta >= cantidad_prestamo:
                herramienta['cantidad'] = cantidad_herramienta - cantidad_prestamo
                elemento['estado'] = 'Aceptada'
                elemento['observaciones'] = (
                    'Se aprueba la solicitud. No olvides devolver la herramienta en la fecha destinada.'
                )
                print(f'Solicitud aceptada. Quedan {herramienta["cantidad"]} unidades en stock.')
                guardar('herramientas.json', registros)
            else:
                elemento['estado'] = 'Rechazada'
                elemento['observaciones'] = 'Solicitud rechazada por falta de stock.'
                print('No se puede gestionar la solicitud debido a stock insuficiente.')
                historial('Préstamo rechazado por falta de stock.')
            return

    print('No se encontró la herramienta con el ID proporcionado.')

def rechazar(elemento: Dict) -> None:
    """
    Rechaza un préstamo y registra el motivo.

    Parámetros:
        elemento (Dict): Diccionario con los datos del préstamo.
    """
    motivo = validar_texto('Ingrese el motivo del rechazo: ', 1, 100)
    elemento['estado'] = 'Rechazada'
    elemento['observaciones'] = motivo
    print('Solicitud rechazada y motivo registrado.')