import auth
import visitors
import artifacts
import utils

def main():
    # Primero obligo a loguearse
    if not auth.iniciar_sesion_recursivo():
        return

    # Ciclo infinito para el menu
    while True:
        print("\n=== SISTEMA DE LA BIBLIOTECA ===")
        print("1. Modulo Visitantes")
        print("2. Modulo Artefactos")
        print("3. Salir")
        
        op = input("Selecciona: ")
        
        if op == '1':
            print("\n-- VISITANTES --")
            print("1. Registrar")
            print("2. Ver lista")
            print("3. Cambiar estado")
            sub = input("Selecciona: ")
            
            if sub == '1': visitors.registrar_visitante()
            elif sub == '2': visitors.listar_visitantes()
            elif sub == '3': visitors.cambiar_estado()
            
        elif op == '2':
            artifacts.menu_artefactos()
            
        elif op == '3':
            utils.log_sistema("Saliendo del programa.")
            break
        else:
            print("Opcion no valida, intenta de nuevo.")

if __name__ == "__main__":
    main()