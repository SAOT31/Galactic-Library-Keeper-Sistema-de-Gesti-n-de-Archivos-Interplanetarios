import storage
import utils

def iniciar_sesion_recursivo(intentos=0):
    """
    Funcion recursiva. Se llama a si misma si fallas.
    """
    # 1. CASO BASE: Si ya fallaste 3 veces, te saca.
    if intentos >= 3:
        print("--- Demasiados intentos fallidos. Bloqueando sistema. ---")
        return False

    print(f"\n--- LOGIN (Intento {intentos + 1}) ---")
    user = input("Usuario: ").strip()
    pw = input("Contrasena: ").strip()

    # 2. Leemos el archivo de admins para ver si existes
    # Asegurate de haber creado el archivo 'admin_access.csv' antes
    usuarios = storage.leer_archivo("admin_access.csv")

    for u in usuarios:
        if u["username"] == user and u["password"] == pw:
            utils.log_sistema(f"Bienvenido Comandante {user}")
            return True # ¡Exito!

    print("--- Acceso denegado ---")
    
    # 3. RECURSIVIDAD: Si fallas, la funcion se llama a si misma
    # pero le suma 1 al contador de intentos.
    return iniciar_sesion_recursivo(intentos + 1)