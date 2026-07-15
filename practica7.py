#LISTA DE COMPRAS

ingreso = "si"
lista_productos = []

while ingreso == "si":
    entrada = input("ingrese un producto o la palabra 'fin' para finalizar el programa: ")


    if entrada != "fin":

        lista_productos.append(entrada)
    else:
        print("fin del ingreso. total de procutos: ", len(lista_productos))

        print("\n~~~~lista de productos~~~~")

        for productos in lista_productos:
            print("producto: ")
            
        ingreso = "no"
        