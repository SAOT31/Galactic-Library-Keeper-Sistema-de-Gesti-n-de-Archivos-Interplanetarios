import storage

NOMBRE_ARCHIVO = "artefactos.csv"
COLUMNAS = ["codigo", "descripcion", "rareza", "estatus"]

def registrar_artefacto():
    print("\n--- REGISTRAR ARTEFACTO ---")
    cod = input("Codigo: ")
    desc = input("Descripcion: ")
    rar = input("Rareza (Bajo/Medio/Alto/Prohibido): ")
    
    item = {
        "codigo": cod,
        "descripcion": desc,
        "rareza": rar,
        "estatus": "Almacenado"
    }
    storage.agregar_fila(NOMBRE_ARCHIVO, item, COLUMNAS)
    print("Artefacto guardado.")

def filtrar_artefactos(**kwargs):
    # kwargs me deja recibir filtros con nombre, ej: rareza="Alto"
    datos = storage.leer_archivo(NOMBRE_ARCHIVO)
    print(f"\n--- Filtrando por: {kwargs} ---")
    
    for art in datos:
        es_valido = True
        for llave, valor in kwargs.items():
            # Comparo si lo que busco es igual a lo que tiene el artefacto
            if art.get(llave) != valor:
                es_valido = False
        
        if es_valido:
            print(f"> {art['codigo']} - {art['descripcion']} ({art['rareza']})")

def menu_artefactos():
    while True:
        print("\n1. Registrar nuevo")
        print("2. Ver solo los 'Prohibidos'")
        print("3. Regresar")
        op = input("Elige una opcion: ")
        
        if op == '1': 
            registrar_artefacto()
        elif op == '2':
            # Aqui pruebo la funcion con kwargs
            filtrar_artefactos(rareza="Prohibido")
        elif op == '3': 
            break