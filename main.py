from modulos.modulo2 import menu_adoptantes
from modulos.modulo3 import submenu_adopciones

def menu_principal():
    while True:
        print("\n" + "═"*51)
        print("  🐾 REFUGIO PATITAS DEL LITORAL")
        print("═"*51)
        print("  1. Animales del refugio (Módulo compañero)")
        print("  2. Familias adoptantes (TU MÓDULO)")
        print("  3. Adopciones")
        print("  4. Atención veterinaria (Módulo compañero)")
        print("  5. Voluntarios y donantes (Módulo compañero)")
        print("  0. Salir")
        print("═"*51)
        
        opcion = input("¿Qué querés hacer? ").strip()
        
        if opcion == "1":
            print("\n  [!] Este módulo lo está haciendo un compañero.")
        elif opcion == "2":
            menu_adoptantes()  # <--- Llama a tu archivo limpio
        elif opcion == "3":
            submenu_adopciones()
        elif opcion in {"4", "5"}:
            print("\n  [!] Este módulo lo está haciendo un compañero.")
        elif opcion == "0":
            print("\n  ¡Hasta pronto! Seguí cuidando a los patitas. 🐶🐱\n")
            break
        else:
            print("  Opción no válida. Probá de nuevo. 🐾")

if __name__ == "__main__":
    menu_principal()