"""Simulación del control de nivel de un sistema de bombeo hidroeléctrico."""

# Escenario 3. Sensor Microsonic pico+TF.
# Diseño original: Dionisio Castaño Arenas.

# 1. Inicialización de variables
monitoreo = True
nivel = 50  # Nivel inicial del tanque (%)
ciclos = 0
MAX_CICLOS = 20

# 2. Lazo principal de monitoreo
while monitoreo and ciclos < MAX_CICLOS:
    ciclos += 1

    # Validación de falla del sensor
    if nivel == 0 or nivel == 100:
        print(f"[Ciclo {ciclos}] ERROR: Falla de lectura del sensor")
        monitoreo = False
        break

    # Zona crítica baja: encender bomba
    elif nivel < 15:
        print(f"[Ciclo {ciclos}] Bomba ENCENDIDA - Nivel bajo ({nivel}%)")
        nivel += 5

    # Zona de operación normal
    elif nivel <= 85:
        print(
            f"[Ciclo {ciclos}]         Operación hidráulica normal ({nivel}%)"
        )
        nivel += 2

    # Zona crítica alta: apagar bomba
    else:
        print(f"[Ciclo {ciclos}] Bomba APAGADA - Tanque lleno ({nivel}%)")
        nivel -= 4

    # 3. Verificación de continuidad
    if not monitoreo:
        break

# 4. Cierre del programa
print(f"\n Monitoreo finalizado tras {ciclos} ciclos.")
print(f"   Estado final del nivel: {nivel}%")
print("   Diseñado por: Dionisio Castaño Arenas")
