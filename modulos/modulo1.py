from main import titulo, elegir_opcion, pedir_entero, pedir_fecha, siguiente_id, confirmar, animales, atenciones, separador

ESTADOS_ANIMAL = ("en_refugio", "en_adopcion", "adoptado")
ESPECIES = ("perro", "gato", "otro")


def menu_animales():
    while True:
        titulo("ANIMALES DEL REFUGIO")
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
            dar_baja_animal()
        elif opcion == "9":
            break


def cargar_animal():
    titulo("NUEVO ANIMAL")
    nombre = input("Nombre: ").strip()

    print("Especie: 1) perro  2) gato  3) otro")
    idx = pedir_entero("Elegí (1-3): ", 1, 3)
    especie = ESPECIES[idx - 1]

    edad = pedir_entero("Edad aproximada (años): ", 0)
    fecha_ingreso = pedir_fecha("Fecha de ingreso")
    historia = input("Historia de cómo llegó: ").strip()

    animal = {
        "id": siguiente_id(animales),
        "nombre": nombre,
        "especie": especie,
        "edad_aproximada": edad,
        "fecha_ingreso": fecha_ingreso,
        "estado": "en_refugio",
        "historia": historia,
    }
    animales.append(animal)
    print(f"\n  {nombre} fue dado de alta con ficha #{animal['id']}.")


def _mostrar_animal(a):
    separador()
    print(f"  Ficha #{a['id']}  |  {a['nombre'].upper()}  ({a['especie']})")
    print(f"  Edad: {a['edad_aproximada']} años  |  Estado: {a['estado']}")
    print(f"  Ingreso: {a['fecha_ingreso'].strftime('%d/%m/%Y')}")
    print(f"  Historia: {a['historia']}")


def listar_animales():
    titulo("LISTADO DE ANIMALES")
    print("  Filtrar por: 1) Todos  2) En refugio  3) En adopción  4) Adoptados")
    opcion = elegir_opcion({"1", "2", "3", "4"})
    filtros = {
        "1": None,
        "2": "en_refugio",
        "3": "en_adopcion",
        "4": "adoptado",
    }
    estado_filtro = filtros[opcion]
    lista = [a for a in animales if estado_filtro is None or a["estado"] == estado_filtro]

    if not lista:
        print("  No hay animales que coincidan.")
        return
    for a in lista:
        _mostrar_animal(a)
    separador()
    print(f"  Total: {len(lista)} animal/es.")


def _buscar_por_nombre_o_id():
    texto = input("Ingresá nombre o número de ficha: ").strip()
    if texto.isdigit():
        resultado = [a for a in animales if a["id"] == int(texto)]
    else:
        resultado = [a for a in animales if texto.lower() in a["nombre"].lower()]
    return resultado


def buscar_animal():
    titulo("BUSCAR ANIMAL")
    resultados = _buscar_por_nombre_o_id()
    if not resultados:
        print("  No se encontró ningún animal con ese criterio.")
        return
    for a in resultados:
        _mostrar_animal(a)
        # Mostrar historial veterinario si tiene
        historial = [v for v in atenciones if v["id_animal"] == a["id"]]
        if historial:
            print(f"  --- Historial veterinario ({len(historial)} registro/s) ---")
            for v in historial:
                print(f"    [{v['fecha'].strftime('%d/%m/%Y')}] {v['tipo'].upper()} — {v['observaciones']}")
    separador()


def cambiar_estado_animal():
    titulo("CAMBIAR ESTADO DE ANIMAL")
    resultados = _buscar_por_nombre_o_id()
    if not resultados:
        print("  No se encontró ningún animal.")
        return
    animal = resultados[0]
    _mostrar_animal(animal)
    print("\n  Nuevo estado:")
    print("  1) en_refugio  2) en_adopcion  3) adoptado")
    idx = pedir_entero("Elegí (1-3): ", 1, 3)
    animal["estado"] = ESTADOS_ANIMAL[idx - 1]
    print(f"Estado actualizado a '{animal['estado']}'.")


def dar_baja_animal():
    titulo("DAR DE BAJA ANIMAL")
    resultados = _buscar_por_nombre_o_id()
    if not resultados:
        print("  No se encontró ningún animal.")
        return
    animal = resultados[0]
    _mostrar_animal(animal)
    if confirmar(f"¿Dar de baja a {animal['nombre']}? Esta acción no se puede deshacer."):
        animales.remove(animal)
        print(f"   {animal['nombre']} fue dado de baja.")
    else:
        print("  Operación cancelada.")  