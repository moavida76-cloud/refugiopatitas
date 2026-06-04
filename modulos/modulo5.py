import json
import os
from datetime import datetime, date

# ─────────────────────────────────────────
# MEMORIA LOCAL
# ─────────────────────────────────────────
colaboradores = []
animales = []

# ─────────────────────────────────────────
# MANEJO DE JSON
# ─────────────────────────────────────────
def guardar_datos_json():

    datos_guardar = []

    for col in colaboradores:

        copia = col.copy()

        if isinstance(copia["ultimo_aporte"], (date, datetime)):
            copia["ultimo_aporte"] = copia["ultimo_aporte"].strftime("%Y-%m-%d")

        datos_guardar.append(copia)

    with open("colaboradores.json", "w", encoding="utf-8") as archivo:
        json.dump(datos_guardar, archivo, ensure_ascii=False, indent=4)


def cargar_datos_json():

    global colaboradores, animales

    if os.path.exists("colaboradores.json"):

        with open("colaboradores.json", "r", encoding="utf-8") as archivo:

            datos = json.load(archivo)

            colaboradores = []

            for col in datos:

                col["ultimo_aporte"] = datetime.strptime(
                    col["ultimo_aporte"],
                    "%Y-%m-%d"
                ).date()

                colaboradores.append(col)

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
TIPOS_APORTE = (
    "voluntariado",
    "donacion",
    "ambos"
)

# ─────────────────────────────────────────
# ALTA
# ─────────────────────────────────────────
def registrar_colaborador():

    titulo("NUEVO COLABORADOR")

    nombre = input(
        "Nombre completo: "
    ).strip()

    telefono = input(
        "Teléfono: "
    ).strip()

    print()
    print("1. Voluntariado")
    print("2. Donación")
    print("3. Ambos")

    opcion = pedir_entero(
        "Elegí una opción: ",
        1,
        3
    )

    tipo_aporte = TIPOS_APORTE[opcion - 1]

    tarea_o_recurso = input(
        "Tarea o recurso que aporta: "
    ).strip()

    ultimo_aporte = pedir_fecha(
        "Fecha del último aporte (DD/MM/AAAA): "
    )

    total_aportes = pedir_entero(
        "Cantidad total de aportes: ",
        0
    )

    rescates = []

    if tipo_aporte in ("voluntariado", "ambos"):

        respuesta = input(
            "¿Participó en rescates? (s/n): "
        ).lower()

        while respuesta == "s":

            id_animal = pedir_entero(
                "ID del animal rescatado: "
            )

            rescates.append(id_animal)

            respuesta = input(
                "¿Agregar otro rescate? (s/n): "
            ).lower()

    colaborador = {
        "id": siguiente_id(colaboradores),
        "nombre_completo": nombre,
        "telefono": telefono,
        "tipo_aporte": tipo_aporte,
        "tarea_o_recurso": tarea_o_recurso,
        "ultimo_aporte": ultimo_aporte,
        "total_aportes": total_aportes,
        "rescates": rescates
    }

    colaboradores.append(colaborador)

    guardar_datos_json()

    print("Colaborador registrado correctamente.")


# ─────────────────────────────────────────
# MOSTRAR
# ─────────────────────────────────────────
def mostrar_colaborador(col):

    separador()

    print(f"ID #{col['id']}")
    print(f"Nombre: {col['nombre_completo']}")
    print(f"Teléfono: {col['telefono']}")
    print(f"Tipo de aporte: {col['tipo_aporte']}")
    print(f"Tarea/Recurso: {col['tarea_o_recurso']}")
    print(
        f"Último aporte: "
        f"{col['ultimo_aporte'].strftime('%d/%m/%Y')}"
    )
    print(
        f"Total de aportes: "
        f"{col['total_aportes']}"
    )

    if col["rescates"]:

        print("Animales rescatados:")

        for id_animal in col["rescates"]:

            nombre = f"Animal #{id_animal}"

            for a in animales:
                if a["id"] == id_animal:
                    nombre = a["nombre"]
                    break

            print(f" - {nombre}")


# ─────────────────────────────────────────
# LISTAR
# ─────────────────────────────────────────
def listar_colaboradores():

    titulo("LISTADO DE COLABORADORES")

    if not colaboradores:
        print("No hay colaboradores.")
        return

    for col in colaboradores:
        mostrar_colaborador(col)


# ─────────────────────────────────────────
# FILTRAR POR TIPO
# ─────────────────────────────────────────
def filtrar_por_tipo():

    titulo("FILTRAR POR TIPO")

    tipo = input(
        "voluntariado / donacion / ambos: "
    ).lower()

    encontrados = []

    for col in colaboradores:

        if col["tipo_aporte"] == tipo:
            encontrados.append(col)

    if not encontrados:
        print("No se encontraron registros.")
        return

    for col in encontrados:
        mostrar_colaborador(col)


# ─────────────────────────────────────────
# BUSCAR
# ─────────────────────────────────────────
def buscar_colaborador():

    titulo("BUSCAR COLABORADOR")

    texto = input(
        "Nombre o tarea/recurso: "
    ).strip().lower()

    encontrados = []

    for col in colaboradores:

        if texto in col["nombre_completo"].lower():

            encontrados.append(col)

        elif texto in col["tarea_o_recurso"].lower():

            encontrados.append(col)

    if not encontrados:
        print("No se encontraron resultados.")
        return

    for col in encontrados:
        mostrar_colaborador(col)


# ─────────────────────────────────────────
# ACTUALIZAR FECHA APORTE
# ─────────────────────────────────────────
def actualizar_aporte():

    titulo("ACTUALIZAR APORTE")

    id_col = pedir_entero(
        "ID del colaborador: "
    )

    colaborador = None

    for col in colaboradores:

        if col["id"] == id_col:
            colaborador = col
            break

    if not colaborador:
        print("No existe.")
        return

    colaborador["ultimo_aporte"] = pedir_fecha(
        "Nueva fecha (DD/MM/AAAA): "
    )

    colaborador["total_aportes"] += 1

    guardar_datos_json()

    print("Aporte actualizado.")


# ─────────────────────────────────────────
# ELIMINAR
# ─────────────────────────────────────────
def eliminar_colaborador():

    titulo("ELIMINAR COLABORADOR")

    id_col = pedir_entero(
        "ID del colaborador: "
    )

    colaborador = None

    for col in colaboradores:

        if col["id"] == id_col:
            colaborador = col
            break

    if not colaborador:
        print("No existe.")
        return

    confirmar = input(
        "¿Eliminar colaborador? (s/n): "
    ).lower()

    if confirmar == "s":

        colaboradores.remove(colaborador)

        guardar_datos_json()

        print("Colaborador eliminado.")


# ─────────────────────────────────────────
# MENÚ
# ─────────────────────────────────────────
def menu_colaboradores():

    cargar_datos_json()

    while True:

        titulo("VOLUNTARIOS Y DONANTES")

        print("1. Registrar colaborador")
        print("2. Listar colaboradores")
        print("3. Filtrar por tipo")
        print("4. Buscar colaborador")
        print("5. Actualizar aporte")
        print("6. Eliminar colaborador")
        print("9. Volver")

        opcion = elegir_opcion(
            {"1", "2", "3", "4", "5", "6", "9"}
        )

        if opcion == "1":
            registrar_colaborador()

        elif opcion == "2":
            listar_colaboradores()

        elif opcion == "3":
            filtrar_por_tipo()

        elif opcion == "4":
            buscar_colaborador()

        elif opcion == "5":
            actualizar_aporte()

        elif opcion == "6":
            eliminar_colaborador()

        elif opcion == "9":
            break


if __name__ == "__main__":
    menu_colaboradores()
