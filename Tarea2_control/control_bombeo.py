"""Simulación del control de nivel de un sistema de bombeo hidroeléctrico."""

# Escenario 3. Sensor Microsonic pico+TF.
# Diseño original: Dionisio Castaño Arenas.

NIVEL_INICIAL = 50
MAX_CICLOS = 20


def simular_bombeo(nivel_inicial=NIVEL_INICIAL, max_ciclos=MAX_CICLOS):
    """Simula el nivel del tanque hasta una falla o el límite de ciclos."""
    nivel = nivel_inicial
    ciclos = 0

    while ciclos < max_ciclos:
        ciclos += 1

        if nivel == 0 or nivel == 100:
            print(
                f"[Ciclo {ciclos}] "
                "ERROR: Falla de lectura del sensor"
            )
            break

        if nivel < 15:
            print(
                f"[Ciclo {ciclos}] Bomba ENCENDIDA - Nivel bajo ({nivel}%)"
            )
            nivel += 5
        elif nivel <= 85:
            print(
                f"[Ciclo {ciclos}]         "
                f"Operación hidráulica normal ({nivel}%)"
            )
            nivel += 2
        else:
            print(
                f"[Ciclo {ciclos}] Bomba APAGADA - Tanque lleno ({nivel}%)"
            )
            nivel -= 4

    print(f"\n Monitoreo finalizado tras {ciclos} ciclos.")
    print(f"   Estado final del nivel: {nivel}%")
    print("   Diseñado por: Dionisio Castaño Arenas")


if __name__ == "__main__":
    simular_bombeo()
