#BUSCAR UN PRODUCTO



productos = ["queso", "salsa", "papas", "coca", "cerveza", "palitos", "chisitos", "mostaza", "salame", "fideo"]

while True:
    entrada = input("ingrese un producto a buscar: ")
    if entrada.lower() in productos:
        print("¡¡ produto disponible !!")
    else:
        print("producto no encontrado")
    entrada2 = input("¿DESEA BUSCAR OTRO PRODUCTO? (SI/NO): ")
    if entrada2.lower() == "si":
        pass
    else:
        print("programa finalizado")
        break
