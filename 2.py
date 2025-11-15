diccionario = {
    "banano": 500,
    "manzana":2000,
    "pera":1500,
    "kiwi":5000

}
print("1.agregar producto y precio ")
print("2.consultar precio de producto ")
print("3.modificar precio de producto")
print("4.eliminar un producto")

menu = int(input("que accion desea hacer: "))

if(menu == 1):
    nombre_producto = input("que producto desea agregar:  ")
    precio_producto = int(input("precio del producto: "))

    diccionario[nombre_producto] = precio_producto
if(menu == 2):
    consulta_producto = input("que producto desea consultar: ")
    print(f"el precio del {consulta_producto} es: ",diccionario[consulta_producto])
if(menu == 3):
    producto_cambio = input("que producto desea cambiar")
    precio_nuevo = int(input("ingrese el nuevo valor"))
    diccionario[producto_cambio] = precio_nuevo
if(menu == 4):
    borrar_producto = input("nombre del producto: ")
    del diccionario[borrar_producto]


print(diccionario)