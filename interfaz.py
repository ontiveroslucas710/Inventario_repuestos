from colorama import Fore, Style, init

# Inicializa colorama para que los colores funcionen en Windows y se reseteen solos
init(autoreset=True)


# --- MENSAJES EN CONSOLA ---
def mostrar_exito(texto):
    print(Fore.GREEN + f"✔ {texto}")


def mostrar_error(texto):
    print(Fore.RED + f"✘ {texto}")


def mostrar_aviso(texto):
    print(Fore.YELLOW + f"! {texto}")


def mostrar_titulo(texto):
    print()
    print(Fore.CYAN + Style.BRIGHT + f"=== {texto} ===")


# --- VALIDACIONES DE ENTRADA ---
def pedir_texto(mensaje, obligatorio=True, actual=None):
    while True:
        if actual is not None:
            texto = input(f"{mensaje} [{actual}]: ").strip()
            return actual if texto == "" else texto

        texto = input(f"{mensaje}: ").strip()
        if texto == "" and obligatorio:
            mostrar_error("Este campo no puede estar vacío.")
            continue
        return texto


def pedir_entero(mensaje, actual=None):
    while True:
        if actual is not None:
            texto = input(f"{mensaje} [{actual}]: ").strip()
            if texto == "":
                return actual
        else:
            texto = input(f"{mensaje}: ").strip()

        try:
            numero = int(texto)
            if numero < 0:
                mostrar_error("El número no puede ser negativo.")
                continue
            return numero
        except ValueError:
            mostrar_error("Ingresá un número entero válido (ej: 10).")


def pedir_decimal(mensaje, actual=None):
    while True:
        if actual is not None:
            texto = input(f"{mensaje} [{actual}]: ").strip()
            if texto == "":
                return actual
        else:
            texto = input(f"{mensaje}: ").strip()

        try:
            numero = float(texto.replace(",", "."))
            if numero < 0:
                mostrar_error("El número no puede ser negativo.")
                continue
            return numero
        except ValueError:
            mostrar_error("Ingresá un número válido (ej: 1500.50).")


def confirmar(mensaje):
    while True:
        respuesta = input(f"{mensaje} (s/n): ").strip().lower()
        if respuesta in ("s", "n"):
            return respuesta == "s"
        mostrar_error("Respondé con 's' para sí o 'n' para no.")


# --- VISUALIZACIÓN DE TABLA ---
def mostrar_tabla(registros):
    if not registros:
        mostrar_aviso("No hay repuestos para mostrar.")
        return

    encabezado = f"{'ID':<5}{'NOMBRE':<22}{'CANT.':<8}{'PRECIO':<12}{'CATEGORÍA':<16}DESCRIPCIÓN"
    print(Fore.CYAN + Style.BRIGHT + encabezado)
    print(Fore.CYAN + "-" * 85)

    for item in registros:
        id_, nombre, descripcion, cantidad, precio, categoria = item
        print(
            f"{id_:<5}{nombre[:20]:<22}{cantidad:<8}"
            f"${precio:<11.2f}{(categoria or '')[:14]:<16}{descripcion or ''}"
        )

    print(Fore.CYAN + "-" * 85)
    print(f"Total: {len(registros)} repuesto(s)")