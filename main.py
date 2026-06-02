from modulos.modulo1 import menu_animales
from modulos.modulo2 import menu_adoptantes
from modulos.modulo3 import menu_adopciones

def menu_principal():
    while True:
        print("\n" + "═"*51)
        print("   REFUGIO PATITAS DEL LITORAL — Sistema Integral v2.0")
        print("═"*51)
        print("  1. Animales del refugio (Módulo 1)")
        print("  2. Familias adoptantes (MI MÓDULO)")
        print("  3. Adopciones (MI MÓDULO)")
        print("  4. Atención veterinaria (Módulo compañero)")
        print("  5. Voluntarios y donantes (Módulo compañero)")
        print("  0. Salir")
        print("═"*51)
        
        opcion = input("¿Qué querés hacer? ").strip()
        
        if opcion == "1":
            menu_animales()
        elif opcion == "2":
            menu_adoptantes()  # <--- Entra a tu módulo de familias
        elif opcion == "3":
            menu_adopciones()  # <--- Entra a tu módulo de adopciones
        elif opcion in ("4", "5"):
            print("\n  [!] Este módulo lo está haciendo un compañero.")
        elif opcion == "0":
            print("\n  ¡Hasta pronto! Seguí cuidando a los patitas. 🐶🐱\n")
            break
        else:
            print("  Opción no válida. Probá de nuevo. 🐾")

if __name__ == "__main__":
    menu_principal()