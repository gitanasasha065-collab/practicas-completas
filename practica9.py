#BUSCAR UN ALUMNO
#BUSCAR N ALUMNO

nombre = "juan" 
edad = 15
nombre = "maria" 
edad = 13
nombre = "pedro"
edad = 18
nombre = "lucia"
edad = 16
nombre = "carlos" 
edad = 17

alumnos = [
    {"nombre": "juan", "dni": 10987656 ,"edad": 15, "año": "4to A"},
    {"nombre": "maria","dni": 43657890 ,"edad": 13, "año": "2do B"},
    {"nombre": "pedro","dni": 21436789 ,"edad": 18, "año": "6to E"},
    {"nombre": "lucia","dni": 12345678 ,"edad": 16, "año": "5to D"},
    {"nombre": "carlos","dni": 76895432 ,"edad": 17, "año": "5to D"},
]

nombre_buscado = input("Escribe el nombre del alumno que buscas: ")
nombre_encontrado = False

for alumno in alumnos :

    if alumno["nombre"].lower() == nombre_buscado.lower():
        print("\n¡ALUMNO ENCONTRADO/A!")
        print("SE ENCUENTRA REGISTRADO/A EN LA BASE DE DATOS DE LA INSTITUCION PONCE CLAUDIA")
        print("~~~ DATOS DEL ESTUDIANTE ~~~")   
        print(f"\nNombre: {alumno['nombre']}")
        print(f"\nDNI: {alumno['dni']}")
        print(f"\nEdad: {alumno['edad']}")
        print(f"\nAÑO: {alumno['año']}")
        encontrado = True    
        break    

if not nombre:       
    print("\nEl alumno no se encuentra registado/a.")
