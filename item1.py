def main():
    dispositivos_red = {
        "Router 1801": 0,
        "Router 2901": 0,
        "Router 2911": 0,
        "Router 4321": 0,
        "Router 4331": 0,
        "Switch 2960": 0,
        "Switch 3550": 0,
        "Switch 3560": 0,
        "Switch 9200": 0,
        "Access Point Serie Catalyst 9100": 0,
        "Access Point Serie Catalyst 9800": 0,
        "Access Point Serie Catalyst 4800": 0,
        "WLS Controladora Wireless Cisco 3504": 0,
    }

    print("--- Registro de Dispositivos de Red ---")
    print("Ingresa la cantidad de cada dispositivo. Puedes escribir 'Salir', 'S' o 's' en cualquier momento para finalizar.")
    print("Si un dispositivo no existe en tu empresa, puedes dejar su cantidad en 0.")

    while True:
        print("\n--- Ingreso de Cantidades ---")
        for dispositivo in dispositivos_red:
            while True:
                entrada = input(f"Cantidad de {dispositivo}: ").strip()
                
                if entrada.lower() in ('salir', 's'):
                    generar_informe(dispositivos_red)
                    print("\nProceso finalizado. ¡Hasta luego!")
                    return # Salir completamente del script

                try:
                    cantidad = int(entrada)
                    if cantidad >= 0:
                        dispositivos_red[dispositivo] = cantidad
                        break # Cantidad válida, pasar al siguiente dispositivo
                    else:
                        print("Por favor, ingresa un número positivo o cero.")
                except ValueError:
                    print("Entrada inválida. Por favor, ingresa un número entero o 'Salir'/'S'.")
        
        # Una vez que se han recorrido todos los dispositivos, preguntar si desea continuar
        generar_informe(dispositivos_red) # Generar informe después de cada ciclo completo
        continuar_entrada = input("\n¿Deseas continuar agregando/modificando dispositivos? (Sí/No, o 'Salir'/'S' para finalizar): ").strip()
        if continuar_entrada.lower() in ('no', 'n', 'salir', 's'):
            print("\nProceso finalizado. ¡Hasta luego!")
            break # Salir del bucle principal

def generar_informe(dispositivos):
    """Genera y muestra un informe con las cantidades de dispositivos."""
    print("\n--- Informe de Dispositivos de Red ---")
    total_dispositivos = 0
    dispositivos_encontrados = False

    for nombre, cantidad in dispositivos.items():
        if cantidad > 0:
            print(f"- {nombre}: {cantidad} unidades")
            total_dispositivos += cantidad
            dispositivos_encontrados = True
    
    if not dispositivos_encontrados:
        print("No se han ingresado cantidades para ningún dispositivo o todas son cero.")
    
    print(f"\nTotal general de dispositivos registrados: {total_dispositivos}")
    print("-------------------------------------")

if __name__ == "__main__":
    main()

