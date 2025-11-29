# Taller Python: Galactic Library Keeper
**Nombre:** Sergio Alejandro Ospina Tabares
**Curso:** Desarrollo de Software

## Sobre el taller
Este es mi código para el taller de la biblioteca galáctica. La idea es administrar visitantes y artefactos guardando todo en archivos CSV para que no se pierdan los datos al cerrar el programa.

Traté de cumplir con todos los requisitos de la guía, separando el código en varios archivos para que se viera más ordenado.

## Antes de probarlo (Importante)
El programa tiene un sistema de login, pero no crea el administrador automáticamente. Para que puedas entrar, hay que crear manualmente un archivo llamado "admin_access.csv" en la misma carpeta con estos datos:

username,password,role
admin,1234,SUPERADMIN

Si no creas ese archivo, no te va a dejar entrar.
Para correr el programa usa: python main.py

## Cómo resolví los puntos del taller

### 1. Las colecciones de datos
Usé las cuatro que pedían en clase:

* **Listas:** Las usé en `storage.py`. Básicamente cuando leo el CSV, meto todo en una lista para poder trabajar con los datos en el código.
* **Diccionarios:** Me pareció lo más fácil para manejar los datos de cada persona o artefacto (clave: valor), así es más fácil acceder a la información.
* **Sets (Conjuntos):** Esto lo usé en la parte de registrar visitantes. Cargué los IDs en un set para verificar si un ID ya existe. Lo hice así porque entiendo que buscar en un set es más rápido que recorrer toda una lista.
* **Tuplas:** En la función de mostrar la lista de visitantes, convertí los datos a tupla antes de imprimirlos para asegurar que no se modifiquen por error al mostrarlos.

### 2. Funciones especiales
* **Recursividad:** En el archivo `auth.py`, hice que la función de login se llame a sí misma si la contraseña está mal. Tiene un contador para bloquearse a los 3 intentos.
*  **(kwargs):** En `artifacts.py`, la usé para el filtro. Así puedo filtrar por rareza o por estatus sin tener que hacer una función diferente para cada cosa.

## Archivos del proyecto
* **main.py:** El menú principal.
* **auth.py:** Lo que controla el login.
* **storage.py:** Aquí está toda la lógica de leer y guardar en los csv.
* **visitors.py** y **artifacts.py:** Tienen las funciones específicas de cada módulo.
* **utils.py:** Funciones de apoyo.