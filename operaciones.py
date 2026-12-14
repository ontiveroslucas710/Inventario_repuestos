from database import ejecutar_consulta
from interfaz import (
    confirmar,
    mostrar_aviso,
    mostrar_error,
    mostrar_exito,
    mostrar_tabla,
    mostrar_titulo,
    pedir_decimal,
    pedir_entero,
    pedir_texto,
)
from logger import registrar_log


def obtener_por_id(id_registro):
    resultado = ejecutar_consulta(
        "SELECT * FROM repuestos WHERE id = ?", (id_registro,), traer_datos=True
    )
    return resultado[0] if resultado else None


def registrar():
    mostrar_titulo("REGISTRAR REPUESTO")
    nombre = pedir_texto("Nombre")
    descripcion = pedir_texto("Descripción (opcional)", obligatorio=False)
    cantidad = pedir_entero("Cantidad")
    precio = pedir_decimal("Precio")
    categoria = pedir_texto("Categoría (opcional)", obligatorio=False)

    sql = """
        INSERT INTO repuestos (nombre, descripcion, cantidad, precio, categoria)
        VALUES (?, ?, ?, ?, ?)
    """
    filas = ejecutar_consulta(sql, (nombre, descripcion, cantidad, precio, categoria))
    if filas > 0:
        mostrar_exito(f"Repuesto '{nombre}' registrado correctamente.")
        registrar_log("INFO", f"Registrado: {nombre} (cant: {cantidad}, precio: {precio})")


def ver_todos():
    mostrar_titulo("LISTADO DE REPUESTOS")
    repuestos = ejecutar_consulta("SELECT * FROM repuestos ORDER BY id", traer_datos=True)
    mostrar_tabla(repuestos)
    registrar_log("INFO", "Se consultó el listado general.")


def actualizar():
    mostrar_titulo("ACTUALIZAR REPUESTO")
    id_repuesto = pedir_entero("ID del repuesto a actualizar")
    repuesto = obtener_por_id(id_repuesto)

    if repuesto is None:
        mostrar_error(f"No existe un repuesto con ID {id_repuesto}.")
        return

    _, nombre, descripcion, cantidad, precio, categoria = repuesto

    mostrar_aviso("Presioná Enter para mantener el valor actual.")
    nuevo_nombre = pedir_texto("Nombre", actual=nombre)
    nueva_descripcion = pedir_texto("Descripción", actual=descripcion or "")
    nueva_cantidad = pedir_entero("Cantidad", actual=cantidad)
    nuevo_precio = pedir_decimal("Precio", actual=precio)
    nueva_categoria = pedir_texto("Categoría", actual=categoria or "")

    sql = """
        UPDATE repuestos
        SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
        WHERE id = ?
    """
    filas = ejecutar_consulta(
        sql,
        (nuevo_nombre, nueva_descripcion, nueva_cantidad, nuevo_precio, nueva_categoria, id_repuesto),
    )
    if filas > 0:
        mostrar_exito("Repuesto actualizado correctamente.")
        registrar_log("INFO", f"Actualizado: ID {id_repuesto} ({nuevo_nombre})")


def eliminar():
    mostrar_titulo("ELIMINAR REPUESTO")
    id_repuesto = pedir_entero("ID del repuesto a eliminar")
    repuesto = obtener_por_id(id_repuesto)

    if repuesto is None:
        mostrar_error(f"No existe un repuesto con ID {id_repuesto}.")
        return

    mostrar_tabla([repuesto])
    if not confirmar("¿Seguro que querés eliminarlo?"):
        mostrar_aviso("Eliminación cancelada.")
        return

    filas = ejecutar_consulta("DELETE FROM repuestos WHERE id = ?", (id_repuesto,))
    if filas > 0:
        mostrar_exito("Repuesto eliminado correctamente.")
        registrar_log("WARNING", f"Eliminado: ID {id_repuesto} ({repuesto[1]})")


def buscar_repuesto():
    """Busca repuestos por ID o parcialmente por nombre o categoría."""
    mostrar_titulo("BUSCAR REPUESTO")
    print("1. Buscar por ID")
    print("2. Buscar por nombre")
    print("3. Buscar por categoría")

    criterio = input("Elegí un criterio de búsqueda: ").strip()

    if criterio == "1":
        id_repuesto = pedir_entero("ID del repuesto")
        repuesto = obtener_por_id(id_repuesto)
        resultados = [repuesto] if repuesto else []
        mostrar_tabla(resultados)
        registrar_log("INFO", f"Búsqueda por ID: {id_repuesto}")

    elif criterio == "2":
        nombre = pedir_texto("Nombre o parte del nombre a buscar")
        resultados = ejecutar_consulta(
            "SELECT * FROM repuestos WHERE nombre LIKE ? ORDER BY id",
            (f"%{nombre}%",),
            traer_datos=True,
        )
        mostrar_tabla(resultados)
        registrar_log("INFO", f"Búsqueda por nombre: '{nombre}'")

    elif criterio == "3":
        categoria = pedir_texto("Categoría o parte de la categoría a buscar")
        resultados = ejecutar_consulta(
            "SELECT * FROM repuestos WHERE categoria LIKE ? ORDER BY id",
            (f"%{categoria}%",),
            traer_datos=True,
        )
        mostrar_tabla(resultados)
        registrar_log("INFO", f"Búsqueda por categoría: '{categoria}'")

    else:
        mostrar_error("Criterio de búsqueda inválido.")


def reporte_bajo_stock():
    """Muestra repuestos con cantidad menor o igual a un límite indicado."""
    mostrar_titulo("REPORTE DE STOCK BAJO")
    limite = pedir_entero("Límite máximo de cantidad (stock)")

    sql = """
        SELECT * FROM repuestos
        WHERE cantidad <= ?
        ORDER BY cantidad ASC, id ASC
    """
    resultados = ejecutar_consulta(sql, (limite,), traer_datos=True)
    mostrar_tabla(resultados)
    registrar_log("INFO", f"Reporte de stock bajo consultado (límite <= {limite}).")