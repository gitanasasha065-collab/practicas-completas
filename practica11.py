#AGENDA DE ALUMNOS

alumnos = {}
dni = ""

while dni != "fin":
    dni = input("INGRESE EL DNI DEL ALUMNO (O FIN PARA TERMINAR): ")

    if dni != "fin":
        nombre = input("INGRESE EL NOMBRE DEL ALUMNO: ")
        alumnos[dni] = nombre
buscar = input("\n ingresesa el DNI que desea buscar: ")

if buscar in alumnos:
    print("el alumno es: ", alumnos[buscar])
else:
    print("no existe un alumno con ese DNI.")
    