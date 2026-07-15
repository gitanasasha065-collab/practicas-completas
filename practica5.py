#MENU DE UNA CALCULADORA

salida = "si"

while salida == "si":
    print("\n----MENU----\n1. sumar\n2. restar\n3. salir")
    entrada1 = input("SELECCIONE UNA OPCION (1/2/3): ") 
    if entrada1 == "1":
        entrada_suma1 = int(input("ingrese el primer numero a sumar: "))
        entrada_suma2 = int(input("ingrese e segundo numero a sumar: "))
        resultado = entrada_suma1 + entrada_suma2
        print("EL RESULTADO DE LA SUMA ES: ", resultado)
    elif entrada1 == "2":
        entrada_restar1 = int(input("ingrese el primer numero a restar: "))
        entrada_restar2 = int(input("ingres el segundo numero a restar: "))
        resultado =  entrada_restar1 - entrada_restar2
        print("EL RESULTADO DE LA RESTA ES: ",resultado)
    elif entrada1 == "3":
        print("\n PROGRAMA FINALIZADO")
        salida = "no"
    else:
        print("debes elegir una opcion valida (1/2/3): ")
