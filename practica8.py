#LISTA DE INVITADOS

invitados = []

def gestionar_invitados():
    invitados = []
    
    print("--- REGISTRO DE INVITADOS DE LA FIESTA---")
    print("Escriba los nombres uno por uno. Cuando termines, escribe 'fin'.\n")


    while True:
        nombre = input("Nombre del invitado: ").strip()
        
        if nombre.lower() == 'fin':
            break
        
        if nombre == "":
            print("El nombre no puede estar vacío.")
            continue
            
        invitados.append(nombre)
        print(f"¡{nombre} agregado con éxito!\n")
        print("DISFRUTE DE LA FIESTA")

    invitados.sort()

    print("\n~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print(f"TOTAL DE INVITADOS: {len(invitados)}")
    print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    print("LISTA DE INVITADOS EN ORDEN ALFABETICO: ")
    
    if len(invitados) == 0:
        print("(No hay invitados registrados)")
    else:
        for numero, invitado in enumerate(invitados, 1):
            print(f"{numero}. {invitado}")

gestionar_invitados()
