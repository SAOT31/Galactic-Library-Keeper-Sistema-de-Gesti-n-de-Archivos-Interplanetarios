import storage
import utils

NOMBRE_ARCHIVO = "visitantes.csv"
COLUMNAS = ["id", "nombre", "especie", "estado"]

def registrar_visitante():
    print("\n--- NUEVO VISITANTE ---")
    id_input = input("ID: ").strip()
    
    datos = storage.leer_archivo(NOMBRE_ARCHIVO)
    
    # Uso un set (conjunto) para buscar mas rapido si el ID existe
    ids_registrados = set()
    for v in datos:
        ids_registrados.add(v["id"])
        
    if id_input in ids_registrados:
        print("Error: Este ID ya existe.")
        return

    nombre = input("Nombre: ").strip()
    especie = input("Especie: ").strip()
    
    nuevo = {
        "id": id_input, 
        "nombre": nombre, 
        "especie": especie, 
        "estado": "Activo"
    }
    
    storage.agregar_fila(NOMBRE_ARCHIVO, nuevo, COLUMNAS)
    print("Guardado correctamente.")

def listar_visitantes():
    datos = storage.leer_archivo(NOMBRE_ARCHIVO)
    print("\n--- LISTADO ---")
    
    for v in datos:
        # Lo paso a tupla para asegurar que solo sea de lectura
        info_tupla = (v["id"], v["nombre"], v["especie"], v["estado"])
        print(info_tupla)

def cambiar_estado():
    busqueda = input("Ingresa el ID del visitante: ")
    datos = storage.leer_archivo(NOMBRE_ARCHIVO)
    encontrado = False

    for v in datos:
        if v["id"] == busqueda:
            # Cambio el estado al contrario del que tiene
            if v["estado"] == "Activo":
                v["estado"] = "Retirado"
            else:
                v["estado"] = "Activo"
            encontrado = True
            break # Rompo el ciclo porque ya lo encontre
    
    if encontrado:
        # Tengo que reescribir todo el archivo con el cambio
        storage.escribir_archivo(NOMBRE_ARCHIVO, datos, COLUMNAS)
        print("Estado actualizado.")
    else:
        print("No encontre ese ID.")