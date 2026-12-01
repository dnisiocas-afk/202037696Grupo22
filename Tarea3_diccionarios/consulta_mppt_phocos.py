"""Consulta del mapa de registros del controlador Phocos MPPT."""

MAX_INTENTOS = 3

# Escenario 5. Diccionario del informe de Dionisio Castaño Arenas.
REGISTROS_MPPT = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}


def iniciar_consulta():
    """Muestra un registro y permite hasta tres consultas fallidas."""
    intento_actual = 0

    print("=" * 51)
    print("  SISTEMA DE CONSULTA - CONTROLADOR SOLAR PHOCOS")
    print("=" * 51)

    while intento_actual < MAX_INTENTOS:
        busqueda = input(
            "Ingrese la dirección hexadecimal (ej. 0x10) o 'salir': "
        ).strip()
        if busqueda.lower() == "salir":
            return

        registro = REGISTROS_MPPT.get(busqueda.lower())
        if registro is not None:
            print(f"\n[✓] Registro encontrado: {busqueda.upper()}")
            print("-" * 40)
            for clave, valor in registro.items():
                print(f"  -> {clave.ljust(15)}: {valor}")
            print("-" * 40)
            return

        intento_actual += 1
        print(
            f"\n[X] ERROR: La dirección '{busqueda}' no existe "
            "en el mapa de memoria."
        )
        print(f"    Intento {intento_actual} de {MAX_INTENTOS}.")

    print("\n[!] LÍMITE DE INTENTOS ALCANZADO.")
    print("Por seguridad del sistema, el programa se ha cerrado.")


if __name__ == "__main__":
    iniciar_consulta()
