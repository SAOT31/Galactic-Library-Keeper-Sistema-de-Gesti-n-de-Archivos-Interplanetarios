import storage
import utils

def iniciar_sesion_recursivo(intentos=0):
    # Si ya falló 3 veces, detengo la funcion (Caso Base)
    if intentos >= 3:
        print("Demasiados intentos. Cerrando...")
        return False

    print(f"\n--- INICIO DE SESION (Intento {intentos + 1}) ---")
    usuario = input("Usuario: ").strip()
    clave = input("Contraseña: ").strip()

    # Cargo los usuarios que estan en el csv
    lista_usuarios = storage.leer_archivo("admin_access.csv")

    for u in lista_usuarios:
        if u["username"] == usuario and u["password"] == clave:
            utils.log_sistema(f"Hola {usuario}, acceso permitido")
            return True

    print("Datos incorrectos.")
    
    # Si falla, la funcion se llama a si misma pero sumo 1 al intento
    return iniciar_sesion_recursivo(intentos + 1)