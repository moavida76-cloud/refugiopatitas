from modulos import modulo1
from modulos import modulo2
from modulos import modulo3
from modulos import modulo4
from modulos import modulo5

# ─────────────────────────────────────────
# HERRAMIENTAS AUXILIARES
# ─────────────────────────────────────────
def elegir_opcion(opciones_validas):
    while True:
        opcion = input("¿Qué querés hacer? ").strip()

        if opcion in opciones_validas:
            return opcion

        print("Opción no válida. Probá de nuevo.")


def titulo(texto):
    print()
    print("═" * 51)
    print(f"  {texto}")
    print("═" * 51)


# ─────────────────────────────────────────
# MENÚ PRINCIPAL
# ─────────────────────────────────────────
def menu_principal():

    while True:

        titulo("REFUGIO PATITAS DEL LITORAL")

        print("1. Animales del refugio")
        print("2. Familias adoptantes")
        print("3. Adopciones")
        print("4. Atención veterinaria")
        print("5. Voluntarios y donantes")
        print("0. Salir")

        opcion = elegir_opcion(
            {"1", "2", "3", "4", "5", "0"}
        )

        if opcion == "1":
            modulo1.menu_animales()

        elif opcion == "2":
            modulo2.menu_adoptantes()

        elif opcion == "3":
            modulo3.menu_adopciones()

        elif opcion == "4":
            modulo4.menu_veterinaria()

        elif opcion == "5":
            modulo5.menu_colaboradores()

        elif opcion == "0":
            print("\nHasta pronto.")
            break


if __name__ == "__main__":
    menu_principal()