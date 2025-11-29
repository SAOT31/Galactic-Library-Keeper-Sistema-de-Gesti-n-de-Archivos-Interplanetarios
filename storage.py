import csv

def leer_archivo(ruta):
    lista_datos = []
    try:
        # Uso utf-8 para que no se dañen las tildes
        with open(ruta, 'r', encoding='utf-8') as archivo:
            lector = csv.DictReader(archivo)
            for fila in lector:
                lista_datos.append(fila)
    except FileNotFoundError:
        # Si no existe el archivo, devuelvo lista vacia para que no falle
        return []

    return lista_datos

def escribir_archivo(ruta, datos, columnas):
    try:
        # El newline='' es necesario en Windows para que no deje lineas en blanco
        with open(ruta, 'w', newline='', encoding='utf-8') as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=columnas)
            escritor.writeheader()
            escritor.writerows(datos)
    except Exception as e:
        print(f"Hubo un error al guardar: {e}")

def agregar_fila(ruta, fila, columnas):
    # Primero reviso si ya hay datos para saber si poner los titulos
    datos_actuales = leer_archivo(ruta)
    es_archivo_nuevo = len(datos_actuales) == 0

    # 'a' es append, para agregar al final sin borrar lo anterior
    with open(ruta, 'a', newline='', encoding='utf-8') as archivo:
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        
        if es_archivo_nuevo:
            escritor.writeheader()
            
        escritor.writerow(fila)