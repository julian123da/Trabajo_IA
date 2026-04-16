from pathlib import Path

def cargar_txt(nombre_archivo: str) -> str:
    """
    Carga el contenido de un archivo de texto.

    Parámetros:
        nombre_archivo (str): Ruta del archivo de texto a cargar.

    Retorno:
        str: Contenido del archivo como una cadena. Retorna una cadena vacía si el archivo no existe.
    """
    try:
        archivo_path = Path(nombre_archivo)
        if archivo_path.exists():
            with archivo_path.open("r", encoding="utf-8") as archivo:
                return archivo.read()
        else:
            return ""
    except Exception as e:
        print(f"Error al cargar el archivo '{nombre_archivo}': {e}")
        return ""

def guardar_txt(nombre_archivo: str, mensaje: str) -> None:
    """
    Guarda un mensaje en un archivo de texto, añadiéndolo al final.

    Parámetros:
        nombre_archivo (str): Ruta del archivo de texto donde se guardará el mensaje.
        mensaje (str): Mensaje a guardar en el archivo.
    """
    try:
        archivo_path = Path(nombre_archivo)
        with archivo_path.open("a", encoding="utf-8") as archivo:
            archivo.write(mensaje + "\n")
    except Exception as e:
        print(f"Error al guardar en el archivo '{nombre_archivo}': {e}")