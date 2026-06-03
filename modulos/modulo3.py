import json
import os
from datetime import datetime, date

# ─────────────────────────────────────────
#  MEMORIA LOCAL
# ─────────────────────────────────────────
adopciones = []
adoptantes = []
animales = []

# ─────────────────────────────────────────
#  MANEJO DE ARCHIVOS JSON
# ─────────────────────────────────────────
def guardar_datos_json():
    adopciones_temp = []
    for op in adopciones:
        copia = op.copy()
        if isinstance(copia["fecha_adopcion"], (date, datetime)):
            copia["fecha_adopcion"] = copia["fecha_adopcion"].strftime("%Y-%m-%d")
        adopciones_temp.append(copia)
        
    with open("adopciones.json", "w", encoding="utf-8") as archivo:
        json.dump(adopciones_temp, archivo, ensure_ascii=False, indent=4)

def cargar_datos_json():
    global adopciones, adoptantes, animales
    if os.path.exists("adopciones.json"):
        with open("adopciones.json", "r", encoding="utf-8") as archivo:
            datos_cargados = json.load(archivo)
            adopciones = []
            for op in datos_cargados:
                op["fecha_adopcion"] = datetime.strptime(op["fecha_adopcion"], "%Y-%m-%d").date()
                adopciones.append(op)
                
    if os.path.exists("adoptantes.json"):
        with open("adoptantes.json", "r", encoding="utf-8") as archivo:
            adoptantes = json.load(archivo)
            
    if os.path.exists("animales.json"):
        with open("animales.json", "r", encoding="utf-8") as archivo:
            animales = json.load(archivo)
    else:
        animales = [
            {"id": 1, "nombre": "Firulais", "especie": "perro", "estado": "en_refugio"},
            {"id": 2, "nombre": "Michi", "especie": "gato", "estado": "en_refugio"}
        ]

# ─────────────────────────────────────────
#  HERRAMIENTAS AUXILIARES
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
                print(f"  [!] Ingresá un número mayor o igual a {minimo}.")
                continue
            if maximo is not None and valor > maximo:
                print(f"  [!] Ingresá un número menor o igual a {maximo}.")
                continue
            return valor
        print("  [!] Eso no es un número válido. Intentá de nuevo.")

def pedir_fecha(mensaje):
    while True:
        print(f"{mensaje} (Enter para usar la fecha de hoy)")
        fecha_str = input("Formato DD/MM/AAAA: ").strip()
        if not fecha_str:
            return date.today()
        try:
            return datetime.strptime(fecha_str, "%d/%m/%Y").date()
        except ValueError:
            print("  [!] Formato incorrecto. Usá DD/MM/AAAA.")

def confirmar(mensaje):
    resp = input(f"  [?] {mensaje} (s/n): ").strip().lower()
    return resp == "s"

def elegir_opcion(opciones_validas):
    while True:
        opcion = input("¿Qué querés hacer? ").strip()
        if opcion in opciones_validas:
            return opcion
        print("  [!] Opción no válida. Probá de nuevo.")

def separador():
    print("─" * 51)

def titulo(texto):
    print()
    print("═" * 51)
    print(f"  {texto}")
    print("═" * 51)

# ─────────────────────────────────────────
#  MÓDULO 3: ACCIONES DE ADOPCIONES
# ─────────────────────────────────────────
def registrar_adopcion():
    titulo("NUEVA ADOPCIÓN")
    id_animal = pedir_entero("Número de ficha del animal: ")
    
    # Búsqueda tradicional con FOR
    animal = None
    for a in animales:
        if a["id"] == id_animal:
            animal = a
            break
            
    if not animal:
        print("  [!] No existe un animal con ese número de ficha.")
        return

    dni = input("DNI de la familia adoptante: ").strip()
    
    # Búsqueda tradicional con FOR
    adoptante = None
    for a in adoptantes:
        if a["dni"] == dni:
            adoptante = a
            break
            
    if not adoptante:
        print("  [!] No existe una familia con ese DNI.")
        return

    fecha = pedir_fecha("Fecha de adopción")

    adopcion = {
        "id": siguiente_id(adopciones),
        "id_animal": animal["id"],
        "id_adoptante": adoptante["id"],
        "fecha_adopcion": fecha,
        "seguimientos": [],
        "estado": "activa",
    }
    adopciones.append(adopcion)
    animal["estado"] = "adoptado"
    
    guardar_datos_json()
    print(f"\n  [OK] Adopción registrada (ID #{adopcion['id']}).")
    print(f"  [Info] {animal['nombre']} ahora figura como 'adoptado' automáticamente.")

def _mostrar_adopcion(op):
    separador()
    
    # Búsquedas tradicionales con FOR
    animal = None
    for a in animales:
        if a["id"] == op["id_animal"]:
            animal = a
            break
            
    adoptante = None
    for a in adoptantes:
        if a["id"] == op["id_adoptante"]:
            adoptante = a
            break
            
    nombre_animal = animal["nombre"] if animal else f"Animal #{op['id_animal']}"
    nombre_ad = adoptante["nombre_completo"] if adoptante else f"Adoptante #{op['id_adoptante']}"
    
    print(f"  Adopción #{op['id']}  |  Estado: {op['estado']}")
    print(f"  Animal: {nombre_animal}  |  Familia: {nombre_ad}")
    print(f"  Fecha: {op['fecha_adopcion'].strftime('%d/%m/%Y')}")
    if op["seguimientos"]:
        print("  Seguimientos:")
        for i, nota in enumerate(op["seguimientos"], 1):
            print(f"    {i}. {nota}")

def listar_adopciones():
    titulo("TODAS LAS ADOPCIONES")
    if not adopciones:
        print("  No hay adopciones registradas.")
        return
    for op in adopciones:
        _mostrar_adopcion(op)
    separador()
    print(f"  Total: {len(adopciones)} adopción/es.")

def buscar_adopcion():
    titulo("BUSCAR ADOPCIÓN")
    print("  Buscar por: 1) Número de ficha del animal  2) DNI de la familia")
    opcion = elegir_opcion({"1", "2"})
    
    resultados = []
    if opcion == "1":
        id_animal = pedir_entero("Número de ficha: ")
        for op in adopciones:
            if op["id_animal"] == id_animal:
                resultados.append(op)
    else:
        dni = input("DNI: ").strip()
        adoptante = None
        for a in adoptantes:
            if a["dni"] == dni:
                adoptante = a
                break
                
        if not adoptante:
            print("  [!] No existe una familia con ese DNI.")
            return
            
        for op in adopciones:
            if op["id_adoptante"] == adoptante["id"]:
                resultados.append(op)

    if not resultados:
        print("  No se encontraron adopciones.")
        return
    for op in resultados:
        _mostrar_adopcion(op)
    separador()

def agregar_seguimiento():
    titulo("AGREGAR NOTA DE SEGUIMIENTO")
    id_adopcion = pedir_entero("ID de la adopción: ")
    
    adopcion = None
    for op in adopciones:
        if op["id"] == id_adopcion:
            adopcion = op
            break
            
    if not adopcion:
        print("  [!] No existe una adopción con ese ID.")
        return
        
    nota = input("Nota de seguimiento: ").strip()
    adopcion["seguimientos"].append(nota)
    guardar_datos_json()
    print("  [OK] Nota agregada.")

def revertir_adopcion():
    titulo("REVERTIR ADOPCIÓN")
    id_adopcion = pedir_entero("ID de la adopción: ")
    
    adopcion = None
    for op in adopciones:
        if op["id"] == id_adopcion:
            adopcion = op
            break
            
    if not adopcion:
        print("  [!] No existe una adopción con ese ID.")
        return
        
    _mostrar_adopcion(adopcion)
    if confirmar("¿Marcar esta adopción como revertida?"):
        adopcion["estado"] = "revertida"
        
        animal = None
        for a in animales:
            if a["id"] == adopcion["id_animal"]:
                animal = a
                break
                
        if animal:
            animal["estado"] = "en_refugio"
            print(f"  [Info] {animal['nombre']} volvió al refugio y su estado fue actualizado.")
        
        guardar_datos_json()
        print("  [OK] Adopción revertida.")
    else:
        print("  Operación cancelada.")

def menu_adopciones():
    cargar_datos_json()
    while True:
        titulo("ADOPCIONES")
        print("  1. Registrar nueva adopción")
        print("  2. Ver todas las adopciones")
        print("  3. Buscar adopción")
        print("  4. Agregar nota de seguimiento")
        print("  5. Marcar adopción como revertida")
        print("  9. Volver al menú principal")
        opcion = elegir_opcion({"1", "2", "3", "4", "5", "9"})
        if opcion == "1":
            registrar_adopcion()
        elif opcion == "2":
            listar_adopciones()
        elif opcion == "3":
            buscar_adopcion()
        elif opcion == "4":
            agregar_seguimiento()
        elif opcion == "5":
            revertir_adopcion()
        elif opcion == "9":
            break

if __name__ == "__main__":
    menu_adoptantes = menu_adopciones
    menu_adopciones()