import os

# ─────────────────────────────────────────
#  IMPORTACIÓN DE MÓDULOS (CONEXIONES)
# ─────────────────────────────────────────
from modulos import modulo1
from modulos import modulo2
from modulos import modulo3
from modulos import modulo4
from modulos import modulo5

# ─────────────────────────────────────────
#  HERRAMIENTAS AUXILIARES DEL MENÚ
# ─────────────────────────────────────────
def elegir_opcion(opciones_validas):
    while True:
        opcion = input("¿Qué querés hacer? ").strip()
        if opcion in opciones_validas:
            return opcion
        print("  [!] Opción no válida. Probá de nuevo.")

def titulo(texto):
    print()
    print("═" * 51)
    print(f"  {texto}")
    print("═" * 51)

# ─────────────────────────────────────────
#  CONTROLADOR PRINCIPAL (ORQUESTADOR)
# ─────────────────────────────────────────
def menu_principal():
    while True:
        titulo("SISTEMA CENTRAL DEL REFUGIO")
        print("  1. Gestión de Animales (Módulo 1)")
        print("  2. Gestión de Familias Adoptantes (Módulo 2)")
        print("  3. Gestión de Adopciones (Módulo 3)")
        print("  4. Atención veterinaria (Módulo 4)")
        print("  5. Voluntarios y donantes (Módulo 5)")
        print("  9. Salir del sistema")
        
        opcion = elegir_opcion({"1", "2", "3", "4", "5", "9"})
        
        if opcion == "1":
            modulo1.menu_animales()
            
        elif opcion == "2":
            modulo2.menu_adoptantes()
            
        elif opcion == "3":
            modulo3.menu_adopciones()
            
        elif opcion == "4":
            modulo4.menu_modulo4()
            
        elif opcion == "5":
            modulo5.menu_modulo5()
            
        elif opcion == "9":
            print("\n  [OK] Cierre de sesión exitoso. ¡Hasta luego!")
            break

if __name__ == "__main__":
    menu_principal()
            
