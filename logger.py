import os
from datetime import datetime

CARPETA_LOGS = "logs"
RUTA_LOG = os.path.join(CARPETA_LOGS, "mantenimiento.log")

# Asegura que exista la carpeta de logs al importar el módulo
os.makedirs(CARPETA_LOGS, exist_ok=True)


def registrar_log(nivel, mensaje):
    """Agrega una línea con fecha, nivel y detalle al archivo .log."""
    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linea = f"{fecha_hora} | {nivel} | {mensaje}\n"
    with open(RUTA_LOG, "a", encoding="utf-8") as archivo:
        archivo.write(linea)