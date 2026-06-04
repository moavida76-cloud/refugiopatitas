import json
import os
from datetime import datetime, date

# ─────────────────────────────────────────
# MEMORIA LOCAL
# ─────────────────────────────────────────
atenciones = []
animales = []

# ─────────────────────────────────────────
# MANEJO DE ARCHIVOS JSON
# ─────────────────────────────────────────
def guardar_datos_json():
    datos_guardar = []

    for at in atenciones:
        copia = at.copy()

        if isinstance(copia["fecha"], (date, datetime)):
            copia["fecha"] = copia["fecha"].strftime("%Y-%m-%d")

        if copia["proxima_atencion"] is not None:
            if isinstance(copia["proxima_atencion"], (date, datetime)):
                copia["proxima_atencion"] = copia["proxima_atencion"].strftime("%Y-%m-%d")

        datos_guardar.append(copia)

    with open("atenciones.json", "w", encoding="utf-8") as archivo:
        json.dump(datos_guardar, archivo, ensure_ascii=False, indent=4)


def cargar_datos_json():
    global atenciones, animales

    if os.path.exists("atenciones.json"):
        with open("atenciones.json", "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

            atenciones = []

            for at in datos:
                at["fecha"] = datetime.strptime(
                    at["fecha"],
                    "%Y-%m-%d"
                ).date()

                if at["proxima_atencion"]:
                    at["proxima_atencion"] = datetime.strptime(
                        at["proxima_atencion"],
                        "%Y-%m-%d"
                    ).date()

                atenciones.append(at)

    if os.path.exists("animales.json"):
        with open("animales.json", "r", encoding="utf-8") as archivo:
            animales = json.load(archivo)


# ─────────────────────────────────────────
# HERRAMIENTAS AUXILIARES
# ─────────────────────────────────────────
def siguiente_id(lista):
    if not lista:
        return 1

    max_id = 0

    for r in lista:
        if r["id"] > max_id:
            max_id = r["id"]

    return max_id + 1


def pedir_entero(mensaje, minimo=None, maximo=None):
    while True:
        texto = input(mensaje).strip()

        if texto.isdigit():
            valor = int(texto)

            if minimo is not None and valor < minimo:
                print("Número demasiado chico.")
                continue

            if maximo is not None and valor > maximo:
                print("Número demasiado grande.")
                continue

            return valor

        print("Ingresá un número válido.")


def pedir_fecha(mensaje):
    while True:
        fecha_str = input(mensaje).strip()

        try:
            return datetime.strptime(
                fecha_str,
                "%d/%m/%Y"
            ).date()

        except ValueError:
            print("Formato incorrecto. Usá DD/MM/AAAA.")


def elegir_opcion(opciones):
    while True:
        opcion = input("¿Qué querés hacer? ").strip()

        if opcion in opciones:
            return opcion

        print("Opción no válida.")


def titulo(texto):
    print()
    print("═" * 51)
    print(f"  {texto}")
    print("═" * 51)


def separador():
    print("─" * 51)


# ─────────────────────────────────────────
# TUPLA REQUERIDA POR CONSIGNA
# ─────────────────────────────────────────
TIPOS_ATENCION = (
    "vacuna",
    "desparasitacion",
    "control",
    "cirugia",
    "otro"
)


# ─────────────────────────────────────────
# REGISTRAR ATENCIÓN
# ─────────────────────────────────────────
def registrar_atencion():

    titulo("NUEVA ATENCIÓN VETERINARIA")

    id_animal = pedir_entero(
        "ID del animal: "
    )

    animal = None

    for a in animales:
        if a["id"] == id_animal:
            animal = a
            break

    if not animal:
        print("No existe un animal con ese ID.")
        return

    fecha = pedir_fecha(
        "Fecha (DD/MM/AAAA): "
    )

    print()
    print("1. Vacuna")
    print("2. Desparasitación")
    print("3. Control")
    print("4. Cirugía")
    print("5. Otro")

    opcion = pedir_entero(
        "Elegí una opción: ",
        1,
        5
    )

    tipo = TIPOS_ATENCION[opcion - 1]

    observaciones = input(
        "Observaciones: "
    ).strip()

    tiene_proxima = input(
        "¿Tiene próxima atención? (s/n): "
    ).lower()

    proxima = None

    if tiene_proxima == "s":
        proxima = pedir_fecha(
            "Próxima atención (DD/MM/AAAA): "
        )

    atencion = {
        "id": siguiente_id(atenciones),
        "id_animal": id_animal,
        "fecha": fecha,
        "tipo": tipo,
        "observaciones": observaciones,
        "proxima_atencion": proxima
    }

    atenciones.append(atencion)

    guardar_datos_json()

    print("Atención registrada correctamente.")


# ─────────────────────────────────────────
# MOSTRAR
# ─────────────────────────────────────────
def mostrar_atencion(at):

    nombre_animal = "Desconocido"

    for a in animales:
        if a["id"] == at["id_animal"]:
            nombre_animal = a["nombre"]
            break

    separador()

    print(f"Atención #{at['id']}")
    print(f"Animal: {nombre_animal}")
    print(
        f"Fecha: {at['fecha'].strftime('%d/%m/%Y')}"
    )
    print(f"Tipo: {at['tipo']}")
    print(
        f"Observaciones: {at['observaciones']}"
    )

    if at["proxima_atencion"]:
        print(
            f"Próxima atención: "
            f"{at['proxima_atencion'].strftime('%d/%m/%Y')}"
        )


# ─────────────────────────────────────────
# LISTAR
# ─────────────────────────────────────────
def listar_atenciones():

    titulo("ATENCIONES REGISTRADAS")

    if not atenciones:
        print("No hay registros.")
        return

    for at in atenciones:
        mostrar_atencion(at)


# ─────────────────────────────────────────
# BUSCAR POR ANIMAL
# ─────────────────────────────────────────
def buscar_por_animal():

    titulo("HISTORIAL DE UN ANIMAL")

    id_animal = pedir_entero(
        "ID del animal: "
    )

    encontrados = []

    for at in atenciones:
        if at["id_animal"] == id_animal:
            encontrados.append(at)

    if not encontrados:
        print("No se encontraron registros.")
        return

    for at in encontrados:
        mostrar_atencion(at)


# ─────────────────────────────────────────
# BUSCAR POR TIPO
# ─────────────────────────────────────────
def buscar_por_tipo():

    titulo("BUSCAR POR TIPO")

    tipo = input(
        "Tipo: "
    ).strip().lower()

    encontrados = []

    for at in atenciones:
        if at["tipo"] == tipo:
            encontrados.append(at)

    if not encontrados:
        print("No se encontraron registros.")
        return

    for at in encontrados:
        mostrar_atencion(at)


# ─────────────────────────────────────────
# MODIFICAR OBSERVACIONES
# ─────────────────────────────────────────
def modificar_observaciones():

    titulo("MODIFICAR OBSERVACIONES")

    id_atencion = pedir_entero(
        "ID de atención: "
    )

    atencion = None

    for at in atenciones:
        if at["id"] == id_atencion:
            atencion = at
            break

    if not atencion:
        print("No existe.")
        return

    nueva_obs = input(
        "Nueva observación: "
    ).strip()

    atencion["observaciones"] = nueva_obs

    guardar_datos_json()

    print("Observación actualizada.")


# ─────────────────────────────────────────
# ELIMINAR
# ─────────────────────────────────────────
def eliminar_atencion():

    titulo("ELIMINAR ATENCIÓN")

    id_atencion = pedir_entero(
        "ID de atención: "
    )

    atencion = None

    for at in atenciones:
        if at["id"] == id_atencion:
            atencion = at
            break

    if not atencion:
        print("No existe.")
        return

    confirmar = input(
        "¿Eliminar? (s/n): "
    ).lower()

    if confirmar == "s":

        atenciones.remove(atencion)

        guardar_datos_json()

        print("Registro eliminado.")


# ─────────────────────────────────────────
# MENÚ
# ─────────────────────────────────────────
def menu_veterinaria():

    cargar_datos_json()

    while True:

        titulo("ATENCIÓN VETERINARIA")

        print("1. Registrar atención")
        print("2. Ver todas las atenciones")
        print("3. Ver historial de un animal")
        print("4. Buscar por tipo")
        print("5. Modificar observaciones")
        print("6. Eliminar atención")
        print("9. Volver")

        opcion = elegir_opcion(
            {"1","2","3","4","5","6","9"}
        )

        if opcion == "1":
            registrar_atencion()

        elif opcion == "2":
            listar_atenciones()

        elif opcion == "3":
            buscar_por_animal()

        elif opcion == "4":
            buscar_por_tipo()

        elif opcion == "5":
            modificar_observaciones()

        elif opcion == "6":
            eliminar_atencion()

        elif opcion == "9":
            break


if __name__ == "__main__":
    menu_veterinaria()
