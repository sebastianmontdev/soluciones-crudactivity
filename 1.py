encender = "on"
nombres = ["sebastian","mateo","santiago","camilo","daniela"]
while encender == "on":
    print("1.agregar nombre (no repetido)")
    print("2.mostrar los nombres")
    print("3.cambiar un nombre por otro")
    print("4.eliminar un nombre de su lugar")
    print("5.salir")
    menu = int(input("ingrese una opcion: (1,2,3,4 o 5) :   "))

    if(menu == 1):

        nombre = input("ingrese el nombre que desea agreagar:  ")
        for i in range(len(nombres)):
            nombre_buscar = nombres[i]
            if(nombre_buscar == nombre):
                print("ya existe")
                break
            elif(nombre_buscar != nombre and i == len(nombres)-1):
                nombres.append(nombre)
                print(nombres)
    if(menu == 2):
        print(nombres)            
    if(menu == 3):
        print(nombres)
        nombre_viejo = input("que nombre desea cambiar: ")
        nombre_nuevo = input("cual va a ser el nombre nuevo:  ")
        for i in range(len(nombres)):
            cambio = nombres[i] 
            if(nombre_viejo == cambio):
                nombres[i] = nombre_nuevo
                print("cambio exitoso")
                print(nombres)
                break
    if(menu == 4):
        print(nombres)
        eliminar = input("que nombre desea borrar:  ")
        for i in range(len(nombres)):
            drop = nombres[i]
            if(eliminar == drop):
                nombres.remove(drop)
                print(nombres)
                break
    if(menu == 5):
        encender = "off"       
