from colorama import Fore, Style
from database import crear_tabla
from interfaz import mostrar_error
from logger import registrar_log
from operaciones import actualizar, buscar_repuesto, eliminar, registrar, reporte_bajo_stock, ver_todos


def mostrar_menu():
    """Muestra el menú principal del sistema de gestión de repuestos."""
    print()
    print(Fore.MAGENTA + Style.BRIGHT + "╔══════════════════════════════════╗")
    print(Fore.MAGENTA + Style.BRIGHT + "║       GESTIÓN DE REPUESTOS       ║")
    print(Fore.MAGENTA + Style.BRIGHT + "╚══════════════════════════════════╝")
    print("1. Registrar repuesto")
    print("2. Ver repuestos")
    print("3. Actualizar repuesto")
    print("4. Eliminar repuesto")
    print("5. Buscar repuesto")
    print("6. Reporte de stock bajo")
    print("0. Salir")


def main():
    """Inicializa la base de datos y ejecuta el bucle principal del menú."""
    crear_tabla()
    acciones = {
        "1": registrar,
        "2": ver_todos,
        "3": actualizar,
        "4": eliminar,
        "5": buscar_repuesto,
        "6": reporte_bajo_stock,
    }

    while True:
        mostrar_menu()
        opcion = input("Elegí una opción: ").strip()

        if opcion == "0":
            registrar_log("INFO", "Programa finalizado.")
            print(Fore.CYAN + "¡Hasta luego!")
            break
        elif opcion in acciones:
            acciones[opcion]()
        else:
            mostrar_error("Opción inválida. Probá de nuevo.")


if __name__ == "__main__":
    main()