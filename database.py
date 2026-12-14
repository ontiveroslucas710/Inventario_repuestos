import sqlite3
from interfaz import mostrar_error
from logger import registrar_log

RUTA_DB = "mantenimiento.db"


def ejecutar_consulta(sql, parametros=(), traer_datos=False):
    """Ejecuta una consulta SQL parametrizada y maneja cierre y errores."""
    conexion = sqlite3.connect(RUTA_DB)
    try:
        cursor = conexion.cursor()
        cursor.execute(sql, parametros)

        if traer_datos:
            return cursor.fetchall()

        conexion.commit()
        return cursor.rowcount
    except sqlite3.Error as error:
        mostrar_error(f"Error en la base de datos: {error}")
        registrar_log("ERROR", f"Base de datos: {error}")
        return [] if traer_datos else 0
    finally:
        conexion.close()


def crear_tabla():
    """Crea la tabla principal si todavía no existe."""
    sql = """
        CREATE TABLE IF NOT EXISTS repuestos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT
        )
    """
    ejecutar_consulta(sql)
    registrar_log("INFO", "Programa iniciado. Tabla 'repuestos' verificada.")