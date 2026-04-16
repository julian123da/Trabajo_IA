from pathlib import Path
import json
from typing import List, Dict, Any

def cargar(nombre_archivo: str) -> List[Dict[str, Any]]:
    """
    Carga los datos desde un archivo JSON.

    Parámetros:
        nombre_archivo (str): Ruta del archivo JSON a cargar.

    Retorno:
        List[Dict[str, Any]]: Lista de datos cargados desde el archivo. Retorna una lista vacía si el archivo no existe o está vacío.
    """
    try:
        archivo_path = Path(nombre_archivo)
        if archivo_path.exists():
            with archivo_path.open("r", encoding="utf-8") as archivo:
                return json.load(archivo)
        else:
            return []
    except json.JSONDecodeError as ex:
        print(f"Error al decodificar el archivo JSON '{nombre_archivo}': {ex}")
        return []
    except Exception as ex:
        print(f"Error al cargar el archivo '{nombre_archivo}': {ex}")
        return []

def guardar(nombre_archivo: str, lista_datos: List[Dict[str, Any]]) -> None:
    """
    Guarda una lista de datos en un archivo JSON.

    Parámetros:
        nombre_archivo (str): Ruta del archivo JSON donde se guardarán los datos.
        lista_datos (List[Dict[str, Any]]): Lista de datos a guardar.
    """
    try:
        archivo_path = Path(nombre_archivo)
        with archivo_path.open("w", encoding="utf-8") as archivo:
            json.dump(lista_datos, archivo, indent=4, ensure_ascii=False)
        print(f"Datos guardados correctamente en '{nombre_archivo}'.")
    except Exception as ex:
        print(f"Error al guardar los datos en '{nombre_archivo}': {ex}")

def generar_id(datos: List[Dict[str, Any]]) -> int:
    """
    Genera un nuevo ID único basado en los datos existentes.

    Parámetros:
        datos (List[Dict[str, Any]]): Lista de datos existentes.

    Retorno:
        int: Nuevo ID generado.
    """
    if not datos:
        return 1
    try:
        ultimo_id = max(item.get("id", 0) for item in datos if isinstance(item.get("id"), int))
        return ultimo_id + 1
    except ValueError:
        print("Error al generar el ID: la lista de datos está vacía o no contiene IDs válidos.")
        return 1