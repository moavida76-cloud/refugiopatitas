import json
import os
from datetime import date

# ─────────────────────────────────────────
# MEMORIA LOCAL
# ─────────────────────────────────────────

animales = []

# ─────────────────────────────────────────
# MANEJO DE JSON
# ─────────────────────────────────────────

def guardar_datos_json():
    with open("animales.json", "w", encoding="utf-8") as archivo:
        json.dump(animales, archivo, ensure_ascii=False, indent=4)


def cargar_datos_json():
    global animales

    if os.path.exists("animales.json"):
        with open("animales.json", "r", encoding="utf-8") as archivo:
            try:
                datos = json.load(archivo)

                if isinstance(datos, list):
                    animales = datos
                else:
                    animales = []

            except json.JSONDecodeError:
                animales = []

    else:
        animales = []


# ─────────────────────────────────────────
# FUNCIONES AUXILIARES
# ─────────────────────────────────────────

def obtener_siguiente_id():

    if len(animales) == 0:
        return 1

    return max(animal["id"] for animal in animales) + 1


def pedir_entero(mensaje):

    while True:

        dato = input(mensaje).strip()

        if dato.isdigit():
            return int(dato)

        print("Error. Debe ingresar un número.")


# ─────────────────────────────────────────
#  ANIMALES
# ─────────────────────────────────────────

def cargar_animal():

    cargar_datos_json()

    print("\n--- CARGAR NUEVO ANIMAL ---")

    nuevo_animal = {
        "id": obtener_siguiente_id(),
        "nombre": input("Nombre: ").strip(),
        "especie": input("Especie: ").strip(),
        "edad_aproximada": pedir_entero("Edad aproximada: "),
        "fecha_ingreso": date.today().isoformat(),
        "estado": "en_refugio",
        "historia": input("Breve historia: ").strip()
    }

    animales.append(nuevo_animal)

    guardar_datos_json()

    print(f"\nAnimal cargado correctamente. ID asignado: {nuevo_animal['id']}")


def listar_animales():

    cargar_datos_json()

    print("\n--- LISTADO DE ANIMALES ---")

    if len(animales) == 0:
        print("No hay animales registrados.")
        return

    for animal in animales:

        print("-" * 40)
        print("ID:", animal["id"])
        print("Nombre:", animal["nombre"])
        print("Especie:", animal["especie"])
        print("Edad:", animal["edad_aproximada"])
        print("Fecha ingreso:", animal["fecha_ingreso"])
        print("Estado:", animal["estado"])
        print("Historia:", animal["historia"])


def buscar_animal():

    cargar_datos_json()

    criterio = input("Ingrese nombre o ID: ").strip()

    encontrados = []

    for animal in animales:

        if (
            str(animal.get("id")) == criterio
            or criterio.lower() in animal.get("nombre", "").lower()
        ):
            encontrados.append(animal)

    if len(encontrados) == 0:
        print("No se encontraron coincidencias.")
        return

    for animal in encontrados:
        print("-" * 40)
        print("ID:", animal["id"])
        print("Nombre:", animal["nombre"])
        print("Especie:", animal["especie"])
        print("Estado:", animal["estado"])


def modificar_animal():

    cargar_datos_json()

    id_buscado = pedir_entero("Ingrese el ID del animal: ")

    for animal in animales:

        if animal["id"] == id_buscado:

            print("Deje vacío para no modificar.")

            nombre = input("Nuevo nombre: ").strip()
            especie = input("Nueva especie: ").strip()
            historia = input("Nueva historia: ").strip()

            if nombre:
                animal["nombre"] = nombre

            if especie:
                animal["especie"] = especie

            if historia:
                animal["historia"] = historia

            guardar_datos_json()

            print("Animal modificado correctamente.")
            return

    print("No existe un animal con ese ID.")


def eliminar_animal():

    cargar_datos_json()

    id_buscado = pedir_entero("Ingrese el ID del animal a eliminar: ")

    for animal in animales:

        if animal["id"] == id_buscado:

            animales.remove(animal)

            guardar_datos_json()

            print("Animal eliminado correctamente.")
            return

    print("No existe un animal con ese ID.")


# ─────────────────────────────────────────
# MENÚ
# ─────────────────────────────────────────

def menu_animales():

    while True:

        print("\n══════════════════════════════")
        print("      ANIMALES DEL REFUGIO")
        print("══════════════════════════════")
        print("1. Cargar animal")
        print("2. Listar animales")
        print("3. Buscar animal")
        print("4. Modificar animal")
        print("5. Eliminar animal")
        print("0. Volver")
        print("══════════════════════════════")

        opcion = input("Opción: ")

        if opcion == "1":
            cargar_animal()

        elif opcion == "2":
            listar_animales()

        elif opcion == "3":
            buscar_animal()

        elif opcion == "4":
            modificar_animal()

        elif opcion == "5":
            eliminar_animal()

        elif opcion == "0":
            break

        else:
            print("Opción inválida.")

