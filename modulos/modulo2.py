from rich.console import Console
from rich.table import Table

console = Console()
import json
import os
from datetime import date

# ─────────────────────────────────────────
#  MEMORIA LOCAL DE ESTE MÓDULO
# ─────────────────────────────────────────
adoptantes = []
adopciones = []
animales = []

# ─────────────────────────────────────────
#   JSON 
# ─────────────────────────────────────────
def guardar_datos_json():
    with open("adoptantes.json", "w", encoding="utf-8") as archivo:
        json.dump(adoptantes, archivo, ensure_ascii=False, indent=4)

def cargar_datos_json():
    global adoptantes
    if os.path.exists("adoptantes.json"):
        with open("adoptantes.json", "r", encoding="utf-8") as archivo:
            adoptantes = json.load(archivo)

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

def pedir_email(mensaje):
    while True:
        email = input(mensaje).strip()
        if "@" in email:
            return email
        print("  [!] El email debe contener '@'. Intentá de nuevo.")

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
#  MÓDULO 2: ACCIONES DE FAMILIAS ADOPTANTES
# ─────────────────────────────────────────
TIPOS_VIVIENDA = ("casa con patio", "departamento", "casa sin patio")

def registrar_adoptante():
    titulo("NUEVA FAMILIA ADOPTANTE")
    dni = input("DNI: ").strip()
    
    dni_existe = False
    for a in adoptantes:
        if a["dni"] == dni:
            dni_existe = True
            break
            
    if dni_existe:
        print("  [!] Ya existe una familia con ese DNI.")
        return
        
    nombre = input("Nombre completo: ").strip()
    telefono = input("Teléfono: ").strip()
    email = pedir_email("Email: ")
    print("Tipo de vivienda: 1) Casa con patio  2) Departamento  3) Casa sin patio")
    idx = pedir_entero("Elegí (1-3): ", 1, 3)
    vivienda = TIPOS_VIVIENDA[idx - 1]
    mascotas = input("¿Tiene otras mascotas? (s/n): ").strip().lower() == "s"

    adoptante = {
        "id": siguiente_id(adoptantes),
        "dni": dni,
        "nombre_completo": nombre,
        "telefono": telefono,
        "email": email,
        "vivienda": vivienda,
        "tiene_otras_mascotas": mascotas,
    }
    adoptantes.append(adoptante)
    guardar_datos_json()
    print(f"\n  [OK] {nombre} registrada/o con ID #{adoptante['id']}.")

def _mostrar_adoptante(ad):
    separador()
    print(f"  ID #{ad['id']}  |  {ad['nombre_completo']}")
    print(f"  DNI: {ad['dni']}  |  Tel: {ad['telefono']}  |  Email: {ad['email']}")
    print(f"  Vivienda: {ad['vivienda']}  |  Otras mascotas: {'Sí' if ad['tiene_otras_mascotas'] else 'No'}")

def listar_adoptantes():
    titulo("LISTADO DE FAMILIAS")
    
    # 1. Si la lista está vacía, aviso en amarillo
    if not adoptantes:
        console.print("[bold yellow]⚠ No hay familias registradas en el sistema.[/bold yellow]")
        return
    
    # 2. Crea la tabla 
    tabla = Table(title="📋 REGISTRO DE FAMILIAS ADOPTANTES", title_style="bold cyan")
    
    # 3Define las columnas
    tabla.add_column("ID", justify="center", style="yellow", no_wrap=True)
    tabla.add_column("Nombre Completo", style="bold white")
    tabla.add_column("DNI", justify="center", style="magenta")
    tabla.add_column("Teléfono de Contacto", style="green")
    
    for ad in adoptantes:
        tabla.add_row(
            str(ad["id"]),
            str(ad["nombre_completo"]),
            str(ad["dni"]),
            str(ad["telefono"])
        )
        
    # 5. Imprime la tabla
    console.print(tabla)
    console.print(f"\n Total: [cyan]{len(adoptantes)}[/cyan] familia/s.\n")

def _buscar_adoptante_por_dni_o_nombre():
    texto = input("Ingresá DNI o nombre: ").strip()
    resultados = []

    for a in adoptantes:
        if texto.isdigit():
            if a["dni"] == texto:
                resultados.append(a)
        else:
            if texto.lower() in a["nombre_completo"].lower():
                resultados.append(a)
    return resultados

def buscar_adoptante():
    titulo("BUSCAR FAMILIA")
    resultados = _buscar_adoptante_por_dni_o_nombre()
    if not resultados:
        print("  No se encontró ninguna familia con ese criterio.")
        return
    for ad in resultados:
        _mostrar_adoptante(ad)
    separador()

def actualizar_adoptante():
    titulo("ACTUALIZAR DATOS DE CONTACTO")
    resultados = _buscar_adoptante_por_dni_o_nombre()
    if not resultados:
        print("  No se encontró ninguna familia.")
        return
    ad = resultados[0]
    _mostrar_adoptante(ad)
    print("\n  (Enter para dejar el valor actual)")
    telefono = input(f"  Nuevo teléfono [{ad['telefono']}]: ").strip()
    if telefono:
        ad["telefono"] = telefono
    email = input(f"  Nuevo email [{ad['email']}]: ").strip()
    if email:
        if "@" not in email:
            print("  [!] Email inválido, no se actualizó.")
        else:
            ad["email"] = email
    guardar_datos_json()
    print("  [OK] Datos actualizados.")

def eliminar_adoptante():
    titulo("ELIMINAR FAMILIA")
    resultados = _buscar_adoptante_por_dni_o_nombre()
    if not resultados:
        print("  No se encontró ninguna familia.")
        return
    ad = resultados[0]
    _mostrar_adoptante(ad)
    if confirmar(f"¿Eliminar a {ad['nombre_completo']}?"):
        adoptantes.remove(ad)
        guardar_datos_json()
        print("  [OK] Familia eliminada.")
    else:
        print("  Operación cancelada.")

# ─────────────────────────────────────────
#  MENÚ 
# ─────────────────────────────────────────
def menu_adoptantes():
    cargar_datos_json()
    while True:
        console.print("\n[bold violet]=================================================[/bold violet]")
        console.print("[bold white on violet]          🐾 GESTIÓN DE FAMILIAS ADOPTANTES 🐾         [/bold white on violet]")
        console.print("[bold violet]=================================================[/bold violet]")
        
        print("  1. Registrar nueva familia")
        print("  2. Listar familias")
        print("  3. Buscar familia")
        print("  4. Actualizar datos de contacto")
        print("  5. Eliminar familia")
        print("  9. Volver al menú principal")
        opcion = elegir_opcion({"1", "2", "3", "4", "5", "9"})
        if opcion == "1":
            registrar_adoptante()
        elif opcion == "2":
            listar_adoptantes()
        elif opcion == "3":
            buscar_adoptante()
        elif opcion == "4":
            actualizar_adoptante()
        elif opcion == "5":
            eliminar_adoptante()
        elif opcion == "9":
            break

if __name__ == "__main__":
    menu_adoptantes()