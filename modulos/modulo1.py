
import json
import os

# ─────────────────────────────────────────
#  MEMORIA LOCAL DE ANIMALES
# ─────────────────────────────────────────
animales = []

# ─────────────────────────────────────────
#  MANEJO DE ARCHIVO JSON (PERSISTENCIA)
# ─────────────────────────────────────────
def guardar_datos_json():
    with open("animales.json", "w", encoding="utf-8") as archivo:
        json.dump(animales, archivo, ensure_ascii=False, indent=4)

def cargar_datos_json():
    global animales
    if os.path.exists("animales.json"):
        with open("animales.json", "r", encoding="utf-8") as archivo:
            animales = json.load(archivo)
    else:
        # Lista inicial de prueba si el archivo no existe todavía
        animales = [
            {"id": 1, "nombre": "Firulais", "especie": "perro", "estado": "en_refugio"},
            {"id": 2, "nombre": "Michi", "especie": "gato", "estado": "en_refugio"}
        ]
        guardar_datos_json()

# ─────────────────────────────────────────
#  HERRAMIENTAS AUXILIARES
# ─────────────────────────────────────────
def siguiente_id(lista):
    if not lista:
        return 1
    return max(r["id"] for r in lista) + 1

def pedir_entero(mensaje, minimo=None, maximo=None):
    while True:
        texto = input(mensaje).strip()
        if texto.isdigit():
            valor = int(texto)
            if minimo is not None and valor < minimo:
                print(f"  ⚠  Ingresá un número mayor o igual a {minimo}.")
                continue
            if maximo is not None and valor > maximo:
                print(f"  ⚠  Ingresá un número menor o igual a {maximo}.")
                continue
            return valor
        print("  ⚠  Eso no es un número válido. Intentá de nuevo.")

def elegir_opcion(opciones_validas):
    while True:
        opcion = input("¿Qué querés hacer? ").strip()
        if opcion in opciones_validas:
            return opcion
        print("  Opción no válida. Probá de nuevo. 🐾")

def separador():
    print("─" * 51)

def titulo(texto):
    print()
    print("═" * 51)
    print(f"  {texto}")
    print("═" * 51)


# ─────────────────────────────────────────
#  MÓDULO 1: ACCIONES DE ANIMALES DEL REFUGIO
# ─────────────────────────────────────────
ESPECIES = ("perro", "gato", "otro")
ESTADOS_ANIMAL = ("en_refugio", "en_adopcion", "adoptado")

def cargar_animal():
    titulo("CARGAR UN ANIMAL NUEVO")
    nombre = input("Nombre del animal: ").strip()
    print("Especie: 1) Perro  2) Gato  3) Otro")
    idx_esp = pedir_entero("Elegí (1-3): ", 1, 3)
    especie = ESPECIES[idx_esp - 1]
    
    nuevo_animal = {
        "id": siguiente_id(animales),
        "nombre": nombre,
        "especie": especie,
        "estado": "en_refugio"
    }
    animales.append(nuevo_animal)
    guardar_datos_json()  # <--- Guarda en animales.json
    print(f"\n  ✅ {nombre} ingresado con éxito. Ficha ID #{nuevo_animal['id']}.")

def _mostrar_animal(an):
    separador()
    print(f"  Ficha ID #{an['id']}  |  Nombre: {an['nombre']}")
    print(f"  Especie: {an['especie'].capitalize()}  |  Estado: {an['estado'].replace('_', ' ').capitalize()}")

def listar_animales():
    titulo("VER LISTADO DE ANIMALES")
    if not animales:
        print("  No hay animales registrados en el sistema.")
        return
    for an in animales:
        _mostrar_animal(an)
    separador()
    print(f"  Total: {len(animales)} animal/es.")

def buscar_animal():
    titulo("BUSCAR ANIMAL")
    texto = input("Ingresá el nombre del animal a buscar: ").strip().lower()
    resultados = [an for an in animales if texto in an["nombre"].lower()]
    
    if not resultados:
        print("  No se encontró ningún animal con ese nombre.")
        return
    for an in resultados:
        _mostrar_animal(an)
    separador()

def cambiar_estado_animal():
    titulo("CAMBIAR EL ESTADO DE UN ANIMAL")
    id_an = pedir_entero("Ingresá el ID de la ficha del animal: ")
    animal = next((an for an in animales if an["id"] == id_an), None)
    
    if not animal:
        print("   No existe ningún animal con ese ID.")
        return
        
    _mostrar_animal(animal)
    print("\nNuevos estados: 1) En refugio  2) En adopción  3) Adoptado")
    idx_est = pedir_entero("Elegí el nuevo estado (1-3): ", 1, 3)
    animal["estado"] = ESTADOS_ANIMAL[idx_est - 1]
    
    guardar_datos_json()  # <--- Guarda el cambio de estado en el JSON
    print(f"   Estado de {animal['nombre']} actualizado a '{animal['estado']}'.")

def dar_de_baja_animal():
    titulo("DAR DE BAJA UN ANIMAL")
    id_an = pedir_entero("Ingresá el ID de la ficha a eliminar: ")
    animal = next((an for an in animales if an["id"] == id_an), None)
    
    if not animal:
        print("  ⚠  No existe ningún animal con ese ID.")
        return
        
    _mostrar_animal(animal)
    resp = input(f"    ¿Confirmás que querés borrar la ficha de {animal['nombre']}? (s/n): ").strip().lower()
    if resp == "s":
        animales.remove(animal)
        guardar_datos_json()  # <--- Guarda la eliminación en el JSON
        print("   Ficha eliminada correctamente.")
    else:
        print("  Operación cancelada.")


# ─────────────────────────────────────────
#  EL MENÚ DEL MÓDULO 1
# ─────────────────────────────────────────
def menu_animales():
    cargar_datos_json()  # <--- Carga animales.json al iniciar
    while True:
        titulo(" ANIMALES DEL REFUGIO")
        print("  1. Cargar un animal nuevo")
        print("  2. Ver listado de animales")
        print("  3. Buscar un animal")
        print("  4. Cambiar el estado de un animal")
        print("  5. Dar de baja un animal")
        print("  9. Volver al menú principal")
        opcion = elegir_opcion({"1", "2", "3", "4", "5", "9"})
        if opcion == "1":
            cargar_animal()
        elif opcion == "2":
            listar_animales()
        elif opcion == "3":
            buscar_animal()
        elif opcion == "4":
            cambiar_estado_animal()
        elif opcion == "5":
            dar_de_baja_animal()
        elif opcion == "9":
            break

if __name__ == "__main__":
    menu_animales()