

"""
1.- Escribir un programa que pregunte el nombre del usuario
en la consola y después de que el usuario lo introduzca
muestre por pantalla la cadena ¡Hola <nombre>!,
donde <nombre> es el nombre que el usuario haya introducido.

"""
nom=input("Dame tu nombre: ")
print("hola! " + nom)

# Ejemplo. Instrumentar una aplicación para almacenar en disco y listar los datos de
# artículos de una empresa mediante registros permanentes en el disco.
# Especificaciones
    # Componentes de cada artículo
        # Código del artículo (entero)
        # Cantidad de artículos (entero)
        # Precio del artículo (real)
        # Nombre del artículo (cadena de caracteres)


archivo=open("datos.txt","w")
articulos=[]
bandera=True
while bandera==True:
    opcion=input(f"Pulsa: 1. Insertar nuevo articulo. "
          f"2. Leer articulo. "
          f"3. Salir. ")
    if opcion==1 and opcion==2 and opcion==3:
        if opcion==1:
            cod=int(input("Ingrese el codigo del articulo: "))
            can=int(input("Ingrese la cantidad del articulo: "))
            precio=float(input("Ingrese el precio del articulo: "))
            nom=input("Ingrese el nombre del articulo: ")

            articulos=[cod, ',', can, ',', precio, ',', nom]
            archivo.write("\n".join(articulos))
            archivo.close()
        elif opcion==2:
            print("Has elegido leer los articulos: \n")
            #abro el archivo
            p = open("datos.txt","r")
            #creo variable para almacenar linea a linea
            linea = p.readline()
            #creo variable para borrar ,
            s = linea.split(',')
            #almaceno en variables segun posicion
            cod = int(linea[0])
            can = int(linea[1])
            pre = float(linea[2])
            nom=(linea[3])
            #creo lista con las variables de las posiciones
            art=[cod, can, pre, nom]
            #imprimo lo leido
            print(art)
            p.close()
        else:
            print("Has elegido salir. Saliendo.")
            break



    else:
        print("Error, debes pulsar 1, 2 o 3.")