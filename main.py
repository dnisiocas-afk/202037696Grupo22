"""Menú de la simulación de bombeo y la consulta de registros MPPT."""

from Tarea2_control.control_bombeo import simular_bombeo
from Tarea3_diccionarios.consulta_mppt_phocos import iniciar_consulta


def main():
    """Ejecuta el módulo que el usuario elige desde una sola entrada."""
    while True:
        print("\nLenguajes Interpretados - Tarea 5")
        print("1. Simular el sistema de bombeo hidroeléctrico")
        print("2. Consultar los registros del controlador Phocos MPPT")
        print("0. Salir")
        opcion = input("Selecciona una opción: ").strip()

        if opcion == "1":
            simular_bombeo()
        elif opcion == "2":
            iniciar_consulta()
        elif opcion == "0":
            return
        else:
            print("Opción inválida. Escribe 1, 2 o 0.")


if __name__ == "__main__":
    main()
