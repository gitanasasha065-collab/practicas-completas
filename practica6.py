#CAJERO AUTOMATICO MEJORADO

pin_correcto ="4321"
saldo = 50.000
intentos = 0
max = 3 

print("¡¡¡ BIENVENIDO AL CAJERO AUTOMATCO MEJORADO DEL BANCO PROVINCIA !!!")

while intentos < max :
    pin = int(input("ingrese su PIN: "))

    if pin == pin_correcto :
        opcion = 0
        while opcion != "3":
            print("\n----CAJERO AUTOMATICO----\n1. CONSULTAR SALDO\n2. DEPOSITA DINERO\n3. SALIR")

            opcion = input("elige una opcion (1/2/3): ")
            if opcion == "1":
                print("saldo disponible: $ ",saldo)
            elif opcion == "2":
                print("OPERACION REALIZADA CORRECTAMENTE")
            elif opcion == "3":
                print("¡¡¡ gracias por utilizar el cajero automatico del banco provincia !!!")
            else:
                print("operacion invalida. ingrese 1 , 2 o 3")
        break
    else:
        print("PIN incorrecto")
        intentos+=1
if intentos == max:
    print("TARJETA BLOQUEADA")
    