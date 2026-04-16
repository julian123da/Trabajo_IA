from gestionar_txt import guardar_txt
from datetime import datetime
from pathlib import Path

HISTORIAL_FILE = Path('historial.txt')

def historial(mensaje: str) -> None:
    """
    Registra un mensaje en el historial con la fecha y hora actuales.

    Parámetros:
        mensaje (str): Mensaje que describe la acción a registrar.

    Retorno:
        None
    """
    try:
        fecha = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        accion = f'{mensaje} en la fecha de {fecha}'
        print(accion)
        guardar_txt(HISTORIAL_FILE, accion)
    except Exception as e:
        print(f'Error al guardar en el historial: {e}')