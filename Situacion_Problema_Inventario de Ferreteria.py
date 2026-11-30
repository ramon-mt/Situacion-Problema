"""
Ramón Martínez Magaña
Karol Daniel Ruiz Aguilera
Mariana Alejandra Trujillo Rios
"""

# Inventario de Ferreteria
productos = ['Martillo', 'Clavos', 'Pintura', 'Cinta', 'Destornillador']
precios = [150, 50, 300, 80, 100]
existencias = [20, 100, 15, 30, 25]
vendidos = [0, 0, 0, 0, 0]

#Funcion para mostrar la lista de productos con su numero
def mostrar_productos():
    for i in range(len(productos)):
        print(i + 1, '.', productos[i], '- Existencias:', existencias[i])

#Funcion para registrar la venta
def registrar_venta():
    print('REGISTRAR VENTA')
    mostrar_productos()
    num = int(input('Elige el numero del producto: '))

    if num < 1 or num > len(productos):
        print('Producto invalido')
    else:
        i = num - 1
        cantidad = int(input('Cantidad a vender: '))

        if cantidad <= 0:
            print('La cantidad debe ser mayor a cero')
        elif cantidad > existencias[i]:
            print('No hay suficientes existencias')
        else:
            existencias[i] = existencias[i] - cantidad
            vendidos[i] = vendidos[i] + cantidad
            print('Venta registrada. Total a pagar:', cantidad * precios[i])
    print()

#Funcion Reabastecer productos
def reabastecer():
    print('REABASTECER PRODUCTOS')
    mostrar_productos()
    num = int(input('Elige el numero del producto: '))

    if num < 1 or num > len(productos):
        print('Producto invalido')
    else:
        i = num - 1
        cantidad = int(input('Cantidad que llego: '))

        if cantidad <= 0:
            print('La cantidad debe ser mayor a cero')
        else:
            existencias[i] = existencias[i] + cantidad
            print('Reabastecimiento registrado. Nuevas existencias:', existencias[i])
    print()

#Funcion Inventario
def consultar_inventario():
    print('INVENTARIO DE FERRETERIA')

    for i in range(len(productos)):
        print('Producto:', productos[i])
        print('Precio:', precios[i])
        print('Existencias:', existencias[i])
        print('Unidades vendidas:', vendidos[i])
        print()

#Menu
opcion = 0
while opcion != 4:
    print('MENU DE FERRETERIA')
    print('1. Registrar venta')
    print('2. Reabastecer productos')
    print('3. Consultar inventario')
    print('4. Salir')

    opcion = int(input('Elige una opcion: '))

    if opcion == 1:
        registrar_venta()
    elif opcion == 2:
        reabastecer()
    elif opcion == 3:
        consultar_inventario()
    elif opcion == 4:
        print('Fin del programa')
    else:
        print('Opcion invalida')