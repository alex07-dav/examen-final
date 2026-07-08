productos = {'8475HD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i5', 'Nvidia GTX1050'],
'2175HD': ['lenovo', 14, '4GB', 'SSD', '512GB', 'Intel Core i5', 'Nvidia GTX1050'],
'JjfFHD': ['Asus', 14, '16GB', 'SSD', '256GB', 'Intel Core i7', 'Nvidia RTX2080Ti'],
'fgdxFHD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i3', 'integrada'],
'GF75HD': ['Asus', 15.6, '8GB', 'DD', '1T', 'Intel Core i7', 'Nvidia GTX1050'],
'123FHD': ['lenovo', 14, '6GB', 'DD', '1T', 'AMD Ryzen 5', 'integrada'],
'342FHD': ['lenovo', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 7', 'Nvidia GTX1050'],
'UWU131HD': ['Dell', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 3', 'Nvidia GTX1050'],
}

stock = {'8475HD': [387990,10], '2175HD': [327990,4], 'JjfFHD': [424990,1],
'fgdxFHD': [664990,21], '123FHD': [290890,32], '342FHD': [444990,7],
'GF75HD': [749990,2], 'UWU131HD': [349990,1], 'FS1230HD': [249990,0],
}


def mostrar_menu():
    print("*** MENU PRINCIPAL ***")
    print("1. Stock marca.")
    print("2. Búsqueda por precio.")
    print("3. Actualizar precio.")
    print("4. Salir.")



def stock_marca(marca):
    encontrado = False


    for modelo, datos in productos.items():

        if datos[0].lower() == marca.lower():
            print(modelo,"stock:", stock[modelo][1])
            encontrado = True

    if encontrado == False:
        print("No exixten notebooks de esa marca")

def busqueda_precio(precio_min, precio_max):
    encontrados = []

    for modelo, datos in stock.items():
        precio = datos[0]

        if precio >= precio_min and precio <= precio_max and datos[1] > 0:
            marca = productos[modelo][0]

            encontrados.append(marca + "-" + modelo)

    if len(encontrados) == 0:
        print("No hay notebooks en ese rango de precios.")
    else:
        encontrados.sort()
        print("Notebooks encontrados", encontrados)

def actualizar_precios(modelo,nuevo_precio):
    if modelo in stock:
        stock[modelo][0] = nuevo_precio
        return True
    else:
        return False
    
while True:

    mostrar_menu()
    
    while True:
        try:

            opcion = int(input("ingrese una opcion: "))

            if opcion > 1 and opcion <= 4:
                break
            else:
                print("Debe seleccionar una opción válida!!")

        except ValueError:
            print("Debe seleccionar una opción válida!!")

        if opcion == 1:

            marca = input("Ingrese marca a consultar: ")
            stock_marca(marca)

        elif opcion == 2:

            try:
                minimo = int(input("ingrese el precio minimo:"))
                maximo = int(input("ingrese el precio maximo: "))

                busqueda_precio(minimo,maximo)
                
            except:
                print("Debe ingresar valores enteros")

        elif opcion == 3:

            modelo = input("ingrese modelo a actualizar")

            if modelo in stock:
                precio = int(input("ingrese nuevo precio: "))

                actualizar_precios(modelo, precio)
                print("precio actualizado")
            else:
                print("El modelo no existe")

        elif opcion == 4:
            print("Programa finalizado.")
            break
        else:
            print("ingrese una opcion valida")
            break
